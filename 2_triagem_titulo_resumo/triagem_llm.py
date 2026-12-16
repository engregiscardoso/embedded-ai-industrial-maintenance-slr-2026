"""
First LLM filter of the systematic review: article screening (title + abstract) with several LLMs via API.

- Same prompt for every model and every article. The default prompt is "strict" (criteria C1-C6);
  the older, more permissive prompt is still available as --prompt lenient.
- Exact model identifier pinned in MODELS.
- Temperature 0 (when the model accepts it; see note below).
- Each model can be run on its own (--model claude / gpt / grok), e.g. one per terminal window.
- Each answer is saved as a JSON file (resumable: articles already answered are skipped, nothing is paid twice):
  <output>_strict/<model>/<article_id>.json  with  decision, criterion, justification, criteria_status,
  extracted fields, raw model response, token usage and date.
- At the end, <output>_strict/summary.csv shows each model's decision side by side (plus majority vote),
  and <output>_strict/details_<model>.csv has every field of every answer of that model.

Install:
    pip install -r requirements.txt

API keys (NEVER in the code; set them as environment variables):
    AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY (Claude and GPT via Amazon Bedrock; optional AWS_REGION)
    XAI_API_KEY; ANTHROPIC_API_KEY / OPENAI_API_KEY only if you go back to the direct APIs
    GEMINI_API_KEY   (Gemini is disabled for now)
  Local model (LM Studio): the server only needs to be running. Default address
  http://localhost:1234/v1 (to change it, set LOCAL_LLM_URL).

First LLM filter (strict prompt, all articles of the Triagem sheet), one model per window:
    python triagem_llm.py Triagem_Teste.xlsx --sheet Triagem --abstract-sheet "claude abstract" --output results_triagem_teste --model claude
    python triagem_llm.py Triagem_Teste.xlsx --sheet Triagem --abstract-sheet "claude abstract" --output results_triagem_teste --model gpt
    python triagem_llm.py Triagem_Teste.xlsx --sheet Triagem --abstract-sheet "claude abstract" --output results_triagem_teste --model grok
  (results go to results_triagem_teste_strict/<model>/)

Other usage:
    python triagem_llm.py refs_ago_2026_v3.csv                     # run everything
    python triagem_llm.py refs_ago_2026_v3.csv --limit 3           # test with 3 articles
    python triagem_llm.py refs_ago_2026_v3.csv --model grok        # run only one model
    python triagem_llm.py refs_ago_2026_v3.csv --remove-duplicates # 1 evaluation per title
    python triagem_llm.py Triagem_Teste.xlsx --sheet Triagem --abstract-sheet "claude abstract" --output results_triagem_teste
    python triagem_llm.py --list-models                            # show the model IDs on your accounts

Note on temperature: the newest reasoning models (e.g. Claude Opus 5.5) no longer accept
the temperature parameter. The script tries temperature=0 and, if the API refuses it,
retries without it and records this in the "temperature" field of the JSON, for the methods section.
"""

import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

import pandas as pd

# ----------------------------------------------------------------------------
# 1) MODELS (exact version identifier). Run --list-models to check whether your
#    account has a dated version and pin it here.
# ----------------------------------------------------------------------------
MODELS = [
    # Via Amazon Bedrock (AWS credentials). Same models as the direct APIs below.
    # "us." = US cross-region inference profile (works from us-east-2)
    {"provider": "bedrock-anthropic", "model": "us.anthropic.claude-sonnet-5-5", "effort": "low"},
    {"provider": "bedrock-openai",    "model": "us.openai.gpt-6-luna"},
    # Direct APIs (used in the first run; results kept as extra columns):
    # {"provider": "anthropic", "model": "claude-sonnet-5-5", "effort": "low"},
    # {"provider": "openai",    "model": "gpt-6-luna"},
    {"provider": "xai",       "model": "grok-4.20-0309-reasoning"},  # direct xAI API (XAI_API_KEY); cheaper than grok-4.7
    # {"provider": "gemini",    "model": "gemini-4-argon"},  # disabled for now: remove the "#" to enable
    # {"provider": "local",     "model": "google/gemma-4-e4b"},  # LM Studio on your PC (stopped; kept as extra column)
]

