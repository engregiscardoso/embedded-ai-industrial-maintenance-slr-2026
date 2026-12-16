"""
Snowballing (backward and forward) of the studies included in the review, following Wohlin (2014).

Seeds: the 150 included studies (rows of "Final Analysis.xlsx" whose author decision is
"Y - Included in the revision"), located in OpenAlex by DOI (or by title when there is no DOI).

    backward: every work in the reference list of each seed (OpenAlex "referenced_works")
    forward:  every work that cites a seed (OpenAlex filter "cites:")

The candidates then go through the same steps as the database records (notebook
proc_refs_epdm_AGO_2026_v3.ipynb), so that they enter the screening on the same terms:

    1. deduplication among the candidates (DOI, then normalized title + year)
    2. removal of what the database search already identified (the 6,273 records), by DOI or title + year
    3. document type (journal articles, conference papers and book chapters are kept;
       reviews go to step 5; preprints, books, theses, editorials, datasets... are excluded)
    4. search-string filter: the same four groups of terms (GRUPOS) on title + abstract + keywords
    5. reviews and surveys set aside (same rules as the notebook)

The result, candidatos_snowballing.csv, has the columns id/doi/title/abstract that triagem_llm.py reads,
so the new records can be screened exactly like the original ones. Nothing in this script calls a paid
API: OpenAlex is free. The estimate of the LLM screening cost (--estimate) only reads the saved JSONs.

Usage (inside this folder):
    python snowballing.py                       # collects, filters and writes saida/
    python snowballing.py --max-seeds 5         # quick test with 5 seeds
    python snowballing.py --only-filter         # reapplies steps 1-5 to the cached collection, no network
    python snowballing.py --estimate            # also estimates the cost of screening the candidates

Optional: set OPENALEX_MAILTO (an e-mail) to use OpenAlex's polite pool; it is never sent otherwise.
"""
import argparse
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from difflib import SequenceMatcher
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
# works inside Final/5_snowballing (FINAL = its parent) or in a sibling folder of Final
FINAL = HERE.parent if (HERE.parent / "Final Analysis.xlsx").exists() else HERE.parent / "Final"
FINAL_ANALYSIS = FINAL / "Final Analysis.xlsx"
TA_INPUT = FINAL / "2_triagem_titulo_resumo" / "titles_abstracts_input.csv"
BASES = FINAL / "1_triagem_bases"
TA_JSON = FINAL / "2_triagem_titulo_resumo" / "results_triagem_teste_strict"
FT_JSON = FINAL / "3_triagem_texto_completo" / "results_fulltext_strict"
OUT = HERE / "saida"
CACHE = HERE / "cache_openalex"

INCLUDED = "Y - Included in the revision"
MISSED_ELIGIBLE = [297, 793, 1054, 1276]   # eligible for the authors, rejected by the LLM pipeline

API = "https://api.openalex.org"
SELECT = ("id,doi,display_name,publication_year,type,type_crossref,primary_location,"
          "abstract_inverted_index,keywords,topics,referenced_works,cited_by_count,language")
TOL_ANO = 1   # same tolerance as the notebook

# ---------------------------------------------------------------------------
# Same rules as proc_refs_epdm_AGO_2026_v3.ipynb (cells "Chaves normalizadas", "String de Busca",
# "Revisões"). Keep them identical; if the notebook changes, copy the change here.
# ---------------------------------------------------------------------------
GENERICOS = {'editorial', 'preface', 'foreword', 'introduction', 'index', 'front matter', 'back matter',
             'table of contents', 'keynote', 'title page', 'guest editorial', 'message from the chairs',
             'conference program', 'author index', 'committees'}

