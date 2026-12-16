# Snowballing of the included studies

`snowballing.py` runs backward and forward snowballing (Wohlin, 2014) from the 150 studies included in the review
and prepares the new candidates for the same LLM screening used for the database records
(`rodar_triagem_llm.py`). It reads the other folders of `Final`; everything it writes stays in this folder.

## What it does

1. **Seeds.** The 150 rows of `Final/Final Analysis.xlsx` whose author decision is `Y - Included in the revision`.
   Each one is located in [OpenAlex](https://openalex.org) by DOI (taken from
   `Final/2_triagem_titulo_resumo/titles_abstracts_input.csv`), or by title when there is no DOI (similarity ≥ 0.9).
2. **Backward:** every work in the reference list of each seed (`referenced_works`).
   **Forward:** every work that cites a seed (`filter=cites:`). OpenAlex is free and needs no key.
3. **Deduplication among the candidates:** same DOI, or same normalized title with compatible DOI and year
   (difference ≤ 1 year), as in the notebook `proc_refs_epdm_AGO_2026_v3.ipynb`.
4. **Removal of the records already identified** by the database search (the 6,273 records: all output files of the
   notebook in `Final/1_triagem_bases`), by the same DOI / title + year rule. Candidates with the same title as an
   identified record but a different DOI are kept and flagged in `conferir_mesmo_titulo`.
5. **Missing abstracts.** OpenAlex omits many abstracts because of publisher restrictions. For new records without
   one, the script tries the free Semantic Scholar API by DOI (`abstract_source` says where each abstract came from).
   Records that still have no abstract go through the next steps with title and keywords only.
6. **Document type:** journal articles, conference papers and book chapters are kept; reviews go to step 8;
   preprints (not peer reviewed), books, theses, datasets, editorials, errata and similar are excluded.
7. **Search-string filter:** the same four groups of terms as the notebook (industrial, maintenance, embedded/edge,
   AI/ML), on title + abstract + OpenAlex keywords + OpenAlex topics; a record must match all four.
8. **Reviews and surveys** are set aside with the same rules as the notebook.

The rules of steps 3, 4, 7 and 8 are copied from the notebook (`GENERICOS`, `GRUPOS`, `RV_*`); if the notebook
changes, copy the change into the script.

## How to run

```powershell
cd 5_snowballing
python snowballing.py --max-seeds 3     # quick test
python snowballing.py --estimate        # full run + cost estimate of the LLM screening
python snowballing.py --only-filter     # reapply steps 3-8 to the cache, no network
```

The answers of OpenAlex and Semantic Scholar are cached in `cache_openalex/` (collected on December 10, 2026), so a
second run does not download again and `--only-filter` reproduces exactly the 550 candidates. Delete that folder to collect from scratch (for example, to update the forward citations later).
Optional: set `OPENALEX_MAILTO` to an e-mail to use OpenAlex's polite pool; it is not sent otherwise.

**No paid API is called.** `--estimate` only reads the token counts saved in the JSONs of the original screening
(`Final/.../results_*_strict`) and multiplies them by the number of candidates.

## Output (`saida/`)

| File | Content |
|---|---|
| `candidatos_snowballing.csv` | New candidates for the title and abstract screening (`id` = `S00001`..., `doi`, `title`, `abstract` and metadata; `relation` = backward/forward, `seeds` = `Nº` of the seeds that led to it) |
| `fluxo_snowballing.csv` | Number of records at each step (for the PRISMA diagram) |
| `sementes_openalex.csv` | How each seed was found and how many references and citations it has |
| `ligacoes_backward_forward.csv` | Every seed → work link |
| `removidos_ja_identificados.csv` | Candidates already identified by the database search, with the `id` of the matching record |
| `excluidos_tipo.csv`, `excluidos_filtro.csv`, `revisoes_surveys.csv` | Records excluded at each step, with the reason |

The files of `saida*/` that hold abstracts (`candidatos_snowballing.csv`, `removidos_ja_identificados.csv`,
`excluidos_tipo.csv`, `excluidos_filtro.csv`, `revisoes_surveys.csv`) are not distributed (see "Not distributed" in
the main README); `snowballing.py` and `snowballing_rodada.py` regenerate them from OpenAlex.
| `verificacao_elegiveis_perdidos.csv` | Whether the snowballing reached the 4 eligible studies lost by the LLM pipeline (`Nº` 297, 793, 1054, 1276) |
| `estimativa_custo_triagem.csv` | Estimated cost of screening the candidates (with `--estimate`) |
| `log_execucao.txt` | Console output of the full run |

