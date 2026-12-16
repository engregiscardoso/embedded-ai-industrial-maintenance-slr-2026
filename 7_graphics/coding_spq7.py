"""SPQ7 - Technical challenges (260 estudos).
Script novo (graphics.py antigo intacto). Nao gera figura: codifica a resposta
SPQ7 de cada estudo em categorias multi-rotulo (expressoes regulares abaixo,
revisadas manualmente por amostragem) e grava
7_graphics/coding/spq7_challenges_coding.csv; depois atualiza a matriz.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
import graphics_stq1 as g1
CATS=[
("Hardware resource constraints", r"memory|\bram\b|sram|flash|storage|compute|computation|computational|processing (power|capabilit|resource)|resource|constrained|limited (hardware|device|mcu|microcontroller|processing|capacit)|too (heavy|large|slow)|heavy|footprint|cpu|gpu|logic|dsp|lut|fpga resource|parameter|gflop|flop|model complexity|computational complexity|computational intensity|cost(ly)? (of|to) (run|deploy|comput)|power|energy|battery|harvest|thermal|heat|precision|fixed-point|floating|quantiz|overflow|numeric|computationally costly|costly preprocessing|hard to (port|deploy)|too high for|(don.t|do not|cannot) fit|inference time|too costly for|costly for|cost growing|special hardware|on hardware|in hardware|hardware (capacity|advantage|instruction)|bit-count|accelerator limited|timesteps|data amplification|slow and costly|instruction"),
("Accuracy-efficiency trade-off", r"trade-?off|balanc|accuracy (loss|drop|degrad)|loss of accuracy|accuracy vs|accuracy and (latency|efficien|size|cost)|vs\.? (latency|efficien|accuracy)|without (sacrific|losing|compromis)|hurts accuracy|information loss"),
("Real-time and latency requirements", r"real[- ]?time|most methods are offline|latenc|deadline|response time|timing|throughput|high-?(speed|frequency|rate) (data|sampling|signal|acquisition)|sampling rate|online"),
("Robustness to noise and operating conditions", r"noise|noisy|interference|(?<!cloud )\bload|\bspeed|operating (condition|regime|mode|point)|variab|non-?stationar|drift|transient|environment(al)? (noise|condition|factor|effect|variation|change)|environmental|operating state|temperature|humidity|domain shift|generaliz|robust|harsh|vibration from|disturbance|new machine|time-varying|device differences|individual device|false diagnos|scale-varying|only detect trained"),
("Similar or combined fault signatures", r"overlap|similar (fault|pattern|signature|class)|confus|combined fault|multiple (combined )?fault|simultaneous fault|incipient|early[- ]stage|subtle|similar|distinguish|compound|complicate fault|complex anomal|complex,? time-varying"),
("Data scarcity, labelling and imbalance", r"label|imbalanc|scarc|lack of (fault|labell?ed|data|failure|run)|limited (data|fault|failure|training data|dataset)|few (fault|failure|samples)|small dataset|does not cover|run-to-failure|rare|non-?iid|data (quality|availability|collection)|small dataset|little abnormal|hard to obtain|faulty data"),
("Communication and connectivity", r"connectiv|bandwidth|network (load|latency|delay|jitter|bandwidth|traffic|outage|condition|connect|availab|reliab|cost)|poor network|unstable network|communicat|transmi|lora|lpwan|wireless|packet|uplink|internet|offline operation|remote site|cloud (delay|dependen|latency)|protocol"),
("Integration, deployment and lifecycle", r"integrat|legacy|interoperab|deploy(ment)? (pipeline|complexity|effort|toolchain)|toolchain|compil|portab|heterogene|orchestrat|update|maintain(ab)|lifecycle|scalab|plc|scada|retrofit|operator|redeploy|deploying deep models in real|systematic deployment|slow deployment|interpretab|explainab|trust|security|cyber|privacy|certif|safety"),
("Sensing and physical installation", r"sensor (placement|mount|position|sensitiv|quality|cost|limit|fault|malfunction)|low-cost (mems )?sensor|mems|placement|mounting|installation|synchroniz|calibrat|aliasing|sensor (failure|fault|malfunction|drift|placement|mount|read|quality|cost|accuracy|limit|remount|position)|accurate sensor|cross-sensor|invasive|inaccessible|multi-sensor|low-cost (mems )?sensor|remount|signal acquisition|\badc"),
("Limited validation scope", r"single (machine|motor|testbed|test bench|dataset|site|company|domain|bearing|pump)|controlled|laboratory|lab |lab-|simulat|synthetic|induced fault|artificial fault|broader validation|limited validation|short (period|duration|evaluation)|field (validation|test|data) (is |are )?(lack|need|missing|limited)|not validated|only tested"),
]
def code(a):
    s=a.lower()
    if s.strip() in ('', 'na', 'n/a', 'not reported'): return ['Not reported']
    out=[n for n,p in CATS if re.search(p,s)]
    return out or ['Other']

OUT = "7_graphics/coding/spq7_challenges_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[10] or "")
    return out


def run(base: Path) -> None:
    inc = g1.read_included(base)
    ans = answers(base)
    rows = []
    for _, s in inc.iterrows():
        k = s["bib_key"]; a = ans.get(k, "")
        rows.append(dict(study_id=s["study_id"], bib_key=k,
                         spq7_challenges="; ".join(code(a)), spq7_answer=a))
    p = base / OUT
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    c = Counter(x for r in rows for x in r["spq7_challenges"].split("; "))
    for n, v in c.most_common():
        print(f"{n}: {v} ({100*v/len(rows):.1f}%)")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
