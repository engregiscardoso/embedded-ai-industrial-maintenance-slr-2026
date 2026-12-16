"""SPQ6 - Benefits of embedded/edge AI (260 estudos).
Script novo (graphics.py antigo intacto). Nao gera figura: apenas a codificacao
por estudo em 7_graphics/coding/spq6_benefits_coding.csv e atualiza a matriz.

Niveis de evidencia (multi-rotulo, nao exclusivos):
- Measured edge-cloud comparison: o estudo mede latencia, banda ou energia da
  borda contra uma linha de base em nuvem/servidor (lista verificada no texto completo).
- Latency / energy reported: valores medidos no dispositivo, na resposta SPQ6
  (planilha) ou no texto completo do PDF (snowballing; listas FT_LAT/FT_EN).
- Data reduction quantified: reducao de dados/banda dada em numero.
- Argued benefits: beneficios apenas declarados (texto da resposta SPQ6).
"""
import csv, re, sys
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
import graphics_stq1 as g1
CLOUD_CMP={'qiao2026lightweight','tran2026design','martins2025edge','delafuente2025enhancing','kim2025edge','garay2026multimodal','liang2019fog','li2025msdf','lin2026real','qiao2020tool','walani2025edge','oleslav2026edge','chen2025research','strantzalis2022operational','aasa2026physics','huang2024edge'}
FLAGS=[
("Latency or throughput reported on the device", r"\d\s?(ms|µs|us|ns)\b|\d\s?s (per|end)|\bfps\b|inferences/s|s/case|\d\s?s\b(?! ?\()|ms/sample"),
("Energy or power reported", r"\d\s?(mw|w|mj|µj|uj|ma|μj)\b|energy (saving|per)|less energy|% (lower|less) (node )?energy|energy by|energy \("),
("Data or bandwidth reduction quantified", r"\d\s?%[^;.]{0,40}(bandwidth|traffic|transmi|payload|data|uplink|network)|(bandwidth|traffic|payload|uplink|network usage)[^;.]{0,40}\d\s?%|60 s → 9 s"),
("Privacy or security argued", r"privac|secur|sensitive"),
("Offline operation or independence from connectivity argued", r"offline|without (the )?(cloud|internet|connectivity|continuous|stable|server)|connectivity|connection (is )?lost|no cloud|cloud dependen|internet dependen|satellite|no need for cloud|without sending"),
("Low cost argued", r"cost|afford|cheap|€|sme"),
]
def code(k,a):
    s=a.lower()
    out=[n for n,p in FLAGS if re.search(p,s)]
    if k in CLOUD_CMP: out=["Measured edge-cloud comparison"]+out
    return out

ARGUED=[
("Low latency or real-time operation", r"latenc|real-time|real time|fast|delay|response|online|instant|deterministic|\d\s?(ms|µs|us)\b"),
("Reduced data transmission or bandwidth", r"bandwidth|transmi|traffic|data sent|upload|network load|communication|payload|uplink|data stream|streaming|network usage|network cost"),
("Energy or power efficiency", r"energy|power|\d\s?(mw|w|mj|µj)\b"),
("Privacy or security", r"privac|secur|sensitive"),
("Offline operation or autonomy", FLAGS[4][1]+r"|no pc|without a pc|standalone|inside the (drive|controller|control)|no server"),
("Low cost", r"cost|afford|cheap|€|\bsme"),
]
def benefits(a):
    s=a.lower(); return [n for n,p in ARGUED if re.search(p,s)]