**Result of the run of December 10, 2026:** 150 seeds (148 found in OpenAlex; `Nº` 72 and 1338 not found),
3,356 backward and 1,821 forward links, 4,631 unique works; 4 duplicates and 284 records already identified by the
database search removed; 289 excluded by document type, 3,373 by the search string and 101 set aside as reviews;
**550 candidates** (272 forward, 267 backward, 11 both). Of the 4 eligible studies lost by the pipeline, the
snowballing reaches `Nº` 297 and 1276 (forward), but not 793 and 1054; all four were already identified by the database
search, so they are not new candidates. 1,019 new records had no abstract in OpenAlex, 199 were completed by Semantic
Scholar, and 46 of the 550 candidates still have no abstract.

## LLM screening of the candidates (`rodar_triagem_llm.py`, paid)

Same scripts, prompt and models as the review (`triagem_llm.py` and `triagem_texto_completo.py` of `Final`), with every
answer saved as one JSON per article and model in `triagem_llm/`. **Without `--executar` nothing is sent to any
API**: the script only shows the command and the estimated cost (average cost per article in the review).

```
python rodar_triagem_llm.py titulo-resumo --model claude --executar   # Bedrock, estimated US$ 3.76
python rodar_triagem_llm.py titulo-resumo --model gpt --executar      # Bedrock, estimated US$ 0.22
python rodar_triagem_llm.py titulo-resumo --model grok --executar     # xAI API, estimated US$ 1.21
python rodar_triagem_llm.py consolidar                                # no API: builds "Snowballing Analysis.xlsx"
python rodar_triagem_llm.py texto-completo --pdfs "<PDF folder>" --estimate    # no API
python rodar_triagem_llm.py texto-completo --pdfs "<PDF folder>" --executar    # Claude only, about US$ 4.64
python rodar_triagem_llm.py consolidar                                # adds the full-text decision
```

| Output | Content |
|---|---|
| `triagem_llm/titulo_resumo_strict/<model>/<id>.json` | Title and abstract answer of each model (same fields as in the review), plus `summary.csv` and `details_<model>.csv` |
| `Snowballing Analysis.xlsx` | One row per candidate: decision of each model, `Abstract and Title Filter` (≥ 2 goes to the full text), Claude's full-text decision and empty human-validation columns, as in `Final Analysis.xlsx` (what the authors type there is kept when the file is rebuilt) |
| `triagem_llm/texto_completo/us.anthropic.claude-sonnet-5-5/<id>.json` | Full-text answer of Claude, plus `summary_fulltext.xlsx`, `excluded_justifications.xlsx`, `pdf_matching.csv` |

Keys, as in the review: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION=us-east-2` and `XAI_API_KEY`, as
environment variables. A stopped run can be started again: articles already answered are skipped and not paid twice.
The full-text step needs the PDFs of the approved candidates in one folder (not distributed, copyright). Then the
authors read the reports approved by Claude, as in the review. Wohlin's procedure repeats the snowballing on the newly
included studies until no new study is found.

## Next rounds (`snowballing_rodada.py`)

Wohlin's procedure repeats the snowballing on the newly included studies until no new study is found.
`snowballing_rodada.py` runs round N (default 2) with the same collection and filters as `snowballing.py`
(it imports that script and changes nothing in it):

```
python snowballing_rodada.py                 # round 2: seeds = round-1 candidates included at full text
python snowballing_rodada.py --rodada 3      # round 3, after round 2 has been screened
python snowballing_rodada.py --only-filter   # no network: reapply the steps to the cache
```

- **Seeds:** rows of `Final Analysis.xlsx` with `Snowballing` = `Y-(N-1)` included at full text. While the authors
  have not validated them, that is Claude's full-text decision (`API Claude (full text)` = `Y`); when the author
  decision is filled in, it prevails. Each seed is taken from OpenAlex by the `openalex_id` of its round.
- **Already examined:** besides the 6,273 records of the database search, every work collected in the previous rounds
  (candidates and records removed or excluded at any step) is removed, by OpenAlex id and by DOI / title + year.
- **Ids** continue the numbering (round 1 ended at `S00550`), so the new rows go into `Final Analysis.xlsx` with
  `Snowballing` = `Y-N` and are screened with `rodar_triagem_llm.py`, as in round 1.
- Output in `saida_rodada<N>/`, with the same files as `saida/` (the flow adds the links to works of earlier rounds).
