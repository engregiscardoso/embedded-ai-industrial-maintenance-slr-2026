"""
Next iteration of the snowballing (Wohlin, 2014): backward and forward snowballing from the studies included
in the previous snowballing round, repeated until no new study is found.

    python snowballing_rodada.py                  # round 2: seeds = round-1 candidates included at full text
    python snowballing_rodada.py --rodada 3       # round 3: seeds = round-2 candidates included at full text
    python snowballing_rodada.py --max-seeds 3    # quick test
    python snowballing_rodada.py --only-filter    # no network: reapplies the steps to the cache

Seeds of round N: rows of "Final Analysis.xlsx" with Snowballing = "Y-(N-1)" that were included at full text.
While the authors have not validated them, that is Claude's full-text decision ("API Claude (full text)" = "Y");
when the author decision ("Validação humana - decisão do autor") is filled in, it prevails.
Each seed is taken from OpenAlex by the openalex_id saved in the candidates file of its round.

Collection, deduplication, document type, search-string filter and reviews are exactly those of snowballing.py
(this script imports it and changes nothing there). The only differences:
  - besides the 6,273 records of the database search, every work already examined in the previous rounds
    (candidates and records excluded or removed at any step) is removed, so nothing is screened twice;
  - the ids continue the numbering of the previous rounds (round 1 ended at S00550), so the new rows can be
    appended to "Final Analysis.xlsx" with Snowballing = "Y-N" and screened by rodar_triagem_llm.py.

OpenAlex and Semantic Scholar are free; nothing here calls a paid API. Answers are cached in cache_openalex/
(the same folder as round 1). Output in saida_rodada<N>/ (same files as saida/ of round 1).
"""
import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import snowballing as sb  # noqa: E402


def citing_works(seed_id):
    """Works that cite a seed, paged with page=1,2,... OpenAlex now asks for an API key for cursor paging
    (used by snowballing.py); basic paging needs no key and reaches 10,000 results, far above any seed."""
    out, page = [], 1
    while page * 200 <= 10000:
        res = sb.get("/works", {"filter": f"cites:{seed_id}", "per-page": 200, "page": page, "select": sb.SELECT}) or {}
        out += res.get("results", [])
        if len(res.get("results", [])) < 200:
            break
        page += 1
    return out


sb.citing_works = citing_works


AUTHOR_COL = "Validação humana - decisão do autor (Incluir/Excluir)"
CLAUDE_FT_COL = "API Claude (full text)"


def prior_dirs(rodada):
    return [HERE / "saida"] + [HERE / f"saida_rodada{k}" for k in range(2, rodada)]


def load_seeds(rodada):
    fa = pd.read_excel(sb.FINAL_ANALYSIS, dtype=str)
    rows = fa[fa["Snowballing"].fillna("").str.strip() == f"Y-{rodada - 1}"].copy()
    author = rows[AUTHOR_COL].fillna("").str.strip()
    claude = rows[CLAUDE_FT_COL].fillna("").str.strip()
    incl = author.str.upper().str.startswith("Y").where(author != "", claude.str.upper().str.startswith("Y"))
    rows = rows[incl.astype(bool)]
    cand = pd.read_csv(prior_dirs(rodada)[-1] / "candidatos_snowballing.csv", dtype=str).fillna("")
    seeds = rows[["Nº", "Título"]].merge(cand[["id", "doi", "title", "openalex_id"]],
                                          left_on="Nº", right_on="id", how="left")
    seeds["decided_by"] = ["author" if a else "Claude (full text)" for a in author[incl.astype(bool)]]
    return seeds.drop(columns="id")


