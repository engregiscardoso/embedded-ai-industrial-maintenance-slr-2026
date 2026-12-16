"""SPQ9 - Dataset challenges (260 estudos).
Script novo (graphics.py antigo intacto). Nao gera figura: codifica a resposta SPQ9
em categorias multi-rotulo (expressoes regulares abaixo, revisadas por amostragem),
grava 7_graphics/coding/spq9_dataset_challenges_coding.csv e atualiza a matriz.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
import graphics_stq1 as g1
CATS=[
("Scarcity of data or fault samples", r"scarc|few (positive|fault|failure|labell?ed|samples|data|abnormal)|small (data|dataset|sample|holdout|number)|limited (data|training|number|fault|failure|sample|amount|dataset|coverage)|lack of (data|fault|failure|real|labell?ed|run-to-failure)|rare|insufficient (data|sample)|data (scarcity|availability|shortage)|run-to-failure|hard to obtain|difficult to (obtain|collect|acquire)|costly to (obtain|collect)|not enough|only normal|few failure|limited availability|unavailab|disassembly|small-sample|little (fault|abnormal|data)|\d[\d,]* samples\b|augment|synthetic|generated|\bfew\b|insufficient|difficulty obtaining|no public|unpublished|only 192|small balanced|need for substantial|only normal|trained only on normal"),
("Laboratory, induced, or single-source data", r"laborator|\blab\b|lab-|test ?bench|testbed|induced|seeded|artificial(ly)? (fault|damage|induced)|simulat|controlled|injected|single (machine|motor|fan|pump|bearing|testbed|source|site|dataset|failure mode|session|asset)|one (machine|motor|fan|failure mode|dataset|site)|only one|benchmark|cwru|public dataset|existing datasets|real-world scenarios differ|field (data|samples)|independent post-deployment|public data|specific conditions"),
("Labelling", r"label|annotat|ground truth|expert (inspection|knowledge)|logbook|failure log|maintenance (log|record)|supervis"),
("Class imbalance", r"imbalanc|unbalanc|minority|balanced classes|skew"),
("Noise, missing values, and data quality", r"nois|interference|snr|missing|outlier|quality|corrupt|artifact|disturb|anomalous readings|uninformative|redundan|inconsisten|synchroniz|packet loss|data loss|errors? in (the )?data|distort|nonlinearit|anomalous input|flaws|calibrat|masked|leakage|air-cut|temporal dependence|fusion"),
("Operating-condition variability, drift, and domain shift", r"variab|varying|changing|speed|load|working condition|operating (condition|regime|mode|state)|drift|non-?stationar|shift|seasonal|aging|ageing|generaliz|transfer|cross-|different (machine|motor|bearing|sensor|domain|condition|sampling)|heterogene|domain|wear|magnitudes and distributions|needs model fine-tuning"),
("Hardware-imposed data limits", r"downsampl|sampling (rate|frequency|window)|window must|fit (the|in)|memory|ram\b|storage|node's limits|short window|very short|truncat|resolution|bandwidth|buffer|data volume|large raw data"),
("Privacy and data sharing", r"privac|confidential|shar(e|ing)|silo|proprietary|ownership|sovereign|sensitive|release restriction"),
]
def code(a):
    s=a.lower().strip()
    if s in ('','na','n/a','not reported.','not reported','none'): return ['Not reported']
    out=[n for n,p in CATS if re.search(p,s)]
    return out or ['Other']

OUT = "7_graphics/coding/spq9_dataset_challenges_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[12] or "")
    return out


def run(base: Path) -> None:
    inc = g1.read_included(base)
    ans = answers(base)
    rows = [dict(study_id=s["study_id"], bib_key=s["bib_key"],
                 spq9_challenges="; ".join(code(ans.get(s["bib_key"], ""))),
                 spq9_answer=ans.get(s["bib_key"], "")) for _, s in inc.iterrows()]
    with open(base / OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for n, v in Counter(x for r in rows for x in r["spq9_challenges"].split("; ")).most_common():
        print(f"{n}: {v} ({100*v/len(rows):.1f}%)")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
