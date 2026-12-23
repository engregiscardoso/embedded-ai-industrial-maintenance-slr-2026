# Embedded and Edge AI for Industrial Maintenance: study selection with LLM-assisted screening

This repository holds the code, inputs and outputs of the study selection and data extraction of the systematic
literature review *A Systematic Literature Review of Embedded and Edge AI for Industrial Maintenance: Definitions,
Architectures, and Challenges* (IEEE Access, under review). It contains only the steps and model runs that were
actually used in the review, in the order they were executed. **The review includes 260 studies: 58 from the
database search and 202 from three rounds of snowballing.** Eligibility screening selected 376 studies (150 from the
databases and 226 from snowballing); during the full reading for data extraction, the authors removed 116 of them
(92 from the databases and 24 from snowballing) because they did not make clear that the AI models had been executed
and evaluated on identified embedded or edge hardware, with results obtained on that hardware (section 5).

| Step | Folder | What it does | Records in → out |
|---|---|---|---|
| 1 | `1_triagem_bases/` | Merges the database exports, removes duplicates, filters by document type and search string, sets reviews aside | 6,273 identified → 1,998 |
| 2 | `2_triagem_titulo_resumo/` | Title and abstract screening by three LLMs (Claude, GPT, Grok), 2-of-3 majority | 1,996 screened → 615 |
| 3 | `3_triagem_texto_completo/` | Full-text assessment by the same three LLMs; Claude's decision adopted | 551 assessed → 164 |
| 4 | `4_validacao_humana/` | Blind validation by the authors: reference set (99 reports) used to choose the full-text rule, plus a random sample (163 records) of the automatic exclusions | 263 reports read |
| — | `Final Analysis.xlsx` | **Every decision taken for every record**, from step 2 to the authors' final decision | 1,996 database rows + 1,829 snowballing rows |
| 5 | `5_snowballing/` | Three rounds of backward and forward snowballing (OpenAlex), screened with the same pipeline | 12,462 new records → 226 included |
| 6 | `Filtro Claude.xlsx`, `Filtro GPT.xlsx` | Additional LLM-assisted full-text check of the 340 snowballing reports approved by Claude, before the authors' reading | 340 → 226 |
| 7 | `SPQ_Full_Text.xlsx` / `.md` | Data extraction: full reading of the 376 eligible studies, answers to SPQ1–SPQ16 and the authors' final decision (`Autor Decision` Y/N with the exclusion justification); the `.md` holds only the included studies | 376 read → 260 included |
| — | `6_fluxo_prisma/` | PRISMA 2020 flow diagram (draw.io) | — |

```
Final/
├── README.md
├── requirements.txt                      <- Python libraries for steps 2 and 3
├── .gitignore                            <- what is not distributed (see "Not distributed" below)
├── Final Analysis.xlsx                   <- consolidated decisions (see section 5)
├── Filtro Claude.xlsx / Filtro GPT.xlsx  <- additional full-text check of the snowballing reports (section 4b)
├── SPQ_Full_Text.xlsx                    <- data extraction of the 376 eligible studies, with Autor Decision (Y = 260, N = 116)
├── SPQ_Full_Text.md                      <- extraction of the 260 included studies as Markdown (title, citation key, 16 answers)
├── excluidos_borda_SPQ1.md / excluidos_hardware_SPQ1.csv  <- the 116 studies removed during data extraction, with reasons
├── 1_triagem_bases/                      <- step 1 (Jupyter notebook, database exports and its outputs)
├── 2_triagem_titulo_resumo/
│   ├── triagem_llm.py
│   ├── titles_abstracts_input.csv        <- the 1,996 records sent to the models (not distributed)
│   └── results_triagem_teste_strict/     <- answers of the three models (one JSON per record)
├── 3_triagem_texto_completo/
│   ├── triagem_texto_completo.py
│   └── results_fulltext_strict/          <- answers of the three models (one JSON per report)
├── 4_validacao_humana/
│   ├── sortear_validacao_complementar.py <- complementary random sample for the authors' validation
│   ├── validacao_complementar_sorteados.csv  <- the 163 records it drew (Nº, stratum, author)
│   └── kappa_conjunto_referencia.py      <- recomputes the κ of the models on the reference set (read-only)
├── 5_snowballing/                        <- snowballing (own README): scripts, saida*/ and triagem_llm/
└── 6_fluxo_prisma/                       <- PRISMA 2020 flow diagram (fluxo_prisma_260.drawio)
```

### Not distributed