OUTPUT_DIR = Path("results")

# Models that are no longer run but whose saved results appear in summary.csv as extra
# columns (for comparison only; they do not count toward "majority").
EXTRA_SUMMARY_MODELS = ["claude-sonnet-5-5", "gpt-6-luna", "grok-4.20-0309-reasoning", "claude-opus-5-5", "google/gemma-4-e4b"]

# AWS region for Bedrock. Model IDs starting with "us." / "global." are inference profiles;
# for OpenAI models they go through the "bedrock-runtime" endpoint.
AWS_REGION = os.environ.get("AWS_REGION", "us-east-2")

# ----------------------------------------------------------------------------
# 2) PROMPTS (identical for every model and article)
# ----------------------------------------------------------------------------
# Lenient prompt (--prompt lenient): used in the first test run; it included about 75% of the articles.
SYSTEM_PROMPT_LENIENT = """You are a reviewer for a systematic literature review. Assess the article using ONLY its TITLE and ABSTRACT, according to the criteria below.

INCLUSION CRITERIA:
I1. AI inference and models running explicitly on the edge or on an embedded device.
I2. Studies in the context of industry, smart factories, manufacturing or IIoT.
I3. Predictive or prescriptive maintenance, or machine/equipment health monitoring, as a central part of the study.
I4. Use or discussion of embedded systems, microcontrollers, IoT devices, resource-constrained environments, or optimized models (compression, quantization, etc.).
I5. Use of machine learning, artificial intelligence, data-driven modeling or similar approaches.
I6. Full peer-reviewed papers (journals or conferences), available in full text.

EXCLUSION CRITERIA:
E1. Outside the industrial scope: studies applied exclusively to non-industrial settings (e.g. medicine, agriculture, autonomous vehicles), unless there is a direct application to predictive maintenance focused on embedded systems.
E2. Cloud-only AI: papers dealing exclusively with cloud computing solutions, without any mention of or comparison with embedded or edge approaches.
E3. No AI or ML: papers that do not use any form of machine learning, data-driven modeling or artificial intelligence.

DECISION RULE:
Only exclude when there is clear evidence that the criteria are violated. Exclude only when it is clear that the study:
- is not in an industrial/manufacturing/IIoT context; or
- does not address predictive maintenance, prognostics, fault detection or equipment health monitoring; or
- does not use AI/ML; or
- is cloud-only and explicitly has no edge/embedded component.
If the title/abstract does not provide enough information to exclude clearly, INCLUDE.

Reply ONLY with a valid JSON object, with no text before or after it, in this format:
{"decision": "INCLUDE" or "EXCLUDE", "criterion": "code(s) of the decisive criterion/criteria, e.g. I1,I2,I3 or E3", "justification": "short explanation (1 to 3 sentences) based on the title/abstract"}"""

USER_TEMPLATE = "TITLE: {title}\n\nABSTRACT: {abstract}"

