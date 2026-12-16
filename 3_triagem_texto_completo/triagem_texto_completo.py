"""
Second screening phase (FULL TEXT) with LLMs.

For each selected article:
  1. finds its PDF in the folder (by file name or by the title printed on page 1),
  2. extracts the text (pymupdf4llm by default; Docling optional) and keeps mainly
     INTRODUCTION / METHODOLOGY (incl. architecture) / RESULTS / CONCLUSION (+ the abstract),
     recognising variations such as "Proposed approach", "System architecture",
     "Experimental setup", "Concluding remarks", "Consideracoes finais", ...,
     and drops References / Acknowledgments / Appendix,
  3. sends ONLY that text (not the PDF) to ONE model per run, with the SAME prompt
     (criteria C1-C6, same JSON answer) used in the title + abstract screening (triagem_llm.py);
     only the words that said "title/abstract" now say "text",
  4. saves EVERYTHING: one JSON per article and model (decision, criterion, justification,
     criteria_status, extracted fields, raw response, tokens, cost, sections used), plus
     summary_fulltext.xlsx/.csv, details_<model>.csv and excluded_justifications.xlsx.

Article selection (default): every article of "Final Analysis.xlsx" with
"Abstract and Title Filter" >= 2 (change with --min-filter).

It reuses the clients, API calls and settings of triagem_llm.py (same folder).

Usage (terminal, inside this folder):
  0) no API, no cost: extract the sections and estimate the cost of each model (also logged in MLflow)
    python triagem_texto_completo.py "<PDF folder>" --articles "Final Analysis.xlsx" --estimate --mlflow
  1) small test with one model
    python triagem_texto_completo.py "<PDF folder>" --articles "Final Analysis.xlsx" --model claude --limit 5 --mlflow
  2) full run, ONE model per window (each one is a separate MLflow run; all three use the AWS keys)
    python triagem_texto_completo.py "<PDF folder>" --articles "Final Analysis.xlsx" --model claude --mlflow
    python triagem_texto_completo.py "<PDF folder>" --articles "Final Analysis.xlsx" --model gpt --mlflow
    python triagem_texto_completo.py "<PDF folder>" --articles "Final Analysis.xlsx" --model grok --mlflow
  Runs can be stopped and started again: answers already saved are skipped (nothing is paid twice).
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import time
import sys
from pathlib import Path

import pandas as pd

import triagem_llm as tl

# ----------------------------------------------------------------------------
# 1) SETTINGS
# ----------------------------------------------------------------------------
MODELS = [
    {"label": "Claude", "provider": "bedrock-anthropic", "model": "us.anthropic.claude-sonnet-5-5", "effort": "low"},
    {"label": "GPT",    "provider": "bedrock-openai",    "model": "us.openai.gpt-6-luna"},
    # Grok via Amazon Bedrock (AWS keys and AWS credits, same as Claude/GPT). Phase 1 used grok-4.20-0309-reasoning
    # on the direct xAI API, which Bedrock does not offer; grok-4.6 is the closest version there.
    # "phase1_model" is only used by --estimate to learn the average output tokens from the phase-1 answers.
    {"label": "Grok",   "provider": "bedrock-xai",       "model": "us.xai.grok-4.6",
     "phase1_model": "grok-4.20-0309-reasoning"},
    # {"label": "Grok", "provider": "bedrock-xai", "model": "us.xai.grok-4.7", "phase1_model": "grok-4.20-0309-reasoning"},
    # {"label": "Grok", "provider": "xai", "model": "grok-4.20-0309-reasoning"},  # direct xAI API (XAI_API_KEY)
]
OUTPUT_DIR = Path("results_fulltext_strict")      # new folder: never mixes with the old test in results_fulltext
EXTRACT_CACHE = Path("results_fulltext") / "_extracted"   # Markdown of each PDF (reused, extraction is slow)
PHASE1_DIR = Path("results_triagem_teste_strict")  # phase-1 answers: used to estimate the output tokens
MAX_CHARS = 120_000   # safety limit for the text sent (~30k tokens); if cut, it is recorded in the JSON
PROMPT_TAG = "strict_fulltext"                    # stored in each JSON; a different tag is redone

# ----------------------------------------------------------------------------
# 2) PROMPT = the SAME strict prompt of the title + abstract screening (triagem_llm.py).
#    Criteria, decision rule and JSON format are identical; only the words that refer to the
#    source ("title/abstract") are replaced by "text". The exact prompt sent is saved in
#    <output>/prompt_fulltext.txt and its hash goes into every JSON.
# ----------------------------------------------------------------------------
SOURCE_SWAP = [
    ("Assess the article using ONLY its TITLE and ABSTRACT.",
     "Assess the article using ONLY its TITLE and the FULL-TEXT sections provided (abstract, introduction, "
     "methodology/architecture, results and conclusion)."),
    ("HOW TO JUDGE EACH CRITERION FROM THE ABSTRACT:", "HOW TO JUDGE EACH CRITERION FROM THE TEXT:"),
    ("the abstract shows", "the text shows"),
    ("the abstract makes clear", "the text makes clear"),
    ("are often not detailed in abstracts", "are sometimes not detailed in the text"),
    ("the title/abstract", "the text"),
]


def fulltext_prompt(verbatim=False):
    p = tl.SYSTEM_PROMPT_STRICT
    if verbatim:
        return p
    for a, b in SOURCE_SWAP:
        p = p.replace(a, b)
    left = [w for w in ("abstract shows", "title/abstract", "FROM THE ABSTRACT", "ONLY its TITLE and ABSTRACT") if w in p]
    if left:
        print(f"WARNING: prompt still mentions {left}; check SOURCE_SWAP")
    return p


SYSTEM_PROMPT = fulltext_prompt()

USER_TEMPLATE = "TITLE: {title}\n\n{body}"

# ----------------------------------------------------------------------------
# 3) SECTION NAMES (lower case, no accents; edit freely)
# ----------------------------------------------------------------------------
SECTION_WORDS = {
    "abstract": ["abstract", "resumo", "summary"],
    "introduction": ["introduction", "introducao", "background and motivation", "motivation"],
    "related": ["related work", "related works", "literature review", "literature survey", "state of the art",
                "background", "previous work", "prior work", "review of literature", "trabalhos relacionados",
                "revisao da literatura", "fundamentacao teorica", "preliminaries", "litreature review",
                "literature", "related studies", "related research"],
    "method": ["method", "methods", "methodology", "mythology", "methedology", "methadology", "metodology",
               "methology", "materials and methods", "material and methods",
               "proposed", "approach", "architecture", "system design", "system model", "framework", "design",
               "implementation", "experimental setup", "experimental set-up", "experiment setup", "experiments",
               "experimental", "case study", "setup", "hardware", "deployment", "system overview", "system description",
               "model", "dataset", "data collection", "data description", "problem formulation", "problem statement",
               "metodologia", "materiais e metodos", "arquitetura", "proposta", "implementacao", "desenvolvimento"],
    "results": ["results", "result", "evaluation", "performance", "discussion", "validation", "analysis",
                "resultados", "discussao", "avaliacao"],
    "conclusion": ["conclusion", "conclusions", "concluding", "final remarks", "final considerations", "closing remarks",
                   "summary and future", "future work", "consideracoes finais", "conclusao", "conclusoes"],
    "end": ["references", "reference", "bibliography", "acknowledgment", "acknowledgments", "acknowledgement",
            "acknowledgements", "appendix", "appendices", "funding", "author contributions", "conflict of interest",
            "conflicts of interest", "declaration of competing interest", "data availability", "referencias",
            "agradecimentos", "apendice", "biographies", "about the authors", "nomenclature", "abbreviations"],
}
ORDER = ["end", "conclusion", "abstract", "introduction", "related", "results", "method"]  # first match wins
NOT_A_SECTION = re.compile(r"^(table|tab|fig|figure|algorithm|listing|eq|equation)\b", re.I)  # captions, not sections
MAX_ABSTRACT = 6000      # an "Abstract" block longer than this swallowed the paper (headings not detected): kept as body
RELATED_DROP_MIN_SHARE = 0.5   # related work is dropped only if the rest of the body is at least 50% of (body + related)


def plain(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"<[^>]+>|[*_`#|]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


NUM = re.compile(r"^((\d+(\.\d+)*)|([IVXivx]{1,5})|([A-Ha-h]))\s?([\.\):])?\s+")


def heading_info(raw):
    """Returns (normalized text, depth, numbered?). depth: 1 = '1' / '1.0' / 'I.'; 2 = '2.1' / 'A.' / '1)'; 3 = '2.1.3' ...
    Unnumbered headings get depth 0. The depth of the main sections is decided per paper (see split_sections)."""
    t = plain(raw)
    t = re.sub(r"\b([A-Z]) ([a-z]{2,})", r"\1\2", t)   # "I ntroduction" -> "Introduction" (split drop caps)
    m = NUM.match(t)
    depth, numbered = 0, False
    if m:
        n, sep = m.group(1), m.group(6) or ""
        numbered = True
        if re.fullmatch(r"\d+(\.\d+)*", n):
            depth = len(re.sub(r"(\.0)+$", "", n).split("."))   # "1.0" = "1", "4.5.1" = 3
            if sep == ")":
                depth += 1
        elif len(n) == 1 and n.upper() in "ABCDEFGH":
            depth = 2                      # A. B. C. (subsections in IEEE style)
        else:
            depth = 1                      # roman numerals
        t = t[len(m.group(0)):]
    t = t.lower().strip(" .:-")
    return t, depth, numbered


def classify(t):
    if re.search(r"\bintroduc", t):                  # "Introduction and related work" is the introduction
        return "introduction"
    if "literature" in t or "related work" in t:   # e.g. "Concluding remarks from the literature review"
        return "related"
    for kind in ORDER:
        for w in SECTION_WORDS[kind]:
            if re.search(r"\b" + re.escape(w) + r"\b", t):
                return kind
    return None


STRONG = ("abstract", "introduction", "related", "results", "conclusion", "end")


HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$|^\*\*\s*((?:\d+(?:\.\d+)*|[IVX]+)\.?\s+[A-Z][^*]{2,80}?)\s*\*\*\s*$")


def split_sections(md):
    """Splits the Markdown text into main-section blocks and classifies each one."""
    lines = md.splitlines()
    cand = []
    for i, line in enumerate(lines):
        m = HEADING.match(line.strip())
        if not m:
            continue
        raw = m.group(2) or m.group(3)
        t, depth, numbered = heading_info(raw)
        if not t or len(t) > 90 or NOT_A_SECTION.match(t):
            continue
        cand.append((i, classify(t), plain(raw), numbered, depth))
    # main-section depth of THIS paper: the smallest numbering depth used by at least 2 headings
    # ("1 Introduction" -> 1; book chapters "4.5.1 Introduction" -> 3; "1.0 INTRODUCTION" -> 1)
    depths = [c[4] for c in cand if c[3] and c[4] > 0]
    base = min((d for d in set(depths) if depths.count(d) >= 2), default=1)
    cand = [c for c in cand if not c[3] or c[4] <= base]   # shallower headings are always main sections
    # if the paper numbers its main sections, unnumbered headings only count when they are
    # well-known section names (abstract, references, ...); otherwise e.g. "Monitoring methods" would split a section
    uses_numbers = sum(c[3] for c in cand) >= 3
    marks = [(i, kind, title) for i, kind, title, numbered, _ in cand
             if numbered or not uses_numbers and kind or kind in STRONG]
    blocks = []
    head_end = marks[0][0] if marks else len(lines)
    blocks.append({"kind": "front", "title": "", "text": "\n".join(lines[:head_end])})
    for k, (i, kind, title) in enumerate(marks):
        j = marks[k + 1][0] if k + 1 < len(marks) else len(lines)
        blocks.append({"kind": kind or "other", "title": title, "text": "\n".join(lines[i:j])})
    return blocks


def abstract_from_front(front):
    m = re.search(r"(?is)(?<![a-z])abstract(?![a-z])[\W_]*(.+)", front)
    if not m:
        return ""
    txt = re.split(r"(?i)\n\s*[*_#]*\s*(index terms|keywords|key words)(?![a-z])", m.group(1))[0]
    return txt.strip()[:4000]


JUNK = re.compile("[\ufffd\ue000-\uf8ff]")   # characters of fonts that could not be decoded


def clean_markdown(md):
    """Removes undecodable characters, the picture-text markers and the IEEE download watermark repeated on every page."""
    md = JUNK.sub("", md)
    md = re.sub(r"<!-- (Start|End) of picture text -->", "", md)   # keep the text of figures (device names, ...)
    md = md.replace("<br>", " ")
    md = re.sub(r"(?im)^.*Authorized licensed use limited to.*$", "", md)
    md = re.sub(r"(?im)^.*Downloaded on .* from IEEE Xplore.*$", "", md)
    return md


def text_quality(md, text):
    """ok | empty (no text layer, e.g. scanned PDF) | unreadable (font not decoded) | noisy | short."""
    raw = re.sub(r"\s+", "", md)
    if not raw:
        return "empty"
    junk = len(JUNK.findall(raw)) / len(raw)
    good = len(re.sub(r"\s+", "", clean_markdown(md)))
    if junk > 0.5 and good < 5000:
        return "unreadable"
    if good < 500:
        return "empty"
    if junk > 0.1:
        return "noisy"      # many undecoded characters were removed, the rest is readable
    if len(text) < 6000:
        return "short"
    return "ok"


def build_text(md):
    """Returns (text to send, status, list of sections used).
    Keeps INTRODUCTION, METHODOLOGY (methods, architecture and any unnamed section), RESULTS and CONCLUSION, plus
    the abstract. Drops references/acknowledgments/appendix, and related work only when the rest of the body is
    clearly larger (otherwise the methods were probably merged into it because their heading was not detected).
    Nothing else is dropped: when a heading is missing, its text stays inside the previous block."""
    original, md = md, clean_markdown(md)
    blocks = split_sections(md)
    body = blocks[1:]
    intro_i = next((k for k, b in enumerate(body) if b["kind"] == "introduction"), None)
    # abstract: a short "Abstract" block before the introduction; else taken from the front matter
    abstract, used, parts = "", [], []
    for k, b in enumerate(body):
        if b["kind"] == "abstract":
            if (intro_i is None or k < intro_i) and len(b["text"]) <= MAX_ABSTRACT and not abstract:
                abstract, b["kind"] = b["text"], "abstract_used"
            elif len(b["text"]) > MAX_ABSTRACT:
                b["kind"] = "other"          # the paper is inside this block: keep it as body
            elif intro_i is not None and k > intro_i:
                # "4 Summary and challenges" after the introduction: a closing section
                b["kind"] = "conclusion" if "summary" in b["title"].lower() else "other"
            else:
                b["kind"] = "dropped_abstract"   # "Graphical abstract", "Abstrak" (2nd language)
    # conclusion = the LAST conclusion block; earlier ones (e.g. of a literature review part) are body
    concl = [k for k, b in enumerate(body) if b["kind"] == "conclusion"]
    for k in concl[:-1]:
        body[k]["kind"] = "other"
    last = concl[-1] if concl else None
    # everything after the References block that follows the conclusion is dropped (appendix, biographies, ...);
    # other end blocks (acknowledgments, "ACM Reference Format", funding) are only removed themselves
    stop = len(body)
    for k, b in enumerate(body):
        if b["kind"] == "end" and (last is None or k > last) and \
                re.match(r"(references|bibliography|referencias|literature cited)\b", b["title"].lower().strip(" .:*")):
            stop = k
            break
    body = [b for b in body[:stop] if b["kind"] != "end"]
    front = blocks[0]["text"]
    has_intro = any(b["kind"] == "introduction" for b in body)
    if not abstract and has_intro:
        abstract = abstract_from_front(front)
    if abstract:
        parts.append("ABSTRACT:\n" + abstract.strip())
        used.append("abstract")

    if not body:   # no headings at all: send the front text as it is (it is the whole paper), once
        text = re.split(r"(?im)^\W*(references|bibliography)\W*$", front)[0]
        parts = ["FULL TEXT (sections not recognised; references removed):\n" + text.strip()]
        used, status = ["full_text"], "full_text"
    else:
        intro, method, results = [], [], []
        if not has_intro and len(front.strip()) > 1500:
            intro.append({"title": "(text before the first heading)", "text": front})   # intro heading not detected
        seen_intro = False
        for b in body:
            kind = b["kind"]
            if kind == "introduction" and not seen_intro:
                intro.append(b)
                seen_intro = True
            elif kind in ("method", "other", "introduction"):
                method.append(b)
            elif kind == "results":
                results.append(b)
        related = [b for b in body if b["kind"] == "related"]
        kept = sum(len(b["text"]) for b in method + results)
        rel = sum(len(b["text"]) for b in related)
        related_kept = bool(related) and kept < RELATED_DROP_MIN_SHARE * (kept + rel)
        if related_kept:   # keep them in document order with the methodology
            method = [b for b in body if b in method or b in related]
        concl_b = [body[-1]] if body and body[-1]["kind"] == "conclusion" else \
            [b for b in body if b["kind"] == "conclusion"][-1:]
        for label, bs, tag in (("INTRODUCTION", intro, "introduction"), ("METHODOLOGY", method, "method"),
                               ("RESULTS AND DISCUSSION", results, "results"), ("CONCLUSION", concl_b, "conclusion")):
            if bs:
                parts.append(label + ":\n" + "\n\n".join(b["text"].strip() for b in bs))
                used += [f"{tag}: {b['title']}" for b in bs]
        if related_kept:
            used.append("related work kept (methods probably inside it)")
        missing = [n for n, v in (("intro", intro), ("method", method), ("conclusion", concl_b)) if not v]
        status = "sections" if not missing else "partial_no_" + "_".join(missing)
    text = "\n\n".join(parts)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)          # image links
    text = re.sub(r"\n{3,}", "\n\n", text)
    q = text_quality(original, text)
    if q != "ok":
        status = f"{status} | {q.upper()}"
    return text, status, used


def fit(text, limit):
    """Cuts the text to the limit by shortening the METHODOLOGY / RESULTS blocks, so the conclusion is kept."""
    if len(text) <= limit:
        return text, False
    note = "\n[... text cut to fit the size limit ...]\n"
    m = re.search(r"(?s)(METHODOLOGY:\n.*?)(?=\n\n(?:RESULTS AND DISCUSSION|CONCLUSION):\n|\Z)", text)
    if m:
        over = len(text) - limit + len(note)
        seg = m.group(1)
        if over < len(seg) - 2000:
            keep = len(seg) - over
            seg2 = seg[:keep * 2 // 3] + note + seg[len(seg) - keep // 3:]
            text = text[:m.start(1)] + seg2 + text[m.end(1):]
            if len(text) <= limit:
                return text, True
    return text[:limit], True


# ----------------------------------------------------------------------------
# 4) PDF -> TEXT (Markdown cached in EXTRACT_CACHE; text sent saved in <output>/_sent)
# ----------------------------------------------------------------------------
def pdf_to_markdown(pdf, extractor):
    if extractor == "docling":
        from docling.document_converter import DocumentConverter
        global _DOCLING
        if "_DOCLING" not in globals():
            _DOCLING = DocumentConverter()
        return _DOCLING.convert(str(pdf)).document.export_to_markdown()
    import pymupdf4llm
    return pymupdf4llm.to_markdown(str(pdf), show_progress=False)


def article_id(pdf):
    return re.sub(r"[^\w\-]+", "_", pdf.stem)[:120]


def extracted(pdf, extractor, aid=None):
    """Extracts (cached) and splits the PDF. Saves exactly what is sent in <output>/_sent/<id>.txt (+ .meta.json)."""
    cache = EXTRACT_CACHE / (article_id(pdf) + ".md")
    if cache.exists():
        md = cache.read_text(encoding="utf-8")
    else:
        md = pdf_to_markdown(pdf, extractor)
        cache.parent.mkdir(parents=True, exist_ok=True)
        tmp = cache.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(md, encoding="utf-8")
        os.replace(tmp, cache)   # atomic: safe with two windows running at the same time
    text, status, used = build_text(md)
    text, truncated = fit(text, MAX_CHARS)
    d = {"file": pdf.name, "extractor": extractor, "sections_status": status, "sections_used": used,
         "chars_markdown": len(md), "chars_sent": len(text), "truncated": truncated, "text": text}
    name = aid or article_id(pdf)
    sent = OUTPUT_DIR / "_sent" / (name + ".txt")   # exactly what goes to the models
    sent.parent.mkdir(parents=True, exist_ok=True)
    for path, content in ((sent, d["text"]),
                          (sent.with_suffix(".meta.json"),
                           json.dumps({k: v for k, v in d.items() if k != "text"}, ensure_ascii=False, indent=1))):
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(content, encoding="utf-8")
        os.replace(tmp, path)
    return d


def unique_pdfs(folder):
    """PDFs of the folder, skipping identical files saved under two names."""
    seen, out = set(), []
    for p in sorted(Path(folder).glob("*.pdf"), key=lambda x: x.name.lower()):
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        out.append(p)
    return out


# ----------------------------------------------------------------------------
# 5) ARTICLE LIST (sheet Triagem) -> PDF of each article
# ----------------------------------------------------------------------------
def norm(t):
    t = plain(str(t)).lower()
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def first_page_text(pdf):
    try:
        import pymupdf
        with pymupdf.open(str(pdf)) as doc:
            return norm(" ".join(doc[i].get_text() for i in range(min(2, len(doc)))))
    except Exception:
        return ""


def match_pdfs(titles, pdfs):
    """titles: {id: title}. Returns {id: (pdf, method, score)}. 1) file name ~ title; 2) title printed on page 1."""
    from difflib import SequenceMatcher
    names = {p: norm(p.stem.replace("_", " ").replace("-", " ")) for p in pdfs}
    cands, maybe = [], {}
    for aid, title in titles.items():
        t = norm(title)
        if not t:
            continue
        best, score = None, 0.0
        for p, n in names.items():
            if not n:
                continue
            if n == t or (len(n) >= 25 and (t.startswith(n) or n.startswith(t))):
                best, score = p, 1.0
                break
            sm = SequenceMatcher(None, t, n)
            if sm.real_quick_ratio() < 0.8 or sm.quick_ratio() < 0.8:
                continue
            r = sm.ratio()
            if r > score:
                best, score = p, r
        if best is not None and score >= 0.9:
            cands.append((score, aid, best))
        elif best is not None and score >= 0.8:
            maybe[aid] = (best, round(score, 2))
    out, used = {}, set()
    for score, aid, p in sorted(cands, key=lambda x: -x[0]):   # one PDF per article, best score first
        if p not in used:
            out[aid] = (p, "file name", round(score, 2))
            used.add(p)
    # second pass: unmatched titles vs. text of the first pages of the PDFs not used yet
    rest = [p for p in pdfs if p not in used]
    if rest and len(out) < len(titles):
        print(f"Looking for titles inside {len(rest)} PDFs whose file name did not match (first pages)...")
        texts = {p: first_page_text(p) for p in rest}
        for aid, title in titles.items():
            if aid in out:
                continue
            t = norm(title)
            if len(t) < 20:
                continue
            for p, txt in texts.items():
                if p not in used and t in txt:
                    out[aid] = (p, "title on page 1", 1.0)
                    used.add(p)
                    break
    return out, maybe


def read_articles(path, sheet=None, select="filter", min_filter=2):
    """Returns {id: title}. select:
       filter = column "Abstract and Title Filter" >= min_filter (Final Analysis.xlsx; default)
       api    = "Artigo Aprovado para Entrar via API?" >= 1 (Triagem_Teste.xlsx)
       human  = "Artigo Aprovado para Entrar?" >= 1 (Triagem_Teste.xlsx)
       all    = every row"""
    df = pd.read_excel(path, sheet_name=sheet or 0)
    idc = next(c for c in df.columns if str(c).strip().lower() in ("nº", "no", "n", "id", "nº "))
    tc = next(c for c in df.columns if norm(c) in ("titulo", "title"))
    if select == "filter":
        col = next((c for c in df.columns if norm(c) == "abstract and title filter"), None)
        n = pd.to_numeric(df[col], errors="coerce") if col is not None else None
        if n is None or n.isna().all():   # formula saved without value: count the Y of the 3 API (abstract) columns
            cols = [c for c in df.columns if str(c).lower().startswith("api ") and "abstract" in str(c).lower()]
            print(f"'Abstract and Title Filter' has no saved values; counting Y in {cols}")
            n = df[cols].astype(str).apply(lambda c: c.str.strip().str.upper() == "Y").sum(axis=1)
        df = df[n.fillna(0) >= min_filter]
    elif select == "api":
        col = next((c for c in df.columns if norm(c) == "artigo aprovado para entrar via api"), None)
        n = pd.to_numeric(df[col], errors="coerce") if col is not None else None
        if n is None or n.isna().all():
            cols = [c for c in df.columns if str(c).strip().lower().startswith("api ")]
            n = df[cols].astype(str).apply(lambda c: c.str.strip().str.upper() == "Y").sum(axis=1)
        df = df[n.fillna(0) >= 1]
    elif select == "human":
        col = next(c for c in df.columns if norm(c) == "artigo aprovado para entrar")
        df = df[pd.to_numeric(df[col], errors="coerce").fillna(0) >= 1]
    return {str(int(r[idc])) if str(r[idc]).replace(".0", "").isdigit() else str(r[idc]): r[tc]
            for _, r in df.iterrows() if pd.notna(r[idc]) and pd.notna(r[tc])}


# ----------------------------------------------------------------------------
# 6) COST: prices, estimate before running, MLflow
# ----------------------------------------------------------------------------
# US$ per 1 million tokens (input, output), used only to ESTIMATE the cost (MLflow, JSON, --estimate).
# Check the Amazon Bedrock / xAI pricing pages for your region and edit here. None = unknown.
PRICES = {
    "us.anthropic.claude-sonnet-5-5": (2.0, 10.0),   # Anthropic list price; Bedrock may differ
    "us.openai.gpt-6-luna": (0.10, 0.50),            # OpenAI list price (Nov 2026); Bedrock may differ
    "grok-4.20-0309-reasoning": (1.25, 2.50),        # direct xAI API
    "us.xai.grok-4.6": (2.20, 6.60),                 # Bedrock, US Geo cross-region (AWS model card)
    "us.xai.grok-4.7": (2.20, 6.60),                 # Bedrock, US Geo cross-region
}
DEFAULT_OUTPUT_TOKENS = 1500   # used by --estimate when there are no phase-1 answers to learn from
CHARS_PER_TOKEN = 4            # rough conversion used by --estimate (real runs use the tokens reported by the API)


def cost(model, usage):
    p = PRICES.get(model)
    if not p or usage.get("input_tokens") is None or usage.get("output_tokens") is None:
        return None
    return round(usage["input_tokens"] / 1e6 * p[0] + usage["output_tokens"] / 1e6 * p[1], 6)


def model_dir(model):
    return OUTPUT_DIR / model.replace("/", "_")


def phase1_output_tokens(model, phase1_model=None):
    """Average output tokens (incl. reasoning) of this model in the title + abstract screening."""
    vals = []
    for d in (PHASE1_DIR / model.replace("/", "_"), PHASE1_DIR / re.sub(r"^([a-z]+\.)?(anthropic|openai)\.", "", model),
              PHASE1_DIR / str(phase1_model or "").replace("/", "_")):
        for f in d.glob("*.json") if d.is_dir() else []:
            try:
                v = json.loads(f.read_text(encoding="utf-8")).get("output_tokens")
            except ValueError:
                continue
            if v:
                vals.append(v)
        if vals:
            break
    return (sum(vals) / len(vals), len(vals)) if vals else (None, 0)


class Monitor:
    """Optional MLflow logging (--mlflow). One MLflow run per execution (= per model)."""
    def __init__(self, enabled, run_name, params, prompt_text=None):
        self.on = enabled
        self.rows, self.step = [], 0
        self.total = {"cost": 0.0, "input_tokens": 0, "output_tokens": 0, "calls": 0}
        if not enabled:
            return
        import mlflow
        self.mlflow = mlflow
        mlflow.set_tracking_uri(os.environ.get("MLFLOW_TRACKING_URI", "sqlite:///mlflow.db"))
        for i in range(6):  # two windows starting together may collide while the database is being created
            try:
                mlflow.set_experiment("triagem_texto_completo")
                mlflow.start_run(run_name=datetime.datetime.now().strftime("%Y-%m-%d %H:%M ") + run_name)
                mlflow.log_params(params)
                if prompt_text:
                    mlflow.log_text(prompt_text, "prompt_fulltext.txt")
                break
            except Exception as e:
                if i == 5:
                    print(f"MLflow disabled for this run (could not open mlflow.db: {e})")
                    self.on = False
                    return
                time.sleep(2 + 2 * i)

    def safe(self, fn, *a, **kw):
        """Retries a few times (the sqlite file may be busy with another window); never stops the screening."""
        if not self.on:
            return
        for i in range(5):
            try:
                return fn(*a, **kw)
            except Exception as e:
                if i == 4:
                    print(f"      (MLflow: could not log: {e})")
                time.sleep(1 + i)

    def log(self, row, remaining):
        """row: one API call. remaining: calls still to do after this one (for the projected total cost)."""
        self.rows.append(row)
        t = self.total
        t["calls"] += 1
        t["input_tokens"] += row["input_tokens"] or 0
        t["output_tokens"] += row["output_tokens"] or 0
        t["cost"] += row["cost_usd"] or 0
        self.step += 1
        m = {"input_tokens": row["input_tokens"] or 0, "output_tokens": row["output_tokens"] or 0,
             "latency_s": row["latency_s"], "calls_done": t["calls"],
             "cumulative_input_tokens": t["input_tokens"], "cumulative_output_tokens": t["output_tokens"]}
        if row["cost_usd"] is not None:
            avg = t["cost"] / t["calls"]
            m.update(cost_usd=row["cost_usd"], cumulative_cost_usd=t["cost"], avg_cost_per_article_usd=avg,
                     projected_total_cost_usd=t["cost"] + avg * remaining)
        self.safe(self.mlflow.log_metrics, m, step=self.step)

    def close(self, artifacts=()):
        if not self.on:
            return
        if self.rows:
            self.safe(self.mlflow.log_table, pd.DataFrame(self.rows), "calls.json")
        t = self.total
        self.safe(self.mlflow.log_metrics, {"total_calls": t["calls"], "total_input_tokens": t["input_tokens"],
                                            "total_output_tokens": t["output_tokens"], "total_cost_usd": t["cost"]})
        for f in artifacts:
            if Path(f).exists():
                self.safe(self.mlflow.log_artifact, str(f))
        self.safe(self.mlflow.end_run)


def estimate(items, models, use_mlflow, extractor):
    """No API call: extracts every PDF, counts the characters that would be sent and estimates the cost per model."""
    texts = {}
    for k, (aid, pdf, title) in enumerate(items, 1):
        try:
            texts[aid] = len(SYSTEM_PROMPT) + len(USER_TEMPLATE.format(title=title, body=extracted(pdf, extractor, aid)["text"]))
        except Exception as e:
            print(f"  [{k}/{len(items)}] {aid}: EXTRACTION ERROR {e}")
        if k % 25 == 0:
            print(f"  extracted {k}/{len(items)}")
    rows = []
    for cfg in models:
        model = cfg["model"]
        out_avg, n1 = phase1_output_tokens(model, cfg.get("phase1_model"))
        out_tok = out_avg or DEFAULT_OUTPUT_TOKENS
        todo = [a for a in texts if not answered(model_dir(model) / f"{a}.json")]
        tin = sum(texts[a] for a in todo) / CHARS_PER_TOKEN
        tout = out_tok * len(todo)
        p = PRICES.get(model)
        c = (tin / 1e6 * p[0] + tout / 1e6 * p[1]) if p else None
        rows.append({"model": model, "articles_with_text": len(texts), "still_to_answer": len(todo),
                     "est_input_tokens": int(tin), "est_output_tokens": int(tout),
                     "avg_output_tokens_used": round(out_tok), "output_tokens_source":
                     f"phase 1 average ({n1} answers)" if out_avg else "default (no phase-1 answers found)",
                     "price_in_per_1M": p[0] if p else None, "price_out_per_1M": p[1] if p else None,
                     "est_cost_usd": round(c, 2) if c is not None else None})
        if use_mlflow:
            mon = Monitor(True, f"ESTIMATE {model}", {"mode": "estimate", "model": model, "articles": len(todo),
                                                      "chars_per_token": CHARS_PER_TOKEN, "prompt_tag": PROMPT_TAG})
            mon.safe(mon.mlflow.log_metrics, {k: v for k, v in rows[-1].items()
                                              if k.startswith("est_") and v is not None})
            mon.safe(mon.mlflow.end_run)
    df = pd.DataFrame(rows)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_DIR / "cost_estimate.csv", index=False, encoding="utf-8-sig")
    print("\nCOST ESTIMATE (no API called):")
    print(df[["model", "still_to_answer", "est_input_tokens", "est_output_tokens", "est_cost_usd"]].to_string(index=False))
    print(f"\nSaved: {OUTPUT_DIR / 'cost_estimate.csv'}  (input = characters / {CHARS_PER_TOKEN}; "
          f"output = phase-1 average; real tokens appear in MLflow during the run)")


# ----------------------------------------------------------------------------
# 6b) GROK VIA AMAZON BEDROCK ("bedrock-xai"): OpenAI-compatible Chat Completions on bedrock-runtime,
#     same AWS keys as Claude/GPT. Bedrock-runtime does not accept response_format (structured outputs),
#     so it is not sent; the prompt already asks for JSON and extract_json() reads it. triagem_llm.py is
#     not changed: this only adds the provider for this script.
# ----------------------------------------------------------------------------
_TL_CALL = tl.call


def client(provider, model):
    return tl.client("bedrock-openai" if provider == "bedrock-xai" else provider, model)


def call(cli, provider, model, user_text, effort=None):
    if provider != "bedrock-xai":
        return _TL_CALL(cli, provider, model, user_text, effort)
    import openai
    args = dict(model=model, messages=[{"role": "system", "content": tl.SYSTEM_PROMPT},
                                       {"role": "user", "content": user_text}])
    if effort:  # low | medium | high | xhigh (Bedrock default for Grok 4.6: low)
        args["extra_body"] = {"reasoning_effort": effort}
    try:
        r, temp = cli.chat.completions.create(**args, temperature=0), 0
    except openai.BadRequestError as e:
        if not tl.refused_temperature(e):
            raise
        r, temp = cli.chat.completions.create(**args), tl.NO_TEMPERATURE
    u = getattr(r, "usage", None)
    tl.LAST_USAGE.clear()
    tl.LAST_USAGE.update(input_tokens=getattr(u, "prompt_tokens", None), output_tokens=getattr(u, "completion_tokens", None))
    return r.choices[0].message.content, temp


tl.call = call   # tl.call_with_retry() (retries on rate limit / timeout) now also handles "bedrock-xai"


# ----------------------------------------------------------------------------
# 7) SAVING: JSON per answer, summaries, excluded with justification
# ----------------------------------------------------------------------------
def answered(path):
    """True when a valid answer with the current prompt is already saved (so it is not paid again)."""
    if not path.exists():
        return False
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("prompt") == PROMPT_TAG
    except ValueError:
        return False


def log_error(model, aid, title, error, raw=""):
    f = OUTPUT_DIR / f"errors_{model.replace('/', '_')}.csv"
    row = pd.DataFrame([{"date": datetime.datetime.now().isoformat(timespec="seconds"), "id": aid, "title": title,
                         "error": str(error)[:500], "raw_response": (raw or "")[:2000]}])
    try:
        row.to_csv(f, mode="a", header=not f.exists(), index=False, encoding="utf-8-sig")
    except PermissionError:
        pass


def write_summary(titles, found):
    try:
        _write_summary(titles, found)
    except PermissionError as e:   # e.g. the xlsx is open in Excel; every JSON is already saved
        print(f"\nCould not write the summary ({e}). Close the file and run the command again "
              f"(add --summary-only to only rebuild the summaries).")


def _write_summary(titles, found):
    rows, details = [], {c["model"]: [] for c in MODELS}
    for aid, title in titles.items():
        row = {"id": aid, "title": title, "pdf": found[aid][0].name if aid in found else "NO PDF"}
        meta = OUTPUT_DIR / "_sent" / f"{aid}.meta.json"
        if meta.exists():
            m = json.loads(meta.read_text(encoding="utf-8"))
            row.update(sections_status=m.get("sections_status"), sections_used=" | ".join(m.get("sections_used", [])),
                       tokens_sent_est=m.get("chars_sent", 0) // CHARS_PER_TOKEN, truncated=m.get("truncated"))
        for cfg in MODELS:
            model = cfg["model"]
            f = model_dir(model) / f"{aid}.json"
            if not answered(f):
                continue
            d = json.loads(f.read_text(encoding="utf-8"))
            short = cfg["label"]
            row[f"{short} decision"] = d.get("decision")
            row[f"{short} criterion"] = d.get("criterion")
            row[f"{short} justification"] = d.get("justification")
            det = {k: v for k, v in d.items() if k != "raw_response"}
            st = det.pop("criteria_status", None) or {}
            if isinstance(st, dict):
                det.update(st)
            u = det.pop("usage", None) or {}
            det.update({f"usage_{k}": v for k, v in u.items()})
            details[model].append(det)
        rows.append(row)
    df = pd.DataFrame(rows)
    dec = [c for c in df.columns if c.endswith(" decision")]
    if dec:
        df["Full Text Filter (INCLUDE count)"] = df[dec].eq("INCLUDE").sum(axis=1)
        df["answered_by"] = df[dec].notna().sum(axis=1)
        df["agreement"] = df[dec].notna().all(axis=1) & df[dec].nunique(axis=1).eq(1)
    df.to_csv(OUTPUT_DIR / "summary_fulltext.csv", index=False, encoding="utf-8-sig")
    df.to_excel(OUTPUT_DIR / "summary_fulltext.xlsx", index=False)
    with pd.ExcelWriter(OUTPUT_DIR / "excluded_justifications.xlsx") as xw:
        any_sheet = False
        for model, det in details.items():
            if not det:
                continue
            label = next(c["label"] for c in MODELS if c["model"] == model)
            name = model.replace("/", "_")
            dd = pd.DataFrame(det)
            dd.to_csv(OUTPUT_DIR / f"details_{name}.csv", index=False, encoding="utf-8-sig")
            ex = dd[dd["decision"] == "EXCLUDE"]
            keep = [c for c in ["article_id", "title", "decision", "criterion", "justification",
                                "C1", "C2", "C3", "C4", "C5", "C6", "inference_location", "embedded_hardware",
                                "sections_status", "file"] if c in ex.columns]
            ex[keep].to_excel(xw, sheet_name=label, index=False)
            any_sheet = True
        if not any_sheet:
            pd.DataFrame({"info": ["no answers yet"]}).to_excel(xw, sheet_name="empty", index=False)
    print(f"\nSaved: {OUTPUT_DIR / 'summary_fulltext.xlsx'}, excluded_justifications.xlsx, details_<model>.csv")
    if dec:
        print(df[dec].apply(lambda c: c.value_counts()).fillna(0).astype(int).to_string())


# ----------------------------------------------------------------------------
# 8) MAIN PROGRAM
# ----------------------------------------------------------------------------
def main():
    global OUTPUT_DIR, SYSTEM_PROMPT, PROMPT_TAG
    ap = argparse.ArgumentParser(description="Full-text screening with LLMs (one model per run)")
    ap.add_argument("folder", help="folder with the PDFs")
    ap.add_argument("--articles", help='spreadsheet with the article list, e.g. "Final Analysis.xlsx"; id = column Nº')
    ap.add_argument("--sheet", help="sheet of --articles (default: the first one)")
    ap.add_argument("--select", choices=["filter", "api", "human", "all"], default="filter",
                    help="filter (default): 'Abstract and Title Filter' >= --min-filter; "
                         "api / human: old Triagem_Teste.xlsx columns; all: every row")
    ap.add_argument("--min-filter", type=int, default=2, help="minimum 'Abstract and Title Filter' (default 2)")
    ap.add_argument("--model", help="the ONE model of this run: claude, gpt or grok (text contained in the name)")
    ap.add_argument("--limit", type=int, help="process only the first N articles (test)")
    ap.add_argument("--extract-only", action="store_true", help="only extract and split the sections (no API, no cost)")
    ap.add_argument("--estimate", action="store_true", help="estimate tokens and cost of every model (no API, no cost)")
    ap.add_argument("--summary-only", action="store_true", help="only rebuild the summary files from the saved JSONs")
    ap.add_argument("--prompt-verbatim", action="store_true",
                    help="send the phase-1 prompt exactly as it is (still says 'title/abstract')")
    ap.add_argument("--extractor", choices=["pymupdf4llm", "docling"], default="pymupdf4llm")
    ap.add_argument("--output", help=f"output folder (default: {OUTPUT_DIR})")
    ap.add_argument("--mlflow", action="store_true", help="log tokens, cost, projected cost and latency to MLflow")
    args = ap.parse_args()

    if args.output:
        OUTPUT_DIR = Path(args.output)
    if args.prompt_verbatim:
        SYSTEM_PROMPT, PROMPT_TAG = fulltext_prompt(verbatim=True), "strict_verbatim"
    tl.SYSTEM_PROMPT = SYSTEM_PROMPT  # tl.call() uses this prompt
    prompt_sha = hashlib.sha256(SYSTEM_PROMPT.encode()).hexdigest()[:12]

    active = [c for c in MODELS if args.model and args.model.lower() in c["model"].lower()]
    api_run = not (args.extract_only or args.estimate or args.summary_only)
    if api_run and len(active) != 1:
        sys.exit("Choose ONE model per run with --model claude, --model gpt or --model grok "
                 "(one window per model). Use --estimate to see the cost first.")
    try:  # stop right away if a package is missing
        __import__("docling" if args.extractor == "docling" else "pymupdf4llm")
        if args.mlflow:
            __import__("mlflow")
    except ImportError as e:
        sys.exit(f"Missing package: {e.name}. Run:  pip install -r requirements.txt  (and pip install mlflow)")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "prompt_fulltext.txt").write_text(SYSTEM_PROMPT, encoding="utf-8")

    pdfs = unique_pdfs(args.folder)
    print(f"{len(pdfs)} distinct PDFs in the folder")
    if args.articles:
        titles = read_articles(args.articles, args.sheet, args.select, args.min_filter)
        print(f"{len(titles)} articles selected in {Path(args.articles).name} (--select {args.select}"
              + (f", filter >= {args.min_filter})" if args.select == "filter" else ")"))
        found, maybe = match_pdfs(titles, pdfs)
        pd.DataFrame([{"id": a, "title": t, "pdf": found[a][0].name if a in found else "",
                       "match": found[a][1] if a in found else "NO PDF", "score": found[a][2] if a in found else "",
                       "possible_pdf_check_manually": maybe[a][0].name if a not in found and a in maybe else "",
                       "possible_score": maybe[a][1] if a not in found and a in maybe else ""}
                      for a, t in titles.items()]).to_csv(OUTPUT_DIR / "pdf_matching.csv", index=False,
                                                          encoding="utf-8-sig")
        print(f"PDF found for {len(found)} of {len(titles)} articles; {len(titles) - len(found)} without PDF "
              f"(see {OUTPUT_DIR / 'pdf_matching.csv'})")
        items = [(a, found[a][0], titles[a]) for a in titles if a in found]
    else:
        items = [(article_id(p), p, "") for p in pdfs]
        titles, found = {a: "" for a, _, _ in items}, {a: (p, "folder", 1.0) for a, p, _ in items}
    if args.limit:
        items = items[:args.limit]

    if args.summary_only:
        return write_summary(titles, found)
    if args.estimate:
        return estimate(items, active or MODELS, args.mlflow, args.extractor)

    rows = []
    if args.extract_only:
        for k, (aid, pdf, title) in enumerate(items, 1):
            try:
                d = extracted(pdf, args.extractor, aid)
            except Exception as e:
                print(f"[{k}/{len(items)}] {aid} -> EXTRACTION ERROR: {e}")
                rows.append({"id": aid, "title": title, "file": pdf.name, "sections_status": f"error: {e}"})
                continue
            print(f"[{k}/{len(items)}] {aid} {pdf.name[:55]} -> {d['sections_status']} ({d['chars_sent']:,} chars)")
            rows.append({"id": aid, "title": title, "file": pdf.name, "sections_status": d["sections_status"],
                         "sections_used": " | ".join(d["sections_used"]), "tokens_sent_est": d["chars_sent"] // 4,
                         "truncated": d["truncated"]})
        df = pd.DataFrame(rows)
        df.to_csv(OUTPUT_DIR / "sections_report.csv", index=False, encoding="utf-8-sig")
        print("\nSections recognised:", df["sections_status"].value_counts().to_dict())
        print(f"Saved: {OUTPUT_DIR / 'sections_report.csv'}")
        return

    cfg = active[0]
    prov, model = cfg["provider"], cfg["model"]
    folder = model_dir(model)
    folder.mkdir(parents=True, exist_ok=True)
    todo = [x for x in items if not answered(folder / f"{x[0]}.json")]
    print(f"\n{model}: {len(items) - len(todo)} already answered, {len(todo)} to go (prompt {PROMPT_TAG}, {prompt_sha})")
    p = PRICES.get(model)
    if not todo:
        return write_summary(titles, found)
    mon = Monitor(args.mlflow, f"{model} full text",
                  {"model": model, "provider": prov, "effort": cfg.get("effort"), "articles_selected": len(titles),
                   "articles_with_pdf": len(items), "to_answer": len(todo), "prompt_tag": PROMPT_TAG,
                   "prompt_sha": prompt_sha, "extractor": args.extractor, "max_chars": MAX_CHARS,
                   "price_in_per_1M": p[0] if p else None, "price_out_per_1M": p[1] if p else None,
                   "folder": str(args.folder)}, SYSTEM_PROMPT)
    cli = client(prov, model)
    errors = 0
    try:
        for k, (aid, pdf, title) in enumerate(todo, 1):
            try:
                d = extracted(pdf, args.extractor, aid)
            except Exception as e:
                print(f"[{k}/{len(todo)}] {aid} -> EXTRACTION ERROR: {e}")
                log_error(model, aid, title, f"extraction: {e}")
                errors += 1
                continue
            t0, text = time.time(), ""
            try:
                text, temp = tl.call_with_retry(cli, prov, model,
                                                USER_TEMPLATE.format(title=title or pdf.stem, body=d["text"]),
                                                cfg.get("effort"))
                res = tl.extract_json(text)
            except Exception as e:
                print(f"[{k}/{len(todo)}] {aid}: ERROR {e}")
                log_error(model, aid, title, e, text)
                errors += 1
                continue
            usage = dict(tl.LAST_USAGE)
            c = cost(model, usage)
            out = {"decision": res["decision"], "criterion": res.get("criterion"),
                   "justification": res.get("justification"),
                   **{k2: v for k2, v in res.items() if k2 not in ("decision", "criterion", "justification")},
                   "prompt": PROMPT_TAG, "prompt_sha": prompt_sha, "phase": "full text",
                   "date": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                   "model": model, "provider": prov, "temperature": temp, "effort": cfg.get("effort"),
                   "article_id": aid, "title": title, "file": pdf.name,
                   "sections_status": d["sections_status"], "sections_used": d["sections_used"],
                   "chars_sent": d["chars_sent"], "truncated": d["truncated"],
                   "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                   "usage": {**usage, "estimated_cost_usd": c, "latency_s": round(time.time() - t0, 1)},
                   "raw_response": text}
            tl.write_json_atomic(folder / f"{aid}.json", out)
            mon.log({"article_id": aid, "model": model, "decision": out["decision"], "criterion": out["criterion"],
                     "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                     "cost_usd": c, "latency_s": out["usage"]["latency_s"], "sections_status": d["sections_status"]},
                    remaining=len(todo) - k)
            print(f"[{k}/{len(todo)}] {aid} | {out['decision']} | {out['criterion']} | "
                  f"{usage.get('input_tokens')}+{usage.get('output_tokens')} tokens"
                  + (f", ~US$ {c:.4f} (total ~US$ {mon.total['cost']:.2f})" if c is not None else ""))
    except KeyboardInterrupt:
        print("\nStopped by the user; answers already saved are kept. Run the same command to continue.")
    finally:
        write_summary(titles, found)
        mon.close([OUTPUT_DIR / "summary_fulltext.xlsx", OUTPUT_DIR / "excluded_justifications.xlsx",
                   OUTPUT_DIR / f"errors_{model.replace('/', '_')}.csv"])
        if mon.total["calls"]:
            print(f"\nThis run: {mon.total['calls']} calls, estimated cost ~US$ {mon.total['cost']:.2f}")
        if errors:
            print(f"{errors} articles failed (see errors_{model.replace('/', '_')}.csv); "
                  f"run the same command again to retry them")


if __name__ == "__main__":
    main()