def collect(rodada, max_seeds=None):
    sb.CACHE.mkdir(exist_ok=True)
    seeds = load_seeds(rodada)
    if max_seeds:
        seeds = seeds.head(max_seeds)
    print(f"Round {rodada}: {len(seeds)} seeds (included in round {rodada - 1})")
    seed_rows, links, works = [], [], {}
    for k, s in enumerate(seeds.rename(columns={"Nº": "n", "Título": "titulo"}).itertuples(), 1):
        n = s.n
        cache = sb.CACHE / f"seed_{n}.json"
        if cache.exists():
            data = json.loads(cache.read_text(encoding="utf-8"))
        else:
            w, how = None, "not found"
            if s.openalex_id:
                w = sb.get(f"/works/{s.openalex_id}", {"select": sb.SELECT})
                how = "openalex_id" if w else how
            if not w:
                w, how = sb.find_seed(sb.norm_doi(s.doi), s.title or s.titulo)
            data = {"how": how, "work": w, "citing": sb.citing_works(sb.short_id(w["id"])) if w else []}
            cache.write_text(json.dumps(data), encoding="utf-8")
        w = data["work"]
        refs = [sb.short_id(r) for r in (w or {}).get("referenced_works", [])]
        seed_rows.append({"Nº": n, "doi": s.doi, "title": s.title or s.titulo, "decided_by": s.decided_by,
                          "found_by": data["how"], "openalex_id": sb.short_id(w["id"]) if w else "",
                          "n_backward": len(refs), "n_forward": len(data["citing"])})
        for r in refs:
            links.append({"openalex_id": r, "relation": "backward", "seed": n})
        for c in data["citing"]:
            works[sb.short_id(c["id"])] = c
            links.append({"openalex_id": sb.short_id(c["id"]), "relation": "forward", "seed": n})
        print(f"  seed {k}/{len(seeds)} {n}: {data['how']}, {len(refs)} references, {len(data['citing'])} citations")
    meta_cache = sb.CACHE / "works.json"
    cached = json.loads(meta_cache.read_text(encoding="utf-8")) if meta_cache.exists() else {}
    cached.update(works)
    missing = {l["openalex_id"] for l in links} - set(cached)
    if missing:
        print(f"Fetching metadata of {len(missing)} works...")
        cached.update(sb.fetch_works(sorted(missing)))
    meta_cache.write_text(json.dumps(cached), encoding="utf-8")
    links = pd.DataFrame(links, columns=["openalex_id", "relation", "seed"])
    return pd.DataFrame(seed_rows), links, cached


def examined_before(rodada):
    """Every work collected in the previous rounds (candidates, removed and excluded), with doi/title/year."""
    parts = []
    for d in prior_dirs(rodada):
        for name in ["candidatos_snowballing.csv", "removidos_ja_identificados.csv", "excluidos_tipo.csv",
                     "excluidos_filtro.csv", "revisoes_surveys.csv"]:
            f = d / name
            if f.exists():
                p = pd.read_csv(f, dtype=str).fillna("")
                p["id"] = p["id"] if "id" in p else f"{d.name}:" + p["openalex_id"]
                parts.append(p.reindex(columns=["id", "openalex_id", "title", "year", "doi"]))
    prev = pd.concat(parts, ignore_index=True)
    links_ids = set()
    for d in prior_dirs(rodada):
        f = d / "ligacoes_backward_forward.csv"
        if f.exists():
            links_ids |= set(pd.read_csv(f, dtype=str)["openalex_id"])
    return prev, links_ids | set(prev["openalex_id"])


