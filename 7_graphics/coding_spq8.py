"""SPQ8 - Continuous learning (260 estudos).
Script novo (graphics.py antigo intacto). Nao gera figura. Cada estudo recebe uma
unica categoria, pela evidencia mais forte de atualizacao do modelo apos a
implantacao, separada do local de treinamento (SPQ2). Listas definidas pela leitura
das respostas SPQ8 e, no snowballing, conferidas no texto completo; os demais
estudos (NA / Not reported) ficam como 'Not addressed or not reported'.
Grava 7_graphics/coding/spq8_continuous_learning_coding.csv e atualiza a matriz.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
import graphics_stq1 as g1

EVAL_EDGE = ["sanchez2026framework","safiullin2025investigation","puertosantana2022asymmetric","Becker_2022","lu2025unknown","zheng2026ewc","mehrabi2024real","zhu2025black","zhu2024cloud","wang2024edge"]
ONDEV = ["mostafavi2021novel","antonini2023adaptable","antonini2022tinyml","failing2023tool","kodric2025development","linaresbarranco2025chiller","bose2019adepos","han2026fedakd","li2025fl","li2020edge"]
CLOUD = ["liang2019fog","delasmorenas2025streamlined","antonini2022tiny","xu2026multimodal","smaali2026secure"]
PRE = ["badour2026calibrated","gao2025edge","arciniegas2025iot","aasa2026physics","liu2021automatically","hu2024fast","jiao2025lightweight","li2026directhf","yang2026kd","garay2026multimodal","ren2022lm"]
PROPOSED = ["qiao2026lightweight","wang2026cryoformer","keshavarz2025containerized","venkateswarlu2025hybrid","fahmy2026predictive","huang2021digital","qiao2020tool","Ringler_2023","luo2025multimodal","lin2026anomaly","shim2024fault","luo2026novel","delafuente2025enhancing","burresi2019machine","bonci2024echo","prakash2025hybrid"]
FUTURE = ["rajasekar2026smart","hakam2026edge","kim2025edge","martins2025edge","senthilkumar2025ai","barbadekar2025optimized","velasco2025interpretable","tran2026secure","Zhao_2024_I2MTC","lazzaro2024edgepd","Bertocco_2022","elboughardini2026effective","congzhong2025research","li2025msdf","chen2023lopdm","hnatushenko2026real","alhusaini2025ai","lin2026real","kayan2025real","lee2024frfconv","jumaa2025deep","zhu2026efficient","wu2026physical","aziz2026iot","lu2026tinylsn","knoll2026predicting","jorge2026multi","hadjirahim2026benchmark","chillab2026efficient","alhusaini2025hybrid","dagostino2024optimizing","carvalho2026edge","lu2026novel"]

CATS = [
    ("Edge updating implemented and evaluated", EVAL_EDGE),
    ("On-device training implemented, adaptation not evaluated", ONDEV),
    ("Cloud or fog retraining with redeployment implemented", CLOUD),
    ("Pre-deployment adaptation only", PRE),
    ("Proposed at architecture level", PROPOSED),
    ("Future work only", FUTURE),
]
NONE = "Not addressed or not reported"
OUT = "7_graphics/coding/spq8_continuous_learning_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[11] or "")
    return out


def category(k: str) -> str:
    for name, keys in CATS:
        if k in keys:
            return name
    return NONE


def run(base: Path) -> None:
    inc = g1.read_included(base)
    ans = answers(base)
    rows = [dict(study_id=s["study_id"], bib_key=s["bib_key"],
                 spq8_category=category(s["bib_key"]), spq8_answer=ans.get(s["bib_key"], ""))
            for _, s in inc.iterrows()]
    with open(base / OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for n, v in Counter(r["spq8_category"] for r in rows).most_common():
        print(f"{n}: {v} ({100*v/len(rows):.1f}%)")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