`.gitignore` keeps out of the repository: the PDFs of the articles and the full text extracted from them
(`_extracted/`, `_sent/`), because of copyright; the photos of the authors and the manuscript sources (personal
data and unpublished article); the database exports and every file that holds the abstracts of the
records, because the abstracts belong to their publishers and the terms of Scopus, IEEE Xplore and the ACM Digital
Library restrict the redistribution of their exports
(`1_triagem_bases/`: the `.bib`/`.csv` exports, `refs_*`, `surveys_*`, `excluidos_filtro_*` and
`amostra_validacao_*.xlsx`; `2_triagem_titulo_resumo/titles_abstracts_input.csv`; and, in `5_snowballing/saida*/`,
`candidatos_snowballing.csv`, `removidos_ja_identificados.csv`, `excluidos_tipo.csv`, `excluidos_filtro.csv` and
`revisoes_surveys.csv`); working backups and superseded drafts; the OpenAlex cache (`5_snowballing/cache_openalex/`, regenerated by
`snowballing.py`); and Python/IDE files. API keys are never stored in the code: they are read from environment
variables. The files with abstracts are regenerated by running the notebook of step 1 on new exports of the
documented search strings, and by `snowballing.py`/`snowballing_rodada.py` from OpenAlex; a new run may return
different records, and `graphics_stq1.py`, `triagem_llm.py` and the snowballing scripts need these files as input.
The ids, titles and decisions are kept in the distributed outputs (e.g., the JSONs, `summary.csv`,
`Final Analysis.xlsx`), and the authors' decisions on the filter validation sample are in
`amostra_validacao_ago_2026_v3_decisoes.csv` (without abstracts). To re-run the full-text steps, use your own copies of the articles; `pdf_matching.csv` lists the file
used for each report.

### Database search queries (executed on September 9, 2026)

The queries below are the same as in Appendix A of the article, as plain text for copying. The four blocks are the
same in all databases; only the syntax and the searchable fields differ.

**Scopus (TITLE-ABS-KEY):**

```
TITLE-ABS-KEY((industry* OR manufacturing OR "smart factory" OR IIoT) AND ("predictive maintenance" OR "prescriptive maintenance" OR "machine health monitoring" OR "equipment health monitoring") AND (embedded OR edge OR tiny OR IoT OR microcontroller OR "resource-constrained" OR "low-power" OR "model compression" OR tinyML OR quantization) AND (learn* OR intelligen* OR model* OR "data-driven" OR AI))
```

**IEEE Xplore (All Metadata):**

```
((industry* OR manufacturing OR "smart factory" OR IIoT) AND ("predictive maintenance" OR "prescriptive maintenance" OR "machine health monitoring" OR "equipment health monitoring") AND (embedded OR edge OR tiny OR IoT OR microcontroller OR "resource-constrained" OR "low-power" OR "model compression" OR tinyML OR quantization) AND (learn* OR intelligen* OR model* OR "data-driven" OR AI))
```

**ACM Digital Library (All fields, ACM Full-Text Collection):**

```
((industry* OR manufacturing OR "smart factory" OR IIoT) AND ("predictive maintenance" OR "prescriptive maintenance" OR "machine health monitoring" OR "equipment health monitoring") AND (embedded OR edge OR tiny OR IoT OR microcontroller OR "resource-constrained" OR "low-power" OR "model compression" OR tinyML OR quantization) AND (learn* OR intelligen* OR model* OR "data-driven" OR AI))
```

---

## 1. Database processing (`1_triagem_bases/`)

**Notebook:** `proc_refs_epdm_AGO_2026_v3.ipynb` (version 3, November 2026). It was written for Google Colab:
before running, set `BASE` (first parameter cell) to the folder that holds the exports, or remove the
`google.colab` lines to run it locally. Every parameter that affects the result is in that cell
(`TOL_ANO = 1`, `SIM_AUTO = 0.95`, `SIM_REVISAR = 0.88`, `SEMENTE = 42`, `N_AMOSTRA_VALIDACAO = 200`).

**Inputs** (exports of the searches, used as downloaded; not distributed):

| File | Database |
|---|---|
| `scopus_2024.bib`, `scopus_2026.bib` | Scopus (BibTeX) |
| `ieee_2024.csv`, `ieee_2025.csv`, `ieee_2026.csv` | IEEE Xplore (CSV) |
| `acm_2024.bib`, `acm_2026.bib` | ACM Digital Library (BibTeX) |

**Processing, in order** (the count of each step is written to `fluxo_prisma_ago_2026_v3.csv`):