def next_id(rodada):
    ids = []
    for d in prior_dirs(rodada):
        f = d / "candidatos_snowballing.csv"
        if f.exists():
            ids += pd.read_csv(f, dtype=str)["id"].tolist()
    ids += pd.read_excel(sb.FINAL_ANALYSIS, dtype=str)["Nº"].tolist()
    nums = [int(m.group(1)) for i in ids if (m := re.fullmatch(r"S(\d{5})", str(i)))]
    return max(nums, default=0) + 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rodada", type=int, default=2, help="snowballing round to run (default 2)")
    ap.add_argument("--max-seeds", type=int, help="use only the first N seeds (test)")
    ap.add_argument("--only-filter", action="store_true", help="no network: reapply the steps to the cache")
    a = ap.parse_args()
    if a.rodada < 2:
        sys.exit("Round 1 is snowballing.py.")
    if a.only_filter and not (sb.CACHE / "works.json").exists():
        sys.exit("No cache yet: run once without --only-filter.")
    out = HERE / f"saida_rodada{a.rodada}"
    out.mkdir(exist_ok=True)

    seeds, links, works = collect(a.rodada, a.max_seeds)
    if seeds.empty:
        sys.exit("No seeds: no study of the previous round is included at full text.")

    # works already examined in previous rounds (same OpenAlex id) leave before the steps of snowballing.py
    prev, prev_ids = examined_before(a.rodada)
    n_links = len(links)
    ja_rodadas = links[links["openalex_id"].isin(prev_ids)]
    links_novos = links[~links["openalex_id"].isin(prev_ids)]

    # the remaining ones are also compared by DOI / title + year with the database records AND the previous rounds
    base_identified = sb.identified_records

    def identified_records():
        ids = base_identified()
        p = prev.copy()
        p["doi_norm"] = p["doi"].map(sb.norm_doi)
        p["title_norm"] = p["title"].map(sb.norm_title)
        p["year"] = pd.to_numeric(p["year"], errors="coerce")
        return pd.concat([ids, p.drop(columns="openalex_id")], ignore_index=True)

    sb.identified_records = identified_records
    if links_novos.empty:
        flow = [{"etapa": "Sementes", "n": len(seeds), "obs": ""},
                {"etapa": "Candidatos para a triagem por título/resumo", "n": 0,
                 "obs": "todos os trabalhos já foram examinados nas rodadas anteriores"}]
        pd.DataFrame(flow).to_csv(out / "fluxo_snowballing.csv", sep=";", index=False, encoding="utf-8-sig")
        print("No new work: the snowballing has converged.")
        return
    flow, ja, excl_tipo, excl_filtro, revisoes, final = sb.filter_steps(seeds, links_novos, works)

    # ids continue the numbering of the previous rounds
    start = next_id(a.rodada)
    final["id"] = ["S%05d" % (start + i) for i in range(len(final))]
    final["rodada"] = a.rodada

    # flow: record how many links pointed to works of the previous rounds
    flow.insert(4, {"etapa": "Ligações para trabalhos já examinados nas rodadas anteriores (removidas)",
                    "n": len(ja_rodadas), "obs": f"{ja_rodadas['openalex_id'].nunique()} trabalhos únicos, "
                                                 f"de {n_links} ligações coletadas"})
    for f in flow:
        if f["etapa"].startswith("Sementes (estudos incluídos)"):
            f["etapa"] = f"Sementes (incluídos no texto completo da rodada {a.rodada - 1})"
        if f["etapa"].startswith("Já identificados"):
            n_r = ja["ja_identificado"].astype(str).str.match(r"^(S\d{5}|saida)").sum()
            f["etapa"] = "Já identificados na busca nas bases ou nas rodadas anteriores (removidos)"
            f["obs"] = f"bases: {len(ja) - n_r}, rodadas anteriores: {n_r}"

    cols = ["id", "rodada", "doi", "title", "abstract", "year", "src_title", "type", "type_crossref", "doc_type",
            "language", "author_keywords", "index_keywords", "cited_by", "relation", "seeds", "openalex_id",
            "abstract_source", "conferir_mesmo_titulo"]
    final[cols].to_csv(out / "candidatos_snowballing.csv", index=False, encoding="utf-8-sig")
    seeds.to_csv(out / "sementes_openalex.csv", index=False, encoding="utf-8-sig")
    links.to_csv(out / "ligacoes_backward_forward.csv", index=False, encoding="utf-8-sig")
    ja.drop(columns=["_tem_resumo"]).to_csv(out / "removidos_ja_identificados.csv", index=False, encoding="utf-8-sig")
    excl_tipo.drop(columns=["_tem_resumo"]).to_csv(out / "excluidos_tipo.csv", index=False, encoding="utf-8-sig")
    excl_filtro.drop(columns=["_tem_resumo"]).to_csv(out / "excluidos_filtro.csv", index=False, encoding="utf-8-sig")
    revisoes.drop(columns=["_tem_resumo"]).to_csv(out / "revisoes_surveys.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(flow).to_csv(out / "fluxo_snowballing.csv", sep=";", index=False, encoding="utf-8-sig")
    print(f"\nRound {a.rodada}: {len(final)} new candidates "
          f"({final['id'].iloc[0] if len(final) else '-'} to {final['id'].iloc[-1] if len(final) else '-'})")
    print(f"Files in {out}")


if __name__ == "__main__":
    main()