GRUPOS = {
    'G1_industrial': [
        r'industr', r'manufactur', r'\bIIoT\b', r'smart (?:factor|manufactur|industr|plant|production)',
        r'\bmachin(?:e|es|ery)\b(?![\s-]+learn)', r'machine tool', r'equipment', r'\bplant\b',
        r'production line', r'cyber[- ]physical', r'industry 4\.0',
        r'\bmotor', r'bearing', r'gearbox', r'\bpump', r'turbine', r'compressor', r'\bcnc\b', r'spindle',
        r'rotating', r'actuator', r'\bhvac\b', r'conveyor', r'transformer fault', r'\bvalve',
    ],
    'G2_manutencao': [
        r'predictive', r'prescriptive', r'maintenance', r'condition[- ]based', r'condition monitoring',
        r'health monitoring', r'monitoring', r'\bfault', r'failure', r'diagnos', r'anomal', r'prognos',
        r'remaining useful life', r'\bRUL\b', r'degradation', r'\bwear\b', r'health (?:index|state|assessment)',
    ],
    'G3_embarcado': [
        r'embedded', r'microcontroller', r'\bmcu', r'\bedge\b', r'\bfog\b', r'tinyml', r'\btiny',
        r'low[- ]?power', r'real[- ]time', r'resource[- ]?(?:constrained|limited)', r'lightweight',
        r'model compression', r'quantiz', r'pruning', r'distillation',
        r'on[- ]?device', r'on[- ]?board', r'single[- ]board', r'raspberry', r'esp-?32', r'stm32', r'arduino',
        r'jetson', r'fpga', r'cortex-?m', r'risc-?v', r'smart sensor', r'sensor node', r'iot device',
    ],
    'G4_inteligencia': [
        r'learn', r'\bAI\b', r'\bML\b', r'tinyml', r'intelligen', r'neural network', r'smart system',
        r'data[- ]driven', r'\bdnn', r'\bcnn', r'\brnn', r'\blstm', r'\bgru\b', r'transformer(?! fault)',
        r'autoencoder', r'random forest', r'decision tree', r'xgboost', r'gradient boost', r'\bsvm\b',
        r'support vector', r'k-?nearest', r'\bknn\b', r'k-?means', r'clustering', r'isolation forest',
        r'classifier', r'classification', r'regression',
    ],
}

RV_TITULO = r'\b(?:review|survey)\b'
RV_KEYWORDS = r'\b(?:systematic (?:literature )?review|literature review|survey|review|scoping review|mapping study)\b'
_adj = r'(?:(?:systematic|comprehensive|literature|scoping|critical|bibliometric|structured|narrative|brief|extensive|thorough)\s+)*'
_nao_relacionado = r'(?!\s+(?:of\s+)?(?:the\s+)?(?:related|existing|previous|prior|recent)\s+(?:work|studies|approaches|methods|literature))'
RV_RESUMO = (
    r'\b(?:this|the present|the current)\s+' + _adj + r'(?:literature\s+)?(?:review|survey)\b' + _nao_relacionado + '|'
    r'\b(?:this|the present)\s+(?:paper|article|study|work|chapter|manuscript)\s+(?:presents|provides|offers|conducts|reports|is)\s+(?:a|an)\s+'
        + _adj + r'(?:literature\s+)?(?:review|survey|overview|mapping)\b|'
    r'\b(?:this|the present)\s+(?:paper|article|study|work|chapter)\s+(?:systematically\s+|comprehensively\s+)?(?:reviews|surveys)\b|'
    r'\bwe\s+(?:present|conduct|conducted|perform|performed|provide|carry out|carried out)\s+(?:a|an)\s+'
        + _adj + r'(?:literature\s+)?(?:review|survey|mapping)\b|'
    r'\bwe\s+(?:systematically\s+|comprehensively\s+|critically\s+)?(?:review|survey)\b' + _nao_relacionado + '|'
    r'\b(?:systematic literature review|systematic review|scoping review|systematic mapping)\s+(?:was|is)\s+(?:conducted|performed|carried out)\b'
)

# OpenAlex work types -> categories of the notebook (None = excluded, as in doc_type_map)
TYPE_MAP = {
    'article': 'article',            # journal articles and conference papers (type_crossref tells them apart)
    'conference-paper': 'conf_paper',
    'book-chapter': 'book_chapter',
    'review': 'review',
    'preprint': None,                # not peer reviewed (criterion C6)
    'book': None, 'dissertation': None, 'dataset': None, 'editorial': None, 'erratum': None,
    'letter': None, 'paratext': None, 'other': None, 'peer-review': None, 'standard': None,
    'report': None, 'retraction': None, 'supplementary-materials': None, 'libguides': None,
    'reference-entry': None, 'grant': None,
}


def norm_title(t):
    t = str(t)
    t = re.sub(r'\\[a-zA-Z]+\s*', ' ', t)
    t = re.sub(r'[{}$\\]', '', t)
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()
    t = re.sub(r'[^a-z0-9]+', ' ', t.lower())
    return t.strip()