# Strict prompt (default; the official first LLM filter), adapted from the full-text protocol to TITLE + ABSTRACT.
# Results go to a separate folder (<output>_strict) so they never mix with the lenient results.
SYSTEM_PROMPT_STRICT = """You are a reviewer for a systematic literature review on Embedded/Edge AI applied to industrial maintenance. Assess the article using ONLY its TITLE and ABSTRACT. Be strict.

MANDATORY INCLUSION CRITERIA:
C1. Industrial context: applications in industry, manufacturing, IIoT, or maintenance of industrial machines and equipment, including physical experimental test benches.
C2. Maintenance as the central focus: predictive/prescriptive maintenance, diagnosis, prognosis, fault detection or equipment health monitoring. Maintenance mentioned only as a future or secondary application, without evaluation, does NOT count.
C3. AI/ML actually implemented: the study effectively uses artificial intelligence or machine learning models (not only proposes or discusses them).
C4. Embedded/edge inference: the AI model runs on an embedded device, microcontroller, edge computer or other resource-constrained hardware. Mark MET when the title/abstract indicates edge, embedded, on-device, TinyML, microcontroller, edge gateway/computer or deployment on constrained hardware, even without details. Mark NOT_MET only when it is clear that inference runs only in the cloud/server, or that the "edge" part is only data acquisition while the AI runs elsewhere. Hybrid architectures are MET when inference happens locally.
C5. Validation with real data: data from physical equipment, industrial environments or experimental benches; public datasets with real data are accepted. Mark NOT_MET only when the abstract makes clear that validation used exclusively simulated or synthetic data.
C6. Scientific publication: full peer-reviewed paper (journal or conference), in English, 2010 to August 2026.

HOW TO JUDGE EACH CRITERION FROM THE ABSTRACT:
- For each criterion, use MET (the abstract shows it), NOT_MET (the abstract shows it is violated) or NR (not reported in the title/abstract).
- Distinguish absence of evidence (NR) from proven non-compliance (NOT_MET).
- C4, C5 and C6 are often not detailed in abstracts: mark NR when not stated; NR in C4, C5 or C6 is NOT a reason to exclude.

DECISION RULE (use only INCLUDE or EXCLUDE):
- EXCLUDE if any criterion is NOT_MET.
- EXCLUDE if C1, C2 or C3 is NR (the core of the review must be visible in the title/abstract).
- INCLUDE when C1, C2 and C3 are MET and none of C4, C5, C6 is NOT_MET.

Use "NR" for any information that is not explicitly given. Do not invent information or infer technical details without evidence.

Reply ONLY with a valid JSON object, with no text before or after it, in this format:
{"decision": "INCLUDE" or "EXCLUDE",
 "criterion": "decisive criterion/criteria, e.g. C4 (NR) or C1,C2,C3,C4",
 "justification": "objective technical explanation, 1 to 3 sentences, based on the title/abstract",
 "criteria_status": {"C1": "MET|NOT_MET|NR", "C2": "...", "C3": "...", "C4": "...", "C5": "...", "C6": "..."},
 "embedded_hardware": "device actually used, or NR",
 "inference_location": "device | edge | cloud | NR",
 "training_location": "device | edge | workstation | cloud | NR",
 "data_origin": "real industrial | real bench | real public | simulated | NR",
 "monitored_equipment": "motor, pump, bearing, turbine, CNC machine, etc., or NR",
 "sensors": "accelerometer, current sensor, temperature, etc. (models when given), or NR",
 "signals": "vibration, current, voltage, temperature, acoustic, images, etc., or NR",
 "maintenance_type": "PREDICTIVE | PRESCRIPTIVE | BOTH | NOT IDENTIFIED (prescriptive only if the system actually recommends or optimizes maintenance actions)"}"""

PROMPTS = {"strict": SYSTEM_PROMPT_STRICT, "lenient": SYSTEM_PROMPT_LENIENT}
SYSTEM_PROMPT = SYSTEM_PROMPT_STRICT  # active prompt (set in main() from --prompt)



# ----------------------------------------------------------------------------
# 3) READING THE INPUT FILE (CSV, XLSX or RIS)
# ----------------------------------------------------------------------------
TITLE_NAMES = ["title", "titulo", "título", "article title", "document title", "ti"]
ABSTRACT_NAMES = ["abstract", "resumo", "ab"]


