"""SPQ13 - Datasets used (260 estudos).
Script novo (graphics.py antigo intacto). Nao gera figura. Duas codificacoes de
categoria unica por estudo, a partir da resposta SPQ13:
- spq13_availability: Public only / Proprietary only / Public and proprietary /
  Own data publicly released / Not reported or unclear.
- spq13_origin: Real industrial or field operation / Laboratory test bench, prototype,
  or simulation / Public benchmarks only / Not reported or unclear (a study with any
  data from real operation is coded as real operation).
Regras (regex) + correcoes manuais apos leitura. Grava
7_graphics/coding/spq13_datasets_coding.csv e atualiza a matriz.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
import graphics_stq1 as g1
PUB = r"public|cwru|paderborn|\bpu\b|xjtu|\bims\b|nasa|pronostia|femto|mfpt|mimii|c-mapss|cmapss|\bseu\b|\bjnu\b|hust|uos\b|ottawa|\buoc\b|ucon|phm|mafaulda|comfaulda|openbldc|ieee dataport|idmt|ai4i|secom|\bcats\b|coco|ett|\bsmd\b|\bpsm\b|swat|wadi|metropt|kaggle|wind-tunnel dataset|itsc dataset|sun et al"
RELEASED = r"made public|released publicly|made publicly available|down-sampled data public|own dataset made public"
OWN = r"proprietary|own |self-|test bench|testbed|test rig|rig\b|bench|platform|experiment|lab|collected|prototype|recordings|field|plant|real|deployment|machining|data from|measured|campaign|wells|substation|pilot|dataset from prior|drive\b|inverter|compressor system|tests\b|\d+ h\b|samples\)|images\)|p12 dataset"
REAL = r"real-world|industrial dataset|real industrial|plant|field|deployment|company|machining shop|production line|wells|substation|metro|construction machines|telecom cabinets|operation at|oilfield|south china sea|wind-farm|real wind-turbine|industrial engines|industrial lathe case study|pilot line|real hvac|fleet|\d+ machines|monitoring history|on-site recordings|sifim|arol|real motor tests|real production-line|pv plant"
def availability(a):
    s=a.lower()
    if re.search(r"not clearly identified|^not specified", s): return "Not reported or unclear"
    rel=bool(re.search(RELEASED,s)); pub=bool(re.search(PUB,s)) and not re.search(r"abstract mentions 'publicly",s)
    own=bool(re.search(OWN,s))
    if rel and not pub: return "Own data publicly released"
    if rel and pub: return "Own data publicly released"
    if pub and own: return "Public and proprietary"
    if pub: return "Public only"
    if own: return "Proprietary only"
    return "Not reported or unclear"
def origin(a):
    s=a.lower()
    if re.search(REAL,s) and not re.search(r"^public: |^public datasets",s): return "Real industrial or field operation"
    if availability(a)=="Public only": return "Public benchmarks only"
    if availability(a)=="Not reported or unclear": return "Not reported or unclear"
    return "Laboratory test bench, prototype, or simulation"

# manual corrections after reading the answers
AV_OVERRIDE = {"martins2025edge": "Public only", "velasco2025interpretable": "Proprietary only"}
OR_OVERRIDE = {
    "safiullin2025investigation": "Laboratory test bench, prototype, or simulation",
    "arciniegas2025iot": "Laboratory test bench, prototype, or simulation",
    "araujo2025evaluating": "Laboratory test bench, prototype, or simulation",
    "mascolini2024varade": "Laboratory test bench, prototype, or simulation",
    "luo2026novel": "Real industrial or field operation",
    "lee2026rt": "Real industrial or field operation",
    "chen2025uav": "Real industrial or field operation",
    "luo2025multimodal": "Real industrial or field operation",
    "delafuente2025enhancing": "Real industrial or field operation",
}
def code(a, k):
    return AV_OVERRIDE.get(k) or availability(a), OR_OVERRIDE.get(k) or origin(a)

OUT = "7_graphics/coding/spq13_datasets_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[16] or "")
    return out


def run(base: Path) -> None:
    inc = g1.read_included(base)
    ans = answers(base)
    rows = []
    for _, s in inc.iterrows():
        k = s["bib_key"]; a = ans.get(k, ""); av, og = code(a, k)
        rows.append(dict(study_id=s["study_id"], bib_key=k, spq13_availability=av,
                         spq13_origin=og, spq13_answer=a))
    with open(base / OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for col in ["spq13_availability", "spq13_origin"]:
        for n, v in Counter(r[col] for r in rows).most_common():
            print(f"{n}: {v} ({100*v/len(rows):.1f}%)")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