def norm_doi(d):
    d = str(d).strip().lower()
    d = re.sub(r'^(https?://)?(dx\.)?doi\.org/', '', d)
    d = re.sub(r'^doi:\s*', '', d)
    return d if d.startswith('10.') else ''


def generic(tn):
    return tn in GENERICOS or len(tn.split()) < 4


# ---------------------------------------------------------------------------
# OpenAlex
# ---------------------------------------------------------------------------
def get(path, params=None, tries=5):
    params = dict(params or {})
    if os.environ.get("OPENALEX_MAILTO"):
        params["mailto"] = os.environ["OPENALEX_MAILTO"]
    url = API + path + ("?" + urllib.parse.urlencode(params, safe=":|,*") if params else "")
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "snowballing-slr"}),
                                        timeout=60) as r:
                time.sleep(0.12)   # stays below OpenAlex's limit of 10 requests per second
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if k == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if k == tries - 1:
                raise
        time.sleep(2 ** k)


def short_id(w):
    return str(w).rsplit("/", 1)[-1]


def abstract_text(inv):
    if not inv:
        return ""
    pos = [(i, w) for w, idx in inv.items() for i in idx]
    return " ".join(w for _, w in sorted(pos))


def to_record(w):
    loc = w.get("primary_location") or {}
    src = (loc.get("source") or {}).get("display_name") or ""
    return {
        "openalex_id": short_id(w["id"]),
        "doi": norm_doi(w.get("doi") or ""),
        "title": (w.get("display_name") or "").strip(),
        "year": w.get("publication_year"),
        "src_title": src,
        "type": w.get("type") or "",
        "type_crossref": w.get("type_crossref") or "",
        "language": w.get("language") or "",
        "abstract": abstract_text(w.get("abstract_inverted_index")),
        "author_keywords": "; ".join(k.get("display_name", "") for k in (w.get("keywords") or [])),
        "index_keywords": "; ".join(t.get("display_name", "") for t in (w.get("topics") or [])),
        "cited_by": w.get("cited_by_count"),
    }


def find_seed(doi, title):
    """Locates a seed in OpenAlex by DOI; without DOI (or not found), by title (similarity >= 0.9)."""
    if doi:
        w = get(f"/works/doi:{doi}", {"select": SELECT})
        if w:
            return w, "doi"
    if title:
        q = re.sub(r"[^\w\s-]", " ", title)[:250]
        res = get("/works", {"filter": f"title.search:{q}", "per-page": 5, "select": SELECT}) or {}
        best = max(res.get("results", []), default=None,
                   key=lambda r: SequenceMatcher(None, norm_title(r.get("display_name")), norm_title(title)).ratio())
        if best and SequenceMatcher(None, norm_title(best.get("display_name")), norm_title(title)).ratio() >= 0.9:
            return best, "title"
    return None, "not found"


def fetch_works(ids):
    """Metadata of many works, 50 per request."""
    out = {}
    ids = list(ids)
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        res = get("/works", {"filter": "openalex:" + "|".join(chunk), "per-page": 50, "select": SELECT}) or {}
        for w in res.get("results", []):
            out[short_id(w["id"])] = w
        print(f"  metadata {min(i + 50, len(ids))}/{len(ids)}", end="\r")
    print()
    return out


def fill_abstracts(df):
    """OpenAlex omits many abstracts (publisher restrictions). For new records without one, tries the free
    Semantic Scholar API by DOI (batches of 500, cached). Without this, the search-string filter would see
    only the title of those records, which the database records never had to pass with."""
    cache_f = CACHE / "semantic_scholar_abstracts.json"
    cache = json.loads(cache_f.read_text(encoding="utf-8")) if cache_f.exists() else {}
    need = [d for d in df.loc[(df["abstract"] == "") & (df["doi_norm"] != ""), "doi_norm"] if d not in cache]
    for i in range(0, len(need), 500):
        chunk = need[i:i + 500]
        body = json.dumps({"ids": [f"DOI:{d}" for d in chunk]}).encode()
        for k in range(6):
            try:
                req = urllib.request.Request(
                    "https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract",
                    data=body, headers={"Content-Type": "application/json", "User-Agent": "snowballing-slr"})
                with urllib.request.urlopen(req, timeout=120) as r:
                    res = json.loads(r.read().decode("utf-8"))
                break
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
                if k == 5:
                    raise
                time.sleep(5 * 2 ** k)   # 429 = rate limit of the free API
        for d, r in zip(chunk, res):
            cache[d] = (r or {}).get("abstract") or ""
        cache_f.write_text(json.dumps(cache), encoding="utf-8")
        print(f"  Semantic Scholar abstracts {min(i + 500, len(need))}/{len(need)}")
        time.sleep(1.5)
    df["abstract_source"] = df["abstract"].map(lambda a: "openalex" if a else "")
    sem = df["abstract"] == ""
    df.loc[sem, "abstract"] = df.loc[sem, "doi_norm"].map(lambda d: cache.get(d, "") or "")
    df.loc[sem & (df["abstract"] != ""), "abstract_source"] = "semantic_scholar"
    return df