def read_ris(path):
    records, current = [], {}
    for line in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  -\s?(.*)$", line)
        if not m:
            continue
        tag, value = m.groups()
        if tag == "ER":
            records.append(current)
            current = {}
        elif tag in ("TI", "T1") and "title" not in current:
            current["title"] = value
        elif tag in ("AB", "N2"):
            current["abstract"] = (current.get("abstract", "") + " " + value).strip()
        elif tag == "DO":
            current["doi"] = value
    return pd.DataFrame(records)


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", str(t).lower())


def add_abstracts(df, df_abs):
    """Brings title/abstract/doi from another sheet into df, matching by title
    (k-th repeat matches k-th repeat); if a title is not found, uses the same row position."""
    cols_main = {str(c).strip().lower(): c for c in df.columns}
    cols_abs = {str(c).strip().lower(): c for c in df_abs.columns}
    t_main = next(cols_main[n] for n in TITLE_NAMES if n in cols_main)
    t_abs = next(cols_abs[n] for n in TITLE_NAMES if n in cols_abs)
    a_abs = next(cols_abs[n] for n in ABSTRACT_NAMES if n in cols_abs)
    d_abs = cols_abs.get("doi")
    rows_by_title = {}
    for i, t in enumerate(df_abs[t_abs]):
        rows_by_title.setdefault(norm_title(t), []).append(i)
    used = {}
    abstracts, dois, by_position = [], [], 0
    for pos, t in enumerate(df[t_main]):
        k = norm_title(t)
        cand = rows_by_title.get(k, [])
        n = used.get(k, 0)
        if n < len(cand):
            j = cand[n]
            used[k] = n + 1
        else:
            j = pos if pos < len(df_abs) else None
            by_position += 1
        abstracts.append(df_abs.iloc[j][a_abs] if j is not None else "")
        dois.append(df_abs.iloc[j][d_abs] if (j is not None and d_abs) else "")
    print(f"Abstracts taken from the other sheet: {len(df)} articles "
          f"({by_position} matched by row position because the title differs)")
    df = df.copy()
    df["abstract"] = abstracts
    if "doi" not in cols_main and d_abs:
        df["doi"] = dois
    return df


def read_articles(path, sheet=None, abstract_sheet=None):
    ext = Path(path).suffix.lower()
    if ext in (".xlsx", ".xls"):
        df = pd.read_excel(path, sheet_name=sheet or 0)
        if abstract_sheet:
            df = add_abstracts(df, pd.read_excel(path, sheet_name=abstract_sheet))
    elif ext == ".ris":
        df = read_ris(path)
    else:  # .csv or no extension: detects comma or semicolon
        df = pd.read_csv(path, sep=None, engine="python", encoding="utf-8-sig")

    columns = {str(c).strip().lower(): c for c in df.columns}
    col_title = next((columns[n] for n in TITLE_NAMES if n in columns), None)
    col_abs = next((columns[n] for n in ABSTRACT_NAMES if n in columns), None)
    if not col_title or not col_abs:
        sys.exit(f"Could not find the title/abstract columns. Columns in the file: {list(df.columns)}\n"
                 f"Add the names to TITLE_NAMES / ABSTRACT_NAMES in the script.")

    df = df.fillna("")
    # article id: uses the "id" column (or an unnamed first column) if it has no repeats;
    # otherwise, uses the row number.
    col_id = columns.get("id", columns.get("nº", df.columns[0]))
    use_col_id = (str(col_id).lower() in ("id", "nº") or str(col_id).startswith("Unnamed")) and df[col_id].is_unique
    col_doi = columns.get("doi")
    return [{"id": str(r[col_id]) if use_col_id else str(i + 1),
             "title": str(r[col_title]).strip(),
             "abstract": str(r[col_abs]).strip(),
             "doi": str(r[col_doi]).strip() if col_doi else ""}
            for i, r in df.iterrows()]