# Snowballing studies whose full text reports on-device latency/energy values
FT_LAT = ['aasa2026physics', 'abbasi2021outliernets', 'alhusaini2025ai', 'alhusaini2025hybrid', 'an2023edge', 'antonini2022tiny', 'antonini2022tinyml', 'arciniegas2025iot', 'arivazhagi2026pidl', 'ayadi2025leveraging', 'bao2026adaptive', 'bolat2025decentralized', 'brigadoi2026tinyml', 'carvalho2026edge', 'chen2022noise', 'chen2024application', 'chen2026ltfanet', 'ciobotaru2025explainable', 'cong2024real', 'dagostino2024scalable', 'delasmorenas2025streamlined', 'dsa2025wireless', 'fei2026lightweight', 'fu2023edgecog', 'fukuda2026proposal', 'gao2025edge', 'garciarodriguez2025detection', 'hadjirahim2026benchmark', 'han2024mkd', 'han2026fedakd', 'hnatushenko2026real', 'hou2011induction', 'hou2012novel', 'hou2022machine', 'hu2026multilevel', 'huang2025mobikanvit', 'jiao2025lightweight', 'jorge2026multi', 'jumaa2025deep', 'kayan2025real', 'kim2024voltage', 'knap2023boosted', 'knap2026edge', 'knoll2026predicting', 'kothandaramaiah2026edge', 'kozovsky2024pmsm', 'kuang2025design', 'lee2024frfconv', 'lee2025hybrid', 'li2020edge', 'li2026directhf', 'li2026segmn', 'lin2026anomaly', 'lin2026real', 'liu2021automatically', 'lu2023compressed', 'lu2025unknown', 'lu2026tinylsn', 'luo2026novel', 'ma2025real', 'mascolini2026varade', 'matoscarvalho2026embedded', 'nguyen2025efficient', 'oleslav2026edge', 'perminov2020fault', 'pham2020deep', 'pietrzak2024low', 'prasetio2024sound', 'pryma2026deployment', 'qian2025real', 'reyesmartinez2026edge', 'rokohl2026design', 'sewioo2026assembly', 'shim2024fault', 'shukla2026real', 'silvajuarez2026fpga', 'smaali2026secure', 'strantzalis2022operational', 'syu2023one', 'tan2026array', 'timmer2026low', 'uselis2025signal', 'uselis2026reducing', 'vondaniken2024tiny', 'wang2023structurally', 'wang2025sample', 'wkoodtalang2026real', 'xie2023online', 'xu2026cpunpu', 'yang2026kd', 'zhan2026edge', 'zheng2026ewc', 'zhou2026robust', 'zhu2025embedded', 'zhu2026efficient', 'zhu2026energy', 'zhu2026selfpowered']
FT_EN = ['aasa2026physics', 'an2023edge', 'antonini2023adaptable', 'aziz2026iot', 'bazan2022embedded', 'bolat2025decentralized', 'bose2019adepos', 'chen2023lopdm', 'chen2023self', 'dsa2025wireless', 'fei2026lightweight', 'gao2025edge', 'hou2011induction', 'hou2012novel', 'hou2022machine', 'jumaa2025deep', 'kayan2025real', 'knap2026edge', 'kuang2025design', 'li2026segmn', 'liang2023multiplier', 'liang2024one', 'lin2026anomaly', 'linaresbarranco2025chiller', 'loukatos2023device', 'lu2026tinylsn', 'luo2026novel', 'ma2025real', 'markiewicz2019predictive', 'martinezrau2024tinyml', 'martinezrau2025device', 'neuzil2013distributed', 'oleslav2026edge', 'park2018lired', 'perminov2020fault', 'pryma2026deployment', 'ren2024lightweight', 'rokohl2026design', 'shim2022unsupervised', 'shukla2026real', 'smaali2026secure', 'tan2026array', 'timmer2026low', 'uselis2025signal', 'uselis2026reducing', 'vondaniken2024tiny', 'walani2025edge', 'wu2024iot', 'wu2026ldemf', 'xu2026cpunpu', 'zamudioramirez2020smart', 'zhu2026efficient', 'zhu2026energy', 'zhu2026selfpowered']
# Energy/power metrics listed only in the SPQ10 answer (audit against SPQ10, so that
# SPQ6 and SPQ10 report the same set of studies with energy or power figures)
EXTRA_EN = ['li2025fl', 'prakash2025hybrid', 'bengherbia2024design', 'liang2019fog', 'mostafavi2021novel',
            'liao2023bearingpga', 'arciniegas2025iot', 'mp2023nn', 'arivazhagi2026pidl', 'hnatushenko2026real',
            'mehrabi2024real', 'mascolini2024varade', 'savu2026low', 'mascolini2026varade', 'fu2023edgecog',
            'hadjirahim2026benchmark']
OUT = "7_graphics/coding/spq6_benefits_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[9] or "")
    return out


def run(base: Path) -> None:
    inc = g1.read_included(base)
    ans = answers(base)
    rows = []
    for _, s in inc.iterrows():
        k = s["bib_key"]; a = ans.get(k, ""); t = a.lower()
        b = benefits(a)
        rows.append(dict(
            study_id=s["study_id"], bib_key=k,
            spq6_edge_cloud_comparison="Y" if k in CLOUD_CMP else "N",
            spq6_latency_reported="Y" if re.search(FLAGS[0][1], t) or k in FT_LAT else "N",
            spq6_energy_reported="Y" if re.search(FLAGS[1][1], t) or k in FT_EN or k in EXTRA_EN else "N",
            spq6_data_reduction_quantified="Y" if re.search(FLAGS[2][1], t) else "N",
            spq6_argued_benefits="; ".join(b) if b else "Not reported",
            spq6_answer=a))
    p = base / OUT
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    n = len(rows)
    for c in ["spq6_edge_cloud_comparison", "spq6_latency_reported", "spq6_energy_reported", "spq6_data_reduction_quantified"]:
        print(c, sum(r[c] == "Y" for r in rows), "/", n)
    from collections import Counter
    print(Counter(x for r in rows for x in r["spq6_argued_benefits"].split("; ")))
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