def citing_works(seed_id):
    out, cursor = [], "*"
    while cursor:
        res = get("/works", {"filter": f"cites:{seed_id}", "per-page": 200, "cursor": cursor, "select": SELECT}) or {}
        out += res.get("results", [])
        cursor = (res.get("meta") or {}).get("next_cursor")
        if not res.get("results"):
            break
    return out


# ---------------------------------------------------------------------------
# Steps
# ---------------------------------------------------------------------------
def load_seeds():
    fa = pd.read_excel(FINAL_ANALYSIS)
    dec = [c for c in fa.columns if str(c).startswith("Val") and "decis" in str(c)][0]
    seeds = fa[fa[dec] == INCLUDED][["Nº", "Título"]].copy()
    ta = pd.read_csv(TA_INPUT, dtype=str).fillna("")
    ta["Nº"] = ta["id"].astype(int)
    seeds = seeds.merge(ta[["Nº", "doi", "title"]], on="Nº", how="left")
    return seeds


def collect(max_seeds=None):
    CACHE.mkdir(exist_ok=True)
    seeds = load_seeds()
    if max_seeds:
        seeds = seeds.head(max_seeds)
    print(f"Seeds: {len(seeds)} included studies")
    seed_rows, links, works = [], [], {}
    for k, s in enumerate(seeds.rename(columns={"Nº": "n", "Título": "titulo"}).itertuples(), 1):
        cache = CACHE / f"seed_{s.n}.json"
        if cache.exists():
            data = json.loads(cache.read_text(encoding="utf-8"))
        else:
            w, how = find_seed(norm_doi(s.doi), s.title or s.titulo)
            data = {"how": how, "work": w, "citing": citing_works(short_id(w["id"])) if w else []}
            cache.write_text(json.dumps(data), encoding="utf-8")
        w = data["work"]
        refs = [short_id(r) for r in (w or {}).get("referenced_works", [])]
        seed_rows.append({"Nº": s.n, "doi": s.doi, "title": s.title or s.titulo, "found_by": data["how"],
                          "openalex_id": short_id(w["id"]) if w else "",
                          "n_backward": len(refs), "n_forward": len(data["citing"])})
        for r in refs:
            links.append({"openalex_id": r, "relation": "backward", "seed": s.n})
        for c in data["citing"]:
            works[short_id(c["id"])] = c
            links.append({"openalex_id": short_id(c["id"]), "relation": "forward", "seed": s.n})
        print(f"  seed {k}/{len(seeds)} Nº {s.n}: {data['how']}, {len(refs)} references, "
              f"{len(data['citing'])} citations")
    # metadata of the backward works (cached)
    meta_cache = CACHE / "works.json"
    cached = json.loads(meta_cache.read_text(encoding="utf-8")) if meta_cache.exists() else {}
    cached.update(works)
    missing = {l["openalex_id"] for l in links} - set(cached)
    if missing:
        print(f"Fetching metadata of {len(missing)} works...")
        cached.update(fetch_works(sorted(missing)))
    meta_cache.write_text(json.dumps(cached), encoding="utf-8")
    return pd.DataFrame(seed_rows), pd.DataFrame(links), cached


def identified_records():
    """The 6,273 records of the database search (all outputs of the notebook together)."""
    parts = []
    for name in ["refs_ago_2026_v3.csv", "surveys_ago_2026_v3.csv", "duplicados_removidos_ago_2026_v3.csv"]:
        parts.append(pd.read_csv(BASES / name, sep=";", dtype=str))
    for name in ["excluidos_tipo_ago_2026_v3.xlsx", "excluidos_filtro_ago_2026_v3.xlsx"]:
        parts.append(pd.read_excel(BASES / name, dtype=str))
    ids = pd.concat([p.reindex(columns=["id", "title", "year", "doi"]) for p in parts], ignore_index=True)
    ids["doi_norm"] = ids["doi"].fillna("").map(norm_doi)
    ids["title_norm"] = ids["title"].fillna("").map(norm_title)
    ids["year"] = pd.to_numeric(ids["year"], errors="coerce")
    return ids