def remove_duplicates(articles):
    # same title = duplicate, except when the DOIs differ (different papers)
    dois_by_title, unique = {}, []
    for x in articles:
        t, d = x["title"].lower(), x["doi"].lower()
        dois = dois_by_title.get(t)
        if dois is None:
            dois_by_title[t] = {d} - {""}
            unique.append(x)
        elif d and dois and d not in dois:
            dois.add(d)
            unique.append(x)
        elif d and not dois:
            dois.add(d)
    return unique


# ----------------------------------------------------------------------------
# 4) API CALLS
# ----------------------------------------------------------------------------
def client(provider, model=""):
    if provider == "bedrock-anthropic":  # reads AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY
        if model.startswith(("us.", "global.", "eu.", "apac.")):  # inference profile -> bedrock-runtime
            from anthropic import AnthropicBedrock
            return AnthropicBedrock(aws_region=AWS_REGION)
        from anthropic import AnthropicBedrockMantle
        return AnthropicBedrockMantle(aws_region=AWS_REGION)
    if provider == "bedrock-openai":  # reads AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY
        from openai import OpenAI
        from openai.providers import bedrock
        endpoint = "runtime" if model.startswith(("us.", "global.", "eu.", "apac.")) else "mantle"
        return OpenAI(provider=bedrock(region=AWS_REGION, api_key=None, endpoint=endpoint))
    if provider == "anthropic":
        import anthropic
        return anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    from openai import OpenAI
    if provider == "openai":
        return OpenAI()  # reads OPENAI_API_KEY
    if provider == "gemini":  # OpenAI-compatible endpoint documented by Google
        return OpenAI(api_key=os.environ["GEMINI_API_KEY"],
                      base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
    if provider == "xai":  # the Grok API is OpenAI-compatible
        return OpenAI(api_key=os.environ["XAI_API_KEY"], base_url="https://api.x.ai/v1")
    if provider == "local":  # local OpenAI-compatible server (LM Studio)
        return OpenAI(api_key="lm-studio", timeout=600,
                      base_url=os.environ.get("LOCAL_LLM_URL", "http://localhost:1234/v1"))
    raise ValueError(provider)


NO_TEMPERATURE = "model default (temperature not supported)"
LAST_USAGE = {}  # tokens of the last call: {"input_tokens": .., "output_tokens": ..} (used for cost monitoring)


def refused_temperature(error):
    return "temperature" in str(error).lower()


def call(cli, provider, model, user_text, effort=None):
    """Returns (response_text, temperature_used)."""
    if provider in ("anthropic", "bedrock-anthropic"):
        import anthropic
        # The current Anthropic SDK no longer has a temperature argument; we try it via extra_body.
        args = dict(model=model, max_tokens=4000, system=SYSTEM_PROMPT,
                    messages=[{"role": "user", "content": user_text}])
        if effort:  # lower effort = less thinking = cheaper
            args["output_config"] = {"effort": effort}
        try:
            r, temp = cli.messages.create(**args, extra_body={"temperature": 0}), 0
        except anthropic.BadRequestError as e:
            if not refused_temperature(e):
                raise
            r, temp = cli.messages.create(**args), NO_TEMPERATURE
        u = getattr(r, "usage", None)
        LAST_USAGE.clear()
        LAST_USAGE.update(input_tokens=getattr(u, "input_tokens", None), output_tokens=getattr(u, "output_tokens", None))
        if r.stop_reason == "refusal":
            raise RuntimeError(f"model refused: {r.stop_details}")
        text = "".join(b.text for b in r.content if b.type == "text")
        return text, temp

    import openai
    args = dict(model=model,
                messages=[{"role": "system", "content": SYSTEM_PROMPT},
                          {"role": "user", "content": user_text}])
    if provider != "local":  # LM Studio does not accept "json_object"; the prompt already asks for JSON
        args["response_format"] = {"type": "json_object"}
    try:
        r, temp = cli.chat.completions.create(**args, temperature=0), 0
    except openai.BadRequestError as e:
        if not refused_temperature(e):
            raise
        r, temp = cli.chat.completions.create(**args), NO_TEMPERATURE
    u = getattr(r, "usage", None)  # completion_tokens already includes the reasoning tokens
    LAST_USAGE.clear()
    LAST_USAGE.update(input_tokens=getattr(u, "prompt_tokens", None), output_tokens=getattr(u, "completion_tokens", None))
    return r.choices[0].message.content, temp


RETRIES = 4  # transient errors (rate limit, timeout, 5xx) are retried with a growing wait


def call_with_retry(cli, provider, model, user_text, effort=None):
    import time
    for attempt in range(RETRIES + 1):
        try:
            return call(cli, provider, model, user_text, effort)
        except Exception as e:
            status = getattr(e, "status_code", None)
            transient = status in (408, 409, 429, 500, 502, 503, 504, 529) or status is None and any(
                k in type(e).__name__.lower() for k in ("timeout", "connection", "ratelimit", "throttl"))
            if not transient or attempt == RETRIES:
                raise
            wait = 10 * 2 ** attempt
            print(f"  {model}: {type(e).__name__} ({status}); retrying in {wait}s")
            time.sleep(wait)


def write_json_atomic(path, data):
    """Writes to a temporary file and renames it, so an interrupted run never leaves a half-written JSON."""
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def extract_json(text):
    # takes the first JSON object that has a "decision" key, ignoring any text or extra JSON around it
    dec, d, i = json.JSONDecoder(), None, 0
    text = text or ""
    while (i := text.find("{", i)) != -1:
        try:
            obj, _ = dec.raw_decode(text, i)
        except ValueError:
            i += 1
            continue
        if isinstance(obj, dict) and "decision" in obj:
            d = obj
            break
        i += 1
    if d is None:
        raise ValueError(f"response without a valid JSON decision: {text[:300]!r}")
    d["decision"] = str(d.get("decision", "")).strip().upper()
    if d["decision"] not in ("INCLUDE", "EXCLUDE"):
        raise ValueError(f"invalid decision: {d['decision']!r}")
    return d


# ----------------------------------------------------------------------------
# 5) MAIN PROGRAM
# ----------------------------------------------------------------------------
def list_models():
    for prov in ("anthropic", "openai", "xai", "gemini", "local", "bedrock-openai"):
        try:
            ids = sorted(m.id for m in client(prov).models.list())
            print(f"\n[{prov}]\n  " + "\n  ".join(ids))
        except Exception as e:
            print(f"\n[{prov}] could not list models: {e}")


def list_bedrock():
    """Shows the Claude/OpenAI models and inference profiles your AWS account can see in AWS_REGION."""
    import boto3
    bed = boto3.client("bedrock", region_name=AWS_REGION)
    for prov in ("anthropic", "openai"):
        try:
            ms = bed.list_foundation_models(byProvider=prov)["modelSummaries"]
            print(f"\n[Bedrock {AWS_REGION} - {prov} models]")
            for m in ms:
                print(f"  {m['modelId']}  ({m.get('modelLifecycle', {}).get('status', '')})")
        except Exception as e:
            print(f"\n[Bedrock {prov}] could not list: {e}")
    try:
        ps = bed.list_inference_profiles()["inferenceProfileSummaries"]
        print(f"\n[Bedrock {AWS_REGION} - inference profiles]")
        for x in ps:
            if any(k in x["inferenceProfileId"] for k in ("anthropic", "openai")):
                print(f"  {x['inferenceProfileId']}")
    except Exception as e:
        print(f"\n[Bedrock inference profiles] could not list: {e}")


# --direct: same models, but through the Anthropic / OpenAI APIs instead of Bedrock
DIRECT = {"bedrock-anthropic": ("anthropic", lambda m: re.sub(r"^([a-z]+\.)?anthropic\.", "", m)),
          "bedrock-openai": ("openai", lambda m: re.sub(r"^([a-z]+\.)?openai\.", "", m))}


def model_dir(model):
    return OUTPUT_DIR / model.replace("/", "_")


def write_summary(articles):
    try:
        _write_summary(articles)
    except PermissionError as e:  # e.g. summary.csv open in Excel; the JSON answers are already saved
        print(f"\nCould not write the summary ({e}). Close the file and run the same command again.")


def _write_summary(articles):
    # reads the saved JSONs of every model in MODELS (even ones run in another window)
    rows = []
    for art in articles:
        row = {"id": art["id"], "doi": art["doi"], "title": art["title"]}
        for cfg in MODELS:
            f = model_dir(cfg["model"]) / f"{art['id']}.json"
            if f.exists():
                row[cfg["model"]] = json.loads(f.read_text(encoding="utf-8")).get("decision")
        rows.append(row)
    df = pd.DataFrame(rows)
    cols = [c["model"] for c in MODELS if c["model"] in df.columns]

    def majority(r):
        v = r.value_counts()
        if v.empty:
            return ""
        return "TIE" if len(v) > 1 and v.iloc[0] == v.iloc[1] else v.index[0]

    df["majority"] = df[cols].apply(majority, axis=1) if cols else ""
    df["full_agreement"] = df[cols].notna().all(axis=1) & df[cols].nunique(axis=1).eq(1) if cols else False
    for extra in EXTRA_SUMMARY_MODELS:  # comparison-only columns, e.g. "claude-opus-5-5 (extra)"
        if extra in cols:
            continue
        decisions = []
        for art in articles:
            f = model_dir(extra) / f"{art['id']}.json"
            decisions.append(json.loads(f.read_text(encoding="utf-8")).get("decision") if f.exists() else None)
        if any(decisions):
            df[f"{extra} (extra)"] = decisions
    df.to_csv(OUTPUT_DIR / "summary.csv", index=False, encoding="utf-8-sig")
    print(f"\nSummary saved to {OUTPUT_DIR / 'summary.csv'}")
    print(df[cols + ["majority"]].apply(lambda c: c.value_counts()).fillna(0).astype(int).to_string())

    # one CSV per model with every field of every answer (criteria_status expanded into C1..C6 columns)
    for cfg in MODELS:
        folder = model_dir(cfg["model"])
        rows = []
        for art in articles:
            f = folder / f"{art['id']}.json"
            if not f.exists():
                continue
            d = json.loads(f.read_text(encoding="utf-8"))
            d.pop("raw_response", None)
            status = d.pop("criteria_status", None) or {}
            if isinstance(status, dict):
                d.update({k: v for k, v in status.items()})
            rows.append(d)
        if rows:
            name = cfg["model"].replace("/", "_")
            pd.DataFrame(rows).to_csv(OUTPUT_DIR / f"details_{name}.csv", index=False, encoding="utf-8-sig")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?", help="CSV, XLSX or RIS with title and abstract")
    p.add_argument("--limit", type=int, help="evaluate only the first N articles (test)")
    p.add_argument("--model", help="run only the model whose name contains this text (e.g. claude, gpt, grok, gemma)")
    p.add_argument("--remove-duplicates", action="store_true",
                   help="evaluate each repeated title only once (different DOIs count as different papers)")
    p.add_argument("--sheet", help="Excel sheet to read (default: the first one), e.g. Triagem")
    p.add_argument("--abstract-sheet", help="Excel sheet with the abstracts, when --sheet has none")
    p.add_argument("--output", default="results", help="output folder (default: results)")
    p.add_argument("--prompt", choices=["strict", "lenient"], default="strict",
                   help="strict (default) = first LLM filter, criteria C1-C6, results in <output>_strict; "
                        "lenient = first test prompt, results in <output>")
    p.add_argument("--list-models", action="store_true")
    p.add_argument("--list-bedrock", action="store_true", help="list the Bedrock models/profiles your AWS account sees")
    p.add_argument("--direct", action="store_true",
                   help="call Claude/GPT through their own APIs (ANTHROPIC_API_KEY / OPENAI_API_KEY) instead of Bedrock")
    a = p.parse_args()

    if a.list_models:
        return list_models()
    if a.list_bedrock:
        return list_bedrock()
    if a.direct:
        global MODELS
        MODELS = [dict(c, provider=DIRECT[c["provider"]][0], model=DIRECT[c["provider"]][1](c["model"]))
                  if c["provider"] in DIRECT else c for c in MODELS]
    if not a.file:
        p.error("provide the articles file")

    global OUTPUT_DIR, SYSTEM_PROMPT
    SYSTEM_PROMPT = PROMPTS[a.prompt]
    # strict results get the "_strict" suffix; lenient keeps the plain folder (where the first test run is)
    OUTPUT_DIR = Path(a.output.rstrip("/\\") + "_strict") if a.prompt == "strict" else Path(a.output)
    print(f"Prompt: {a.prompt} -> results in {OUTPUT_DIR}")
    articles = read_articles(a.file, a.sheet, a.abstract_sheet)
    no_abs = [x["id"] for x in articles if not x["abstract"]]
    if no_abs:
        print(f"WARNING: {len(no_abs)} articles without abstract (ids: {no_abs[:10]})")
    if a.remove_duplicates:
        articles = remove_duplicates(articles)
    articles = articles[: a.limit]

    to_run = [c for c in MODELS if not a.model or a.model.lower() in c["model"].lower()]
    if not to_run:
        sys.exit(f"No model in MODELS matches '{a.model}'.")
    print(f"{len(articles)} articles x {len(to_run)} models")
    OUTPUT_DIR.mkdir(exist_ok=True)

    for cfg in to_run:
        prov, model = cfg["provider"], cfg["model"]
        folder = model_dir(model)
        folder.mkdir(parents=True, exist_ok=True)
        cli = client(prov, model)
        done = sum((folder / f"{x['id']}.json").exists() for x in articles)
        print(f"\n{model}: {done} already answered, {len(articles) - done} to go")
        errors = 0

        for n, art in enumerate(articles, 1):
            out = folder / f"{art['id']}.json"
            if out.exists():  # allows resuming without paying again
                try:
                    saved_prompt = json.loads(out.read_text(encoding="utf-8")).get("prompt")
                except ValueError:
                    saved_prompt = "corrupted"
                if saved_prompt in (None, a.prompt) or (a.prompt, saved_prompt) == ("lenient", "default"):
                    continue
                print(f"  {model} | {art['id']}: saved answer used prompt '{saved_prompt}', redoing with '{a.prompt}'")
            user_text = USER_TEMPLATE.format(title=art["title"], abstract=art["abstract"])
            try:
                text, temp = call_with_retry(cli, prov, model, user_text, cfg.get("effort"))
                d = extract_json(text)
            except Exception as e:
                errors += 1
                print(f"  ERROR {model} article {art['id']}: {e}")
                continue  # not saved; it will be retried on the next run
            res = {
                "decision": d["decision"],
                "criterion": d.get("criterion"),
                "justification": d.get("justification"),
                **{k: v for k, v in d.items() if k not in ("decision", "criterion", "justification")},
                "prompt": a.prompt,
                "date": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                "model": model, "provider": prov, "temperature": temp, "effort": cfg.get("effort"),
                "input_tokens": LAST_USAGE.get("input_tokens"), "output_tokens": LAST_USAGE.get("output_tokens"),
                "article_id": art["id"], "doi": art["doi"], "title": art["title"],
                "raw_response": text,
            }
            write_json_atomic(out, res)
            print(f"  [{n}/{len(articles)}] {model} | {art['id']} | {res['decision']} | {res['criterion']}")
        if errors:
            print(f"{model}: {errors} articles failed and were not saved; run the same command again to retry them")

    write_summary(articles)


if __name__ == "__main__":
    main()
