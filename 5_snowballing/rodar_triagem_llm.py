"""
LLM screening of the snowballing candidates, with the same scripts, prompt and models as the review.

Every answer is saved as one JSON per article and model (same fields as in the review), so nothing is
paid twice: a stopped run can simply be started again.

Steps (run inside this folder):

  1) Title and abstract, one model per window (Claude, GPT and Grok 4.6 via Amazon Bedrock; Grok goes
     through grok_bedrock.py, which runs triagem_llm.py with the Bedrock Grok of the full-text step):
        python rodar_triagem_llm.py titulo-resumo --model claude --executar
        python rodar_triagem_llm.py titulo-resumo --model gpt --executar
        python rodar_triagem_llm.py titulo-resumo --model grok --executar
     -> triagem_llm/titulo_resumo_strict/<model>/<id>.json, summary.csv, details_<model>.csv

  2) Consolidation (no API): builds "Snowballing Analysis.xlsx", one row per candidate with the decision of
     each model and "Abstract and Title Filter" (number of models that included it; >= 2 goes on).
        python rodar_triagem_llm.py consolidar

  3) Full text, Claude only (the rule adopted in the review), for the snowballing rows of "Final Analysis.xlsx"
     (Nº S00001...) with filter >= 2. PDFs in snowballing_pdfs ("S00001 - <title>.pdf"; not distributed, copyright):
        python rodar_triagem_llm.py texto-completo --extract-only     # PDF -> Markdown, no API
        python rodar_triagem_llm.py texto-completo --estimate
        python rodar_triagem_llm.py texto-completo --executar
     -> triagem_llm/texto_completo/us.anthropic.claude-sonnet-5-5/<id>.json, summary_fulltext.xlsx...
     Then run "consolidar" again to add the full-text decision to the spreadsheet.

  Later rounds (snowballing_rodada.py, candidates in saida_rodada<N>/): add --rodada N to any step, e.g.
        python rodar_triagem_llm.py titulo-resumo --rodada 2 --model claude --executar
        python rodar_triagem_llm.py consolidar --rodada 2
        python rodar_triagem_llm.py texto-completo --rodada 2 --extract-only
        python rodar_triagem_llm.py texto-completo --rodada 2 --executar
     -> triagem_llm/rodada<N>/titulo_resumo_strict/..., triagem_llm/rodada<N>/texto_completo/...,
        "Snowballing Analysis rodada<N>.xlsx"
     Full text of round N takes the rows of "Final Analysis.xlsx" with Snowballing = "Y-N", at least 2 "Y..."
     in the three (abstract and title) columns and Access different from "No access".

**Without --executar nothing is sent to any API**: the script only prints the command and the estimated cost.
Keys, as in the review: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and AWS_REGION=us-east-2
(environment variables, never in the code).
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
FINAL = HERE.parent
TA_SCRIPT = FINAL / "2_triagem_titulo_resumo" / "triagem_llm.py"
GROK_SCRIPT = HERE / "grok_bedrock.py"                # triagem_llm.py with Grok 4.6 on Bedrock
FT_SCRIPT = HERE / "texto_completo_snowballing.py"   # triagem_texto_completo.py adapted to the S ids
FINAL_ANALYSIS = FINAL / "Final Analysis.xlsx"      # the snowballing rows (Nº S00001...) are in this workbook
PDFS = HERE / "snowballing_pdfs"
CANDIDATES = HERE / "saida" / "candidatos_snowballing.csv"
WORK = HERE / "triagem_llm"                         # every LLM answer of the snowballing goes here
TA_OUT = WORK / "titulo_resumo"                     # triagem_llm.py adds "_strict"
TA_DIR = WORK / "titulo_resumo_strict"
FT_DIR = WORK / "texto_completo"
SHEET = HERE / "Snowballing Analysis.xlsx"

MODELS_TA = {"claude": "us.anthropic.claude-sonnet-5-5", "gpt": "us.openai.gpt-6-luna",
             "grok": "us.xai.grok-4.6"}
FT_MODEL = "us.anthropic.claude-sonnet-5-5"
REVIEW_TA = FINAL / "2_triagem_titulo_resumo" / "results_triagem_teste_strict"
REVIEW_FT = FINAL / "3_triagem_texto_completo" / "results_fulltext_strict"
PRICES = {"us.anthropic.claude-sonnet-5-5": (2.0, 10.0), "us.openai.gpt-6-luna": (0.10, 0.50),
          "grok-4.20-0309-reasoning": (1.25, 2.50), "us.xai.grok-4.6": (2.20, 6.60)}
# folder of the review whose average token use is the basis of the estimate (no Grok 4.6 run on titles there)
REFERENCE_TA = {"us.xai.grok-4.6": "grok-4.20-0309-reasoning"}


def avg_cost(folder, model=None):
    c = []
    for f in Path(folder).glob("*.json"):
        j = json.loads(f.read_text(encoding="utf-8"))
        u = j.get("usage") or j
        if u.get("input_tokens") is not None and u.get("output_tokens") is not None:
            p = PRICES[model or j["model"]]
            c.append(u["input_tokens"] / 1e6 * p[0] + u["output_tokens"] / 1e6 * p[1])
    return sum(c) / len(c) if c else 0.0


def answered(folder):
    return {f.stem for f in Path(folder).glob("*.json")} if Path(folder).exists() else set()


def run(cmd, cwd, execute):
    env = dict(os.environ, PYTHONPATH=str(TA_SCRIPT.parent) + os.pathsep + os.environ.get("PYTHONPATH", ""))
    print("Command:\n  " + " ".join(f'"{c}"' if " " in str(c) else str(c) for c in cmd))
    if not execute:
        print("\nNothing was sent (no --executar). Add --executar to run it; this step is paid.")
        return 0
    TA_OUT.parent.mkdir(parents=True, exist_ok=True)
    return subprocess.call([str(c) for c in cmd], cwd=str(cwd), env=env)


def titulo_resumo(a):
    model = MODELS_TA[a.model]
    ids = set(pd.read_csv(CANDIDATES, dtype=str)["id"])
    todo = ids - answered(TA_DIR / model.replace("/", "_"))
    est = len(todo) * avg_cost(REVIEW_TA / REFERENCE_TA.get(model, model), model)
    print(f"{model}: {len(ids)} candidates, {len(ids) - len(todo)} already answered, {len(todo)} to send; "
          f"estimated cost US$ {est:.2f} (average cost per article in the review)\n")
    script = GROK_SCRIPT if a.model == "grok" else TA_SCRIPT
    cmd = [sys.executable, script, CANDIDATES, "--output", TA_OUT, "--model", a.model]
    if a.limit:
        cmd += ["--limit", a.limit]
    return run(cmd, HERE, a.executar)


def consolidar(_a):
    cand = pd.read_csv(CANDIDATES, dtype=str).fillna("")
    out = pd.DataFrame({"Nº": cand["id"], "Título": cand["title"], "DOI": cand["doi"], "Ano": cand["year"],
                        "Relação": cand["relation"], "Sementes (Nº)": cand["seeds"]})
    label = {"INCLUDE": "Y", "EXCLUDE": "N"}
    for short, model in MODELS_TA.items():
        d = {f.stem: json.loads(f.read_text(encoding="utf-8")).get("decision")
             for f in (TA_DIR / model).glob("*.json")} if (TA_DIR / model).exists() else {}
        out[f"API {short.capitalize() if short != 'gpt' else 'GPT'} (abstract and title)"] = \
            out["Nº"].map(lambda i: label.get(d.get(i), ""))
    ta_cols = [c for c in out.columns if c.endswith("(abstract and title)")]
    out["Abstract and Title Filter"] = (out[ta_cols] == "Y").sum(axis=1)
    ft = {f.stem: json.loads(f.read_text(encoding="utf-8")).get("decision")
          for f in (FT_DIR / FT_MODEL).glob("*.json")} if (FT_DIR / FT_MODEL).exists() else {}
    out["API Claude (full text)"] = out["Nº"].map(lambda i: label.get(ft.get(i), ""))
    out["Validação humana"] = ""
    out["Validação humana - autor responsável"] = ""
    out["Validação humana - decisão do autor (Incluir/Excluir)"] = ""
    out["Validação humana - feedback do autor"] = ""
    if SHEET.exists():   # keeps what the authors already typed in the human-validation columns
        old = pd.read_excel(SHEET, dtype=str).fillna("").set_index("Nº")
        for c in [c for c in out.columns if c.startswith("Validação humana")]:
            if c in old.columns:
                out[c] = out["Nº"].map(old[c]).fillna("")
    out.to_excel(SHEET, index=False)
    done = {c: (out[c] != "").sum() for c in ta_cols}
    print(f"{SHEET.name}: {len(out)} candidates | answers: { {k: int(v) for k, v in done.items()} } | "
          f"filter >= 2: {(out['Abstract and Title Filter'] >= 2).sum()} | "
          f"full text answered: {(out['API Claude (full text)'] != '').sum()}, "
          f"approved by Claude: {(out['API Claude (full text)'] == 'Y').sum()}")
    return 0


def texto_completo(a):
    sheet = pd.read_excel(FINAL_ANALYSIS, dtype=str).fillna("")
    if a.rodada >= 2:   # rows of this round (Snowballing = Y-N), >= 2 "Y..." on title/abstract, not "No access"
        snow = sheet[sheet["Snowballing"].str.strip() == f"Y-{a.rodada}"]
        cols = [c for c in snow.columns if c.startswith("API ") and "abstract" in c]
        votes = snow[cols].apply(lambda c: c.str.strip().str.upper().str.startswith("Y")).sum(axis=1)
        sel = snow[(votes >= 2) & (snow["Access"].str.strip().str.lower() != "no access")]
        ids = set(sel["Nº"])
        n = len(sel)
    else:
        snow = sheet[sheet["Nº"].astype(str).str.fullmatch(r"S\d{5}")]
        n = (pd.to_numeric(snow["Abstract and Title Filter"], errors="coerce") >= 2).sum()
        ids = None
    pdf_ids = {p.name[:6] for p in Path(a.pdfs).glob("S*.pdf")}
    if ids is not None:
        pdf_ids &= ids
        sem_pdf = sorted(ids - pdf_ids)
        if sem_pdf:
            print(f"Without PDF in {Path(a.pdfs).name} ({len(sem_pdf)}): {' '.join(sem_pdf)}")
    n_pdf = len(pdf_ids)
    todo = len(pdf_ids - answered(FT_DIR / FT_MODEL))
    print(f"Round {a.rodada}: candidates for full text: {n}; with PDF in {Path(a.pdfs).name}: {n_pdf}; "
          f"to send to Claude: {todo}; estimated cost US$ {todo * avg_cost(REVIEW_FT / FT_MODEL):.2f}\n")
    cmd = [sys.executable, FT_SCRIPT, a.pdfs, "--articles", FINAL_ANALYSIS, "--output", FT_DIR]
    if a.rodada >= 2:
        cmd += ["--rodada", a.rodada]
    if a.extract_only or a.estimate:
        cmd += ["--extract-only" if a.extract_only else "--estimate"]
        return run(cmd, HERE, True)   # no API call
    cmd += ["--model", "claude"]
    if a.limit:
        cmd += ["--limit", a.limit]
    return run(cmd, HERE, a.executar)


def set_round(n):
    """Round 1 keeps the original paths; round N >= 2 reads saida_rodada<N>/ and writes to triagem_llm/rodada<N>/,
    so the answers and summaries of each round never overwrite each other."""
    global CANDIDATES, TA_OUT, TA_DIR, FT_DIR, SHEET
    if n >= 2:
        CANDIDATES = HERE / f"saida_rodada{n}" / "candidatos_snowballing.csv"
        TA_OUT = WORK / f"rodada{n}" / "titulo_resumo"
        TA_DIR = WORK / f"rodada{n}" / "titulo_resumo_strict"
        FT_DIR = WORK / f"rodada{n}" / "texto_completo"
        SHEET = HERE / f"Snowballing Analysis rodada{n}.xlsx"
    if not CANDIDATES.exists():
        sys.exit(f"{CANDIDATES} not found: run the snowballing of round {n} first.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="step", required=True)
    rnd = argparse.ArgumentParser(add_help=False)
    rnd.add_argument("--rodada", type=int, default=1,
                     help="snowballing round (default 1; 2 = candidates of saida_rodada2, made by snowballing_rodada.py)")
    p1 = sub.add_parser("titulo-resumo", parents=[rnd], help="title and abstract screening (one model per run)")
    p1.add_argument("--model", choices=list(MODELS_TA), required=True)
    p1.add_argument("--limit", help="only the first N candidates (test)")
    p1.add_argument("--executar", action="store_true", help="really call the API (paid)")
    sub.add_parser("consolidar", parents=[rnd], help='builds "Snowballing Analysis.xlsx" from the saved JSONs (no API)')
    p3 = sub.add_parser("texto-completo", parents=[rnd], help="full-text assessment with Claude (filter >= 2)")
    p3.add_argument("--pdfs", default=str(PDFS), help="folder with the PDFs (default: snowballing_pdfs)")
    p3.add_argument("--extract-only", action="store_true",
                    help="only extract the PDFs to Markdown and split the sections (no API)")
    p3.add_argument("--limit", help="only the first N articles (test)")
    p3.add_argument("--estimate", action="store_true", help="extract the PDFs and estimate tokens/cost (no API)")
    p3.add_argument("--executar", action="store_true", help="really call the API (paid)")
    a = ap.parse_args()
    set_round(a.rodada)
    sys.exit({"titulo-resumo": titulo_resumo, "consolidar": consolidar, "texto-completo": texto_completo}[a.step](a))


if __name__ == "__main__":
    main()