def filter_steps(seeds, links, works):
    flow = []

    def reg(step, n, obs=""):
        flow.append({"etapa": step, "n": int(n), "obs": obs})
        print(f"{step}: {n}" + (f"  ({obs})" if obs else ""))

    reg("Sementes (estudos incluídos)", len(seeds))
    reg("Sementes localizadas no OpenAlex", (seeds["openalex_id"] != "").sum(),
        ", ".join(f"{k}: {v}" for k, v in seeds["found_by"].value_counts().items()))
    reg("Ligações backward (referências)", (links["relation"] == "backward").sum())
    reg("Ligações forward (citações)", (links["relation"] == "forward").sum())

    rel = (links.groupby("openalex_id")
           .agg(relation=("relation", lambda s: "; ".join(sorted(set(s)))),
                seeds=("seed", lambda s: "; ".join(str(x) for x in sorted(set(s)))))
           .reset_index())
    recs = pd.DataFrame([to_record(works[i]) for i in rel["openalex_id"] if i in works])
    no_meta = len(rel) - len(recs)
    df = rel.merge(recs, on="openalex_id")
    reg("Trabalhos únicos coletados", len(rel), f"{no_meta} sem metadados no OpenAlex" if no_meta else "")
    df["title_norm"] = df["title"].map(norm_title)
    df["doi_norm"] = df["doi"]
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df = df[df["title_norm"] != ""].reset_index(drop=True)

    # 1) duplicates among the candidates
    df["_tem_resumo"] = (df["abstract"].str.len() > 0).astype(int)
    df = df.sort_values(["_tem_resumo", "openalex_id"], ascending=[False, True]).reset_index(drop=True)
    keep, dup = [], []
    seen_doi, seen_title = {}, {}
    for i, r in df.iterrows():
        j = seen_doi.get(r["doi_norm"]) if r["doi_norm"] else None
        if j is None and not generic(r["title_norm"]):
            for k in seen_title.get(r["title_norm"], []):
                o = df.loc[k]
                if (not r["doi_norm"] or not o["doi_norm"] or r["doi_norm"] == o["doi_norm"]) and \
                        (pd.isna(r["year"]) or pd.isna(o["year"]) or abs(r["year"] - o["year"]) <= TOL_ANO):
                    j = k
                    break
        if j is not None:
            dup.append(i)
            continue
        keep.append(i)
        if r["doi_norm"]:
            seen_doi[r["doi_norm"]] = i
        seen_title.setdefault(r["title_norm"], []).append(i)
    reg("Duplicados entre os candidatos", len(dup))
    df = df.loc[keep].reset_index(drop=True)

    # 2) already identified by the database search
    ident = identified_records()
    by_doi = dict(zip(ident["doi_norm"], ident["id"]))
    by_title = {}
    for r in ident.itertuples():
        if r.title_norm and not generic(r.title_norm):
            by_title.setdefault(r.title_norm, []).append(r)
    match, check = [], []
    for r in df.itertuples():
        m = by_doi.get(r.doi_norm) if r.doi_norm else None
        same_title = by_title.get(r.title_norm, [])
        if not m:
            for o in same_title:
                if (not r.doi_norm or not o.doi_norm or r.doi_norm == o.doi_norm) and \
                        (pd.isna(r.year) or pd.isna(o.year) or abs(r.year - o.year) <= TOL_ANO):
                    m = o.id
                    break
        if not m and same_title:   # same title, but different DOI or distant year: kept, listed for checking
            check.append(r.openalex_id)
        match.append(m or "")
    df["ja_identificado"] = match
    ja = df[df["ja_identificado"] != ""]
    df = df[df["ja_identificado"] == ""].copy()
    df["conferir_mesmo_titulo"] = df["openalex_id"].isin(set(check))
    reg("Já identificados na busca nas bases (removidos)", len(ja))
    reg("Novos registros", len(df), f"{df['conferir_mesmo_titulo'].sum()} com título igual e DOI diferente (conferir)")
    n0 = (df["abstract"] == "").sum()
    df = fill_abstracts(df)
    reg("Resumos completados pelo Semantic Scholar", (df["abstract_source"] == "semantic_scholar").sum(),
        f"{n0} novos registros estavam sem resumo no OpenAlex; continuam sem resumo: {(df['abstract'] == '').sum()}")

    # 3) document type
    df["doc_type"] = df["type"].map(lambda t: TYPE_MAP.get(t, "nao_mapeado"))
    df.loc[(df["type"] == "article") & (df["type_crossref"] == "proceedings-article"), "doc_type"] = "conf_paper"
    df.loc[df["type_crossref"] == "proceedings", "doc_type"] = None
    excl_tipo = df[df["doc_type"].isna() | (df["doc_type"] == "nao_mapeado")]
    df = df.drop(excl_tipo.index)
    reg("Excluídos por tipo de documento", len(excl_tipo),
        ", ".join(f"{k}: {v}" for k, v in excl_tipo["type"].value_counts().items()))

    # 4) search string
    texto = df[["title", "abstract", "author_keywords", "index_keywords"]].fillna("").agg(" ".join, axis=1)
    ok = pd.DataFrame({g: texto.str.contains("(?:" + "|".join(t) + ")", case=False, regex=True)
                       for g, t in GRUPOS.items()}, index=df.index)
    passa = ok.all(axis=1)
    excl_filtro = df[~passa].copy()
    excl_filtro["grupos_ausentes"] = ok[~passa].apply(lambda r: ", ".join(g for g, v in r.items() if not v), axis=1)
    df = df[passa]
    reg("Excluídos pelo filtro automatizado (string de busca)", len(excl_filtro),
        f"{(excl_filtro['abstract'] == '').sum()} deles sem resumo (filtro aplicado só a título e palavras-chave)")

    # 5) reviews
    rv = pd.DataFrame({
        "tipo da base": df["doc_type"].eq("review"),
        "título": df["title"].str.contains(RV_TITULO, case=False, regex=True, na=False),
        "palavras-chave": df["author_keywords"].str.contains(RV_KEYWORDS, case=False, regex=True, na=False),
        "resumo": df["abstract"].str.contains(RV_RESUMO, case=False, regex=True, na=False),
    }, index=df.index)
    eh = rv.any(axis=1)
    revisoes = df[eh].copy()
    revisoes["motivo_revisao"] = rv[eh].apply(lambda r: ", ".join(k for k, v in r.items() if v), axis=1)
    final = df[~eh].copy()
    reg("Marcados como revisão/survey (conferir manualmente)", len(revisoes))
    final = final.sort_values(["relation", "openalex_id"]).reset_index(drop=True)
    final.insert(0, "id", ["S%05d" % (i + 1) for i in range(len(final))])
    reg("Candidatos para a triagem por título/resumo", len(final),
        f"{(final['abstract'] == '').sum()} sem resumo")
    return flow, ja, excl_tipo, excl_filtro, revisoes, final


