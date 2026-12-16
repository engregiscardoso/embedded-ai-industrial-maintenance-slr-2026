"""Full-text step of the snowballing with the script of the review (3_triagem_texto_completo/triagem_texto_completo.py).

triagem_texto_completo.py is not changed. This wrapper only adapts three things to the snowballing:
  - reads from "Final Analysis.xlsx" only the snowballing rows (Nº starting with "S") with filter >= 2;
  - matches each article to its PDF by the id at the start of the file name ("S00001 - <title>.pdf"),
    instead of comparing titles;
  - keeps the extracted Markdown in triagem_llm/texto_completo/_extracted (one <file name>.md per PDF).
Extraction (pymupdf4llm), section split, prompt, model calls and outputs are those of the review.

Called by rodar_triagem_llm.py (texto-completo); every option of triagem_texto_completo.py is accepted, e.g.:
    python texto_completo_snowballing.py snowballing_pdfs --articles "..\\Final Analysis.xlsx" --output triagem_llm\\texto_completo --extract-only

Later rounds: --rodada N (N >= 2) takes only the rows with Snowballing = "Y-N" that have at least --min-filter
(default 2) answers starting with "Y" in the three "(abstract and title)" columns ("Y - No abstract" counts) and
whose Access is not "No access". The Markdown goes to triagem_llm/rodada<N>/texto_completo/_extracted.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINAL = HERE.parent
sys.path[:0] = [str(FINAL / "3_triagem_texto_completo"), str(FINAL / "2_triagem_titulo_resumo")]

import triagem_texto_completo as ft  # noqa: E402

RODADA = 1
if "--rodada" in sys.argv:   # option of this wrapper only; removed before triagem_texto_completo.py reads argv
    i = sys.argv.index("--rodada")
    RODADA = int(sys.argv[i + 1])
    del sys.argv[i:i + 2]

if RODADA >= 2:
    ft.EXTRACT_CACHE = HERE / "triagem_llm" / f"rodada{RODADA}" / "texto_completo" / "_extracted"
else:
    ft.EXTRACT_CACHE = HERE / "triagem_llm" / "texto_completo" / "_extracted"
_read_articles = ft.read_articles


def read_articles(path, sheet=None, select="filter", min_filter=2):
    if RODADA < 2:
        return {a: t for a, t in _read_articles(path, sheet, select, min_filter).items() if re.fullmatch(r"S\d{5}", a)}
    import pandas as pd
    df = pd.read_excel(path, sheet_name=sheet or 0, dtype=str).fillna("")
    df = df[df["Snowballing"].str.strip() == f"Y-{RODADA}"]
    cols = [c for c in df.columns if str(c).lower().startswith("api ") and "abstract" in str(c).lower()]
    votes = df[cols].apply(lambda c: c.str.strip().str.upper().str.startswith("Y")).sum(axis=1)
    df = df[(votes >= min_filter) & (df["Access"].str.strip().str.lower() != "no access")]
    return {r["Nº"]: r["Título"] for _, r in df.iterrows() if r["Título"]}


def match_pdfs(titles, pdfs):
    by_id = {}
    for p in pdfs:
        m = re.match(r"(S\d{5})\b", p.name)
        if m:
            by_id.setdefault(m.group(1), p)
    return {a: (by_id[a], "id in file name", 1.0) for a in titles if a in by_id}, {}


ft.read_articles, ft.match_pdfs = read_articles, match_pdfs

# Without --mlflow, Monitor.log() of the review script reads self.mlflow, which only exists when MLflow is on
# (the review always ran with --mlflow). A placeholder lets the run go on without MLflow; nothing is logged.
from types import SimpleNamespace  # noqa: E402
ft.Monitor.mlflow = SimpleNamespace(log_metrics=None, log_table=None, log_artifact=None, end_run=None)

if __name__ == "__main__":
    ft.main()