1. **Loading.** The BibTeX files are read with fixes for two problems that make `bibtexparser` 1.4.3 drop entries
   silently (citation keys with spaces and unbalanced `{` in one-line fields). Each record gets a stable id
   (`R00001`, ...). 6,273 records identified: Scopus 2,851, IEEE Xplore 2,117, ACM DL 1,305.
2. **Normalization.** The three exports are mapped to the same columns (authors, title, year, venue, DOI,
   abstract, keywords, document type, source).
3. **Deduplication** in three steps: same normalized DOI; same normalized title with compatible DOI and year
   (difference ≤ 1 year); nearly identical title (similarity ≥ 0.95) with compatible DOI and year. Short or generic
   titles (editorial, preface...) are deduplicated by DOI only. The record kept is the one with an abstract and from
   the database of highest priority (Scopus, then IEEE Xplore, then ACM DL); the column `source` lists every database
   where the study was found. 1,208 duplicates removed, 5,065 records left. Pairs with similarity between 0.88 and
   0.95 are only listed for manual checking.
4. **Document type.** Journal articles, conference papers, book chapters, reviews and short surveys are kept;
   proceedings volumes, books, editorials, errata, retracted documents and similar are excluded. 543 excluded,
   4,522 left. No year or language restriction was applied.
5. **Search-string filter.** The string is applied to the whole record (title + abstract + author keywords + indexed
   terms, as `TITLE-ABS-KEY`). A record passes when it has at least one term from each of the four groups
   (industrial, maintenance, embedded/edge, AI/ML). 2,193 excluded, 2,329 left.
   **Missing metadata:** empty fields are treated as empty text, with no special rule (no "keep when in doubt", no
   lookup in another source); each record is matched on the fields it has. Of the 4,522 records reaching this step,
   236 had neither author nor index keywords: 59 passed on title + abstract and 177 were excluded (149 of them from
   the ACM DL, whose search covered the full text, 26 from Scopus and 2 from IEEE Xplore). 552 had no author keywords
   (297 excluded) and 1,444 no indexed terms (992 excluded). The 10 records without an abstract were all excluded
   (6 of them also had no keywords, so they were judged on the title alone). No record lacked a title. The validation
   sample of 200 filter exclusions (`amostra_validacao_ago_2026_v3.xlsx`, seed 42) was judged on title, abstract and
   keywords against the screening criteria, independently by two authors (columns `relevante? (S/N) - revisor 1/2`);
   the first author resolved the disagreements (column `Decisão final`). Reviewer 1 marked 3 as relevant (R02883,
   R05821, R05012) and reviewer 2 marked 2 (R01543, R05671), with no overlap: agreement 195/200 (97.5%; PABAK 0.95;
   Cohen's kappa -0.01, uninformative at this near-zero prevalence). Final decision: 0/200 relevant, so the filter's
   false-negative rate is estimated at 0% (one-sided 95% upper bound 1.5%, about 33 of the 2,193 exclusions).
6. **Reviews and surveys.** Records whose document type is review/short survey, whose title or author keywords contain
   *review/survey*, or whose abstract presents the work itself as a review are set aside. 331 set aside;
   **1,998 records go to the title and abstract screening** (`refs_ago_2026_v3.csv`).

**Outputs** (all generated by the notebook):

| File | Content |
|---|---|
| `refs_ago_2026_v3.csv` / `.xlsx` | The 1,998 primary-study records sent to the title and abstract screening (CSV separated by `;`); not distributed |
| `surveys_ago_2026_v3.csv` / `.xlsx` | The 331 records identified as reviews or surveys, with the reason of each mark; not distributed |
| `duplicados_removidos_ago_2026_v3.csv` / `.xlsx` | The 1,208 duplicates removed, with the id of the record kept and the reason |
| `possiveis_duplicados_revisar_ago_2026_v3.xlsx` | The 63 possible duplicates that were not removed automatically, for manual checking |
| `excluidos_tipo_ago_2026_v3.xlsx` | The 543 records excluded by document type |
| `excluidos_filtro_ago_2026_v3.xlsx` | The 2,193 records excluded by the search string, with the missing groups of each one; not distributed |
| `amostra_validacao_ago_2026_v3.xlsx` | Random sample (seed 42) of 200 records excluded by the search string, for estimating the filter's false-negative rate; assessed by two authors, 0/200 relevant; not distributed |
| `amostra_validacao_ago_2026_v3_decisoes.csv` | The same 200 records without abstract and keywords, with the decisions of the two authors and the final decision (distributed) |
| `fluxo_prisma_ago_2026_v3.csv` | Number of records at each step, used in the PRISMA 2020 diagram |

At the start of the title and abstract screening, two pairs of records with identical titles were found to be the
same study, so 1,996 records were screened (rows of `Final Analysis.xlsx`).

## 2. Title and abstract screening (`2_triagem_titulo_resumo/`)

**Script:** `triagem_llm.py`. Each record (title + abstract only) is sent with the same prompt to three models,
which answer INCLUDE or EXCLUDE in JSON:

| Model | Exact ID | Access | Records answered |
|---|---|---|---|
| Claude Sonnet 5.5 | `us.anthropic.claude-sonnet-5-5` (effort `low`) | Amazon Bedrock | 1,996 |
| GPT-6 Luna | `us.openai.gpt-6-luna` | Amazon Bedrock | 1,996 |
| Grok 4.20 | `grok-4.20-0309-reasoning` (temperature 0) | xAI API | 1,988 |

Grok returned no valid answer for 8 records (`Nº` 2079 to 2086), so there is no JSON for them; they were counted
as non-approvals by Grok (empty cells in `Final Analysis.xlsx`).

Only the title and abstract are sent to the models (`USER_TEMPLATE = "TITLE: {title}\n\nABSTRACT: {abstract}"`;
the input file `titles_abstracts_input.csv` has only `id, doi, title, abstract`); keywords are not used at this step.
All 1,996 records had a title and an abstract. The JSON answers store the decision, criteria, justification, date,
model, DOI and title, but not the text sent; the fields sent are documented by the script and the input file.

The prompt (`SYSTEM_PROMPT_STRICT` in the script, the default) evaluates criteria C1–C6: industrial application,
maintenance as the central focus, AI/ML implemented, edge/embedded inference, real data and peer-reviewed publication.
Each criterion is marked MET / NOT_MET / NR. A record is excluded when a criterion is NOT_MET or when C1–C3 are not
shown; C4–C6 exclude only with clear evidence against them. Claude and GPT do not accept `temperature`, so their
default sampling was used and recorded in each JSON. Runs: November 26 and 27, 2026.

A record goes to full-text assessment when **at least two of the three models** include it.

**Input:** `titles_abstracts_input.csv` (next to the script; not distributed, see "Not distributed"): the 1,996 screened records with `id` (= `Nº`),
`doi`, `title` and `abstract`, exactly as they were sent to the models. In the original runs this list was read from
the authors' internal workbook `Triagem_Teste.xlsx` (sheet `Triagem`, abstracts from sheet `claude abstract`), which
is not distributed because it also holds working sheets of the reviewers; `titles_abstracts_input.csv` was exported
from it with the script's own reader (`read_articles`), and the ids and titles match the saved JSONs one to one.
`1_triagem_bases/refs_ago_2026_v3.csv` has the same records, but with the notebook's ids (`R00001`...) and before
the removal of the two duplicate pairs, so it does not reproduce the file names of the JSONs.

Commands (run inside `2_triagem_titulo_resumo/`, one window per model; the script writes to `<output>_strict` and
skips every record that already has a JSON). With the JSONs in place, the Claude and GPT commands send nothing
again. **The Grok command does send the 8 records without a JSON (`Nº` 2079 to 2086) to the xAI API again**, which is
paid and would add answers that did not exist in the review; to keep the results as published, do not run it, or
run it on a copy of the folder.
```
python triagem_llm.py titles_abstracts_input.csv --output results_triagem_teste --model claude
python triagem_llm.py titles_abstracts_input.csv --output results_triagem_teste --model gpt
python triagem_llm.py titles_abstracts_input.csv --output results_triagem_teste --model grok
```
Original command: `python triagem_llm.py Triagem_Teste.xlsx --sheet Triagem --abstract-sheet "claude abstract" --output results_triagem_teste --model <claude|gpt|grok>`.

Keys: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION=us-east-2` (Bedrock) and `XAI_API_KEY` (Grok),
always as environment variables, never in the code. `python triagem_llm.py --list-bedrock` lists the Bedrock models
the AWS account can use (needs `boto3`).

**Outputs (`results_triagem_teste_strict/`):**
- `<model>/<Nº>.json`: one answer per record: decision, criterion, justification, C1–C6, hardware, inference and
  training location, data origin, equipment, sensors, signals, maintenance type, raw answer of the model, tokens,
  model ID, temperature and date. The folders also contain JSONs of records that were later removed from the
  record list; only the ids present in `Final Analysis.xlsx` were used.
- `summary.csv`: the decision of each model side by side, the majority and whether the three agree.
- `details_<model>.csv`: every field of every answer of that model (opens in Excel).

## 3. Full-text assessment (`3_triagem_texto_completo/`)

**Script:** `triagem_texto_completo.py`. It takes every record of `Final Analysis.xlsx` with
`Abstract and Title Filter >= 2`, finds its PDF, extracts the text locally (`pymupdf4llm`, no AI) and sends the
abstract, introduction, methodology/architecture, results and conclusion to one model per run. Related work,
references, acknowledgments, appendices and biographies are removed. The prompt is the same as in step 2; only the
words that referred to the title and abstract now refer to the text (exact prompt in `prompt_fulltext.txt`, and its
hash in every JSON). 551 reports were assessed (64 of the 615 could not be retrieved). Runs: November 27, 2026.

| Model | Exact ID | Access |
|---|---|---|
| Claude Sonnet 5.5 | `us.anthropic.claude-sonnet-5-5` | Amazon Bedrock |
| GPT-6 Luna | `us.openai.gpt-6-luna` | Amazon Bedrock |
| Grok 4.6 | `us.xai.grok-4.6` (temperature 0) | Amazon Bedrock (Grok 4.20 is not offered there) |

Against the authors' decisions on the reference set, Claude alone had the highest agreement among the three models (Cohen's κ = 0.68; unanimity of the three reached
0.70, see below), so
**Claude's full-text decision was adopted**. The κ was computed on the 99 reports of the initial list (section 4:
records marked `Sim`, without the complementary sample and without `Nº` 1176, which was added later). For each
configuration, a report counts as included by the pipeline only if it had at least 2 approvals in the title and
abstract screening **and** the full-text decision of that configuration is `Y`; reports that did not reach the full
text count as excluded. `4_validacao_humana/kappa_conjunto_referencia.py` recomputes the table (read-only):

| Configuration (99 reports: 44 eligible, 55 ineligible) | TP | FP | FN | TN | Sens. | Spec. | κ |
|---|---|---|---|---|---|---|---|
| Title/abstract majority only | 43 | 29 | 1 | 26 | 0.98 | 0.47 | 0.42 |
| + Claude full text | 41 | 13 | 3 | 42 | 0.93 | 0.76 | **0.68** |
| + GPT full text | 43 | 22 | 1 | 33 | 0.98 | 0.60 | 0.55 |
| + Grok full text | 42 | 19 | 2 | 36 | 0.95 | 0.65 | 0.59 |
| + full-text majority (2 of 3) | 42 | 20 | 2 | 35 | 0.95 | 0.64 | 0.57 |
| + full-text unanimity (3 of 3) | 41 | 12 | 3 | 43 | 0.93 | 0.78 | 0.70 |

Unanimity differs from Claude alone by a single report (one false positive fewer) but requires the three models to
assess every report; Claude alone was adopted (full-text cost: Claude 16.81 USD, the three models 39.58 USD).

Restricting the comparison to the reports that reached the full text (about 72) gives lower values for all models
(Claude κ ≈ 0.54), with Claude still the highest; the table above is the one reported.

The 387 reports Claude rejected were excluded with the recorded justification. The 164 it approved went to the
authors, who took the final decision: 163 were read in full and 1 (`Nº` 591) has only its first page available and
was not assessed (`Sem PDF`). Of the 164, 55 belong to the reference set (the 54 of the initial list approved by the
pipeline, plus `Nº` 1176): 42 included and 13 excluded by the authors. The other 108 were read in full during data
extraction and included (`Y - Included in the revision`). **150 eligible studies (42 + 108)**, of which 58 remained in
the final set after the authors' full reading for data extraction (section 5).

**The script imports `triagem_llm.py`** (prompt, model clients and JSON parser of step 2), which is in
`2_triagem_titulo_resumo/`. Add that folder to `PYTHONPATH` before running, from inside `3_triagem_texto_completo/`:
```powershell
$env:PYTHONPATH = "..\2_triagem_titulo_resumo"      # Windows PowerShell
```
```bash
export PYTHONPATH=../2_triagem_titulo_resumo         # Linux / macOS
```
Without it, the script stops with `ModuleNotFoundError: No module named 'triagem_llm'`.

Commands (`<PDF folder>` = folder with the PDFs; one window per model). Windows PowerShell:
```powershell
python triagem_texto_completo.py "<PDF folder>" --articles "..\Final Analysis.xlsx" --estimate
python triagem_texto_completo.py "<PDF folder>" --articles "..\Final Analysis.xlsx" --model claude --mlflow
python triagem_texto_completo.py "<PDF folder>" --articles "..\Final Analysis.xlsx" --model gpt --mlflow
python triagem_texto_completo.py "<PDF folder>" --articles "..\Final Analysis.xlsx" --model grok --mlflow
```
Linux / macOS: the same commands with `"../Final Analysis.xlsx"` (forward slash).

`<PDF folder>` is a local folder with the PDFs of the articles. **The PDFs are not distributed,
because of copyright**, so the paid runs need the reader's own copies of the articles; `pdf_matching.csv` lists the
file used for each report.

**`--summary-only` writes to the results folder.** It makes no API call, but it rewrites `pdf_matching.csv`,
`prompt_fulltext.txt`, `summary_fulltext.csv/.xlsx`, `excluded_justifications.xlsx` and `details_<model>.csv`. Run
without the PDFs, it marks every report as `NO PDF` and leaves the section columns empty, overwriting the files of
the review. The JSONs are read from the `--output` folder, so to rebuild the summaries without the PDFs, run it on a
copy of the results:
```powershell
Copy-Item results_fulltext_strict results_copia -Recurse
python triagem_texto_completo.py "<any folder>" --articles "..\Final Analysis.xlsx" --summary-only --output results_copia
```
The extracted Markdown is cached in `results_fulltext/_extracted` (created on the first run). The text extractor
used was `pymupdf4llm` (the default); the `--extractor docling` option was not used and needs `pip install docling`.

**Outputs (`results_fulltext_strict/`):**
- `<model>/<Nº>.json`: same fields as in step 2, plus sections used, characters sent, tokens, cost and latency.
- `summary_fulltext.csv` / `.xlsx`: one row per report with the decision, criterion and justification of each model.
- `excluded_justifications.xlsx`: one sheet per model with every exclusion, its justification and C1–C6.
- `details_<model>.csv`: every field of every answer.
- `prompt_fulltext.txt`: the exact prompt sent.
- `pdf_matching.csv`: which PDF was used for each report (or NO PDF).
- `cost_estimate.csv`: cost estimate made before the paid runs.
- `errors_us.xai.grok-4.6.csv`: calls that failed and were retried.

## 4. Human validation sample (`4_validacao_humana/`)

The authors read in full a sample of records to check the decisions of the pipeline. Each report was read by one of three
authors (`Autor 1`, `Autor 2`, `Autor 3`), without knowledge of the LLM decisions; the lead author examined the reports
whose decision differed from the pipeline and took the final decision. The lead author also reviewed all title and
abstract decisions of step 2. The sample was built in two
parts, both recorded in `Final Analysis.xlsx` (column `Validação humana`):

1. **Initial list (reference set, 99 records marked `Sim`).** 60 records drawn with the `RAND()` function of
   Microsoft Excel (30 retained and 30 excluded in an earlier title and abstract round), which has no seed and was
   recorded in the workbook right after the draw, plus a sample of 39 articles that had already been
   approved by the authors and were part of the corpus of the earlier manuscript of this review. The draw itself cannot be regenerated; the list of records is what is reproducible. 44 were judged eligible and 55 ineligible. Record `Nº` 1176, from the earlier
   manuscript, also belongs to this reference group (eligible).
2. **Complementary sample (163 records),** drawn by `sortear_validacao_complementar.py` (seed `2026`) on
   November 30, 2026. In each path of automatic exclusion, records not yet read were drawn until that path had the
   same coverage as the initial list has among the records that passed the title and abstract screening
   (72 of 615 = 11.7%):
   - `TA-rejeitados`: 0 or 1 model approval in the title and abstract screening: 135 records drawn;
   - `FT-rejeitados-Claude`: passed the title and abstract screening but rejected by Claude on full text: 28 records.

   Records approved by Claude on full text are not drawn, because all of them are read by the authors. Within each
   stratum the candidates are sorted by `Nº`, shuffled once with the fixed seed and taken from the top of the queue;
   drawn records without an accessible full text (`Sem PDF` / `No access`) are skipped and replaced by the next
   record of the same queue. The authors are assigned in rotation (53, 55 and 55 records). The 163 drawn records are
   listed in `validacao_complementar_sorteados.csv`. After reading them, the authors judged 162 ineligible and 1
   eligible (`Nº` 1054, rejected at the title and abstract stage).

The script wrote `Pendente` and the responsible author in the workbook; the authors replaced `Pendente` with `Sim`
after reading each record. **Do not run the script again**: it recomputes the draw from the records marked `Sim`,
which now include the complementary sample, so it would produce a different list and overwrite the workbook
(even `--simular` no longer reproduces the original draw). The CSV is the record of the draw.

Usage, as originally run (`--simular` only prints the result):
```
python sortear_validacao_complementar.py "Final Analysis.xlsx" --simular
python sortear_validacao_complementar.py "Final Analysis.xlsx"
```

The agreement table of section 3 (κ on the 99 reports of the initial list) is recomputed, without writing anything, by:
```
python kappa_conjunto_referencia.py
```

## 4b. Snowballing (`5_snowballing/`)

Backward and forward snowballing (Wohlin, 2014) through the free OpenAlex API, in three rounds (December 10 and 11,
2026), with the same deduplication, document-type, search-string and review rules as step 1, and removal of every
record already identified by the database search or by earlier rounds. Missing abstracts were taken from Semantic
Scholar when possible; candidates still without an abstract (194: 46, 71 and 77 in the three rounds) went through the
search-string filter on title, keywords and OpenAlex topics and were screened by the LLMs on the title alone (empty
abstract field in the prompt); 29 of them were approved by at least two models. Works without metadata in OpenAlex
(26, 15 and 22) or without a title (4, 7 and 1) were removed before the filters.
Details and commands in `5_snowballing/README.md`.

| | Round 1 | Round 2 | Round 3 | Total |
|---|---|---|---|---|
| Seeds | 150 included studies | 96 reports approved by Claude in round 1 | 142 reports approved by Claude in round 2 | |
| Works collected | 4,631 | 4,263 | 4,134 | 13,028 |
| Without metadata / without title / duplicates / already identified | 26 / 4 / 4 / 284 | 15 / 7 / 1 / 161 | 22 / 1 / 0 / 41 | 63 / 12 / 5 / 486 |
| New records | 4,313 | 4,079 | 4,070 | 12,462 |
| Document type / search string / reviews | 289 / 3,373 / 101 | 235 / 3,088 / 61 | 166 / 3,281 / 39 | 690 / 9,742 / 201 |
| Candidates screened (title and abstract) | 550 | 695 | 584 | 1,829 |
| Approved by ≥ 2 of 3 models | 240 | 350 | 344 | 934 |
| Not retrieved / without decision | 18 / 1 | 37 / 0 | 29 / 0 | 85 |
| Assessed by Claude (full text) | 221 | 313 | 315 | 849 |
| Approved by Claude | 96 | 142 | 102 | 340 |
| Included after the additional check and the authors' eligibility reading | 54 | 103 | 69 | 226 |
| Removed during data extraction (section 5) | 5 | 10 | 9 | 24 |
| **Included in the final set** | **49** | **93** | **60** | **202** |

Title and abstract screening used the same prompt and majority rule as step 2, with Claude Sonnet 5.5, GPT-6 Luna
and Grok 4.6 (`us.xai.grok-4.6`, Amazon Bedrock); the full texts were assessed by Claude alone, the rule adopted in
step 3. Answers are in `5_snowballing/triagem_llm/` (round 1) and `triagem_llm/rodada2/`, `triagem_llm/rodada3/`.

The 340 reports approved by Claude then went through an **additional LLM-assisted full-text check**, done
independently with Claude and GPT (`Filtro Claude.xlsx`, final, and `Filtro GPT.xlsx`); the 66 reports on which the
two disagreed or GPT gave no answer (19 rejected by Claude and approved by GPT, 45 approved by Claude and rejected by
GPT, 2 without a GPT answer) were re-examined; justifications tagged `[Divergência com GPT revisada – mantido]` or
`[Revisado após comparação com GPT]` mark them. **The LLM check excluded 112 reports** (41, 39 and 32 in rounds 1–3):
95 rejected by both models and 17 rejected by Claude and approved by GPT, with the exclusion confirmed on
re-examination. The 47 approved by Claude and rejected (or not answered) by GPT were kept. **The authors' eligibility
reading then excluded 2 more** (S00233, round 1: federated learning only simulated, without demonstrated embedded
inference; S01783, round 3: railway application, outside the industrial scope); in `Filtro Claude.xlsx` both appear
as `REPROVADO`, with the authors' reason in the justification. In total 114 reports were excluded (42, 39 and 33): embedded inference
not demonstrated (74), outside the industrial scope (28), only simulated data (5), language other than English (3),
ineligible publication type (2) and no AI model for the maintenance task (2). `Filtro Claude.xlsx` holds the decision
(`APROVADO` / `REPROVADO`) and the justification for each of the 340 reports.

## 5. Consolidated decisions (`Final Analysis.xlsx`) and extraction (`SPQ_Full_Text.xlsx`)

`Final Analysis.xlsx` (sheet `Planilha1`) has **one row per screened record (1,996) and every decision taken on it**.
It is the reference for all counts reported in the article. The eligible database studies are the rows with
`Validação humana - decisão do autor = Y - Included in the revision`: **150 studies** (42 from the reference set,
marked `Sim` in `Validação humana`, and 108 read during data extraction, marked `Y - Included in the revision`).
The final decision on all 376 eligible studies (database and snowballing) is in the columns `Decisão Final`
(`Incluído na revisão` for the 260 included studies, `Excluído` for the 116 removed during data extraction) and
`Justificativa Decisão Final`; these two columns are empty for every other record.

**Removal during data extraction.** All 376 eligible studies were read in full by the authors to extract and validate
the answers to the research questions. During this reading, 116 studies were removed (92 from the databases and 24 from
snowballing: 5, 10 and 9 from rounds 1, 2 and 3) because they did not make clear that the AI models were executed and
evaluated on identified embedded or edge hardware, with results obtained on that hardware: hardware that ran the
inference not identified (46), edge execution only proposed, simulated, emulated or estimated by a development tool
(22), no results measured on the edge device (20), unclear whether the model ran on the edge device (13), experiments
only on a workstation or server (7), simulated data or simulated plant (5), and edge device only acquiring or
forwarding data (3). **Final set: 260 studies, 58 from the databases and 202 from snowballing (49, 93 and 60).** The
list of removed studies and their reasons is in `excluidos_hardware_SPQ1.csv` (82 studies) and
`excluidos_borda_SPQ1.md` (34 studies).

`SPQ_Full_Text.xlsx` holds the data extraction: one row per eligible study (**376**: the 150 database studies,
identified by `Nº`, and the 226 snowballing studies, identified by `S`-ids) with the citation key used in the article
(column `bib`), the authors' final decision (column `Autor Decision`: `Y` for the 260 included studies, `N` for the
116 removed), the reason of each removal (column `Exclusion justification`) and the answers to SPQ1–SPQ16 (sheet
`SPQ Answers`). The answers were recorded by two authors and
validated by the lead author; for the snowballing studies they were first drafted with LLM assistance and then verified
against the article. Items not reported in a study are coded `NA`. `Nº` 591, approved by Claude but with only the first
page of its full text available, is kept apart in the sheet `Not analyzed` and is not part of the included studies.
`SPQ_Full_Text.md` has the extraction of the 260 included studies only, as Markdown.

The human-validation columns of `Final Analysis.xlsx` refer only to the database search; the eligibility decision of
the snowballing reports is in `Filtro Claude.xlsx` (`APROVADO` = eligible), and the final decision of all 376 eligible
studies is in the columns `Decisão Final` of `Final Analysis.xlsx` and `Autor Decision` of `SPQ_Full_Text.xlsx`.

| Column | Meaning |
|---|---|
| `Nº` | Record id (same id as the JSON file names in steps 2 and 3) |
| `Título` | Title |
| `Access` | Full text retrieved (`Y`) or not accessible (`No access`); empty for records that did not reach the full text |
| `API Claude / GPT / Grok (abstract and title)` | Decision of each model in step 2 (`Y` include, `N` exclude, empty = no valid answer) |
| `Abstract and Title Filter` | Number of models that included the record (formula); `>= 2` goes to the full text |
| `API Claude / GPT / Grok (full text)` | Decision of each model in step 3 |
| `Full Text Filter` | Number of models that included the report in step 3 (formula) |
| `Validação humana` | Authors' reading: `Sim` (read in the validation: initial list or complementary sample; decision in the next columns), `Y - Included in the revision` (approved by Claude on full text and read in full by the authors during data extraction; included), `Sem PDF` (full text not available); empty = not read |
| `Validação humana - autor responsável` | Author who read the report |
| `Validação humana - decisão do autor` | Final decision: `Y - Included in the revision` (the 150 studies included from the databases), `N` (judged ineligible by the author), `Y` (judged eligible by the author but rejected by the LLM pipeline: `Nº` 297, 793, 1054 and 1276, not included, to keep the final set restricted to the reports approved by the adopted pipeline; reported as false negatives) |
| `Validação humana - feedback do autor` | Justification of the author |
| `Decisão Final` | Final decision on the 376 eligible studies after the full reading for data extraction: `Incluído na revisão` (260) or `Excluído` (116); empty for all other records |
| `Justificativa Decisão Final` | `Atende a todos os critérios` for the included studies, or the reason of the removal |

## 6. Environment

Python 3.10 or newer, `pip install -r requirements.txt` (versions used in the review runs; `docling` is listed
only as an optional, unused extractor). Step 1 runs in Google Colab (it installs `bibtexparser==1.4.3` itself).