def check_missed(links, works, ja):
    """Were the 4 eligible studies lost by the pipeline reached by the snowballing?"""
    ta = pd.read_csv(TA_INPUT, dtype=str).fillna("")
    rows = []
    collected = {i: to_record(works[i]) for i in links["openalex_id"].unique() if i in works}
    for n in MISSED_ELIGIBLE:
        r = ta[ta["id"] == str(n)].iloc[0]
        d, t = norm_doi(r["doi"]), norm_title(r["title"])
        hit = [i for i, w in collected.items() if (d and w["doi"] == d) or norm_title(w["title"]) == t]
        via = links[links["openalex_id"].isin(hit)]
        rows.append({"Nº": n, "title": r["title"], "doi": r["doi"], "encontrado": bool(hit),
                     "via": "; ".join(f"{x.relation} da semente {x.seed}" for x in via.itertuples())})
    return pd.DataFrame(rows)


def estimate(n_candidates):
    """Cost of screening n new candidates, from the tokens saved in the original JSONs. No API call."""
    prices = {"us.anthropic.claude-sonnet-5-5": (2.0, 10.0), "us.openai.gpt-6-luna": (0.10, 0.50),
              "grok-4.20-0309-reasoning": (1.25, 2.50), "us.xai.grok-4.6": (2.20, 6.60)}

    def avg_cost(folder):
        costs = []
        for f in folder.glob("*.json"):
            j = json.loads(f.read_text(encoding="utf-8"))
            u = j.get("usage") or j
            if u.get("input_tokens") is not None and u.get("output_tokens") is not None:
                p = prices[j["model"]]
                costs.append(u["input_tokens"] / 1e6 * p[0] + u["output_tokens"] / 1e6 * p[1])
        return sum(costs) / len(costs), len(costs)

    rows = []
    ta_total = 0
    for m in ["us.anthropic.claude-sonnet-5-5", "us.openai.gpt-6-luna", "grok-4.20-0309-reasoning"]:
        c, n = avg_cost(TA_JSON / m)
        ta_total += c * n_candidates
        rows.append({"etapa": "título e resumo", "modelo": m, "custo_medio_por_artigo_usd": round(c, 5),
                     "base_jsons": n, "artigos": n_candidates, "custo_estimado_usd": round(c * n_candidates, 2)})
    pass_rate, access_rate = 615 / 1996, 551 / 615   # rates of the original screening
    n_ft = round(n_candidates * pass_rate * access_rate)
    c, n = avg_cost(FT_JSON / "us.anthropic.claude-sonnet-5-5")
    rows.append({"etapa": "texto completo (só Claude, regra adotada)", "modelo": "us.anthropic.claude-sonnet-5-5",
                 "custo_medio_por_artigo_usd": round(c, 5), "base_jsons": n, "artigos": n_ft,
                 "custo_estimado_usd": round(c * n_ft, 2)})
    est = pd.DataFrame(rows)
    print(est.to_string(index=False))
    print(f"Total estimado: US$ {est['custo_estimado_usd'].sum():.2f} "
          f"(texto completo supõe {pass_rate:.1%} aprovados em título/resumo e {access_rate:.1%} com PDF)")
    return est


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--max-seeds", type=int, help="use only the first N seeds (test)")
    ap.add_argument("--only-filter", action="store_true", help="no network: reapply the steps to the cache")
    ap.add_argument("--estimate", action="store_true", help="estimate the LLM screening cost (no API call)")
    a = ap.parse_args()
    if a.only_filter and not (CACHE / "works.json").exists():
        sys.exit("No cache yet: run once without --only-filter.")
    OUT.mkdir(exist_ok=True)
    seeds, links, works = collect(a.max_seeds)
    flow, ja, excl_tipo, excl_filtro, revisoes, final = filter_steps(seeds, links, works)
    missed = check_missed(links, works, ja)
    print("\nEstudos elegíveis perdidos pelo pipeline:")
    print(missed[["Nº", "encontrado", "via"]].to_string(index=False))

    cols = ["id", "doi", "title", "abstract", "year", "src_title", "type", "type_crossref", "doc_type",
            "language", "author_keywords", "index_keywords", "cited_by", "relation", "seeds", "openalex_id",
            "abstract_source", "conferir_mesmo_titulo"]
    final[cols].to_csv(OUT / "candidatos_snowballing.csv", index=False, encoding="utf-8-sig")
    seeds.to_csv(OUT / "sementes_openalex.csv", index=False, encoding="utf-8-sig")
    links.to_csv(OUT / "ligacoes_backward_forward.csv", index=False, encoding="utf-8-sig")
    ja.drop(columns=["_tem_resumo"]).to_csv(OUT / "removidos_ja_identificados.csv", index=False, encoding="utf-8-sig")
    excl_tipo.drop(columns=["_tem_resumo"]).to_csv(OUT / "excluidos_tipo.csv", index=False, encoding="utf-8-sig")
    excl_filtro.drop(columns=["_tem_resumo"]).to_csv(OUT / "excluidos_filtro.csv", index=False, encoding="utf-8-sig")
    revisoes.drop(columns=["_tem_resumo"]).to_csv(OUT / "revisoes_surveys.csv", index=False, encoding="utf-8-sig")
    missed.to_csv(OUT / "verificacao_elegiveis_perdidos.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(flow).to_csv(OUT / "fluxo_snowballing.csv", sep=";", index=False, encoding="utf-8-sig")
    if a.estimate:
        estimate(len(final)).to_csv(OUT / "estimativa_custo_triagem.csv", index=False, encoding="utf-8-sig")
    print(f"\nArquivos em {OUT}")


if __name__ == "__main__":
    main()
