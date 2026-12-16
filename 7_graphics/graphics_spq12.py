# -*- coding: utf-8 -*-
"""
graphics_spq12.py - SPQ12 (types of equipment), 260 estudos.

Script novo (graphics.py antigo intacto). Cada estudo recebe UMA categoria: o ativo
principal em que os experimentos foram feitos (nao o ativo-alvo citado so como
motivacao). Regras ordenadas (a primeira que casa vale) + correcoes manuais (OVERRIDE)
apos leitura das respostas. Grava 7_graphics/coding/spq12_equipment_coding.csv,
gera a figura e atualiza a matriz.
"""
from __future__ import annotations

import argparse, csv, re
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import openpyxl

import graphics_stq1 as g1
# ordered rules on the answer (first match wins); single category per study
RULES=[
("Not specified", r"^(na|not reported\.?)$|^generic industrial machinery|^industrial equipment in a real plant"),
("Vehicles and mobile machinery", r"vehicle|truck|forklift|\btrains?\b|metro|\bagv\b|\batv\b|automotive|car\b|engine of|mobile machinery|construction machinery|excavator|tractor|aircraft|uav|drone|ship|marine|railway|locomotive|crane"),
("Power electronics and drives", r"inverter|converter|power supply|power supplies|igbt|power switch|rectifier|dc-link|mosfet|power module"),
("Rolling bearings", r"^(rolling|roller|rotating components – rolling|rolling-element|rolling element|motor bearings|induction motor bearings|pmsm bearings|bearings?\b|rotating machinery bearings|rotating machinery \(motor bearings|wind turbine bearings|bearings and)"),
("Machine tools, robots, and production equipment", r"cnc|lathe|milling|machining|cutting tool|cutter|tool wear|drill|machine tool|grinder|press|robot|manipulator|reducer|3d print|printer|additive|textile|quilting|injection|welding|conveyor|packaging|production line|assembly|spindle|hobbing|sorting|extru|stamping|semiconductor|wafer|ball screw|servo"),
("Electric motors and generators", r"motor|pmsm|bldc|generator|stator|rotor bar|alternator"),
("Pumps, compressors, fans, valves, and HVAC", r"pump|compressor|fan\b|fans\b|valve|hvac|chiller|cooling|refrigerat|air production|cryo|blower|hydraulic"),
("Gearboxes and other rotating machinery", r"gear|rotating|rotary|rotor|shaft|turbine|spindle|vibration platform|vibrating machine|disc|test rig|rig\b|reducer"),
("Energy and process infrastructure", r"transformer|wind turbine|photovoltaic|pv\b|pipeline|oil|gas|substation|insulator|power equipment|power grid|cable|wire rope|hoist|cabinet|boiler|heat exchang|petrochem|process|tank|water|plant|nuclear|solar|battery|bridge|structur"),
]
def code(a):
    s=a.lower().strip()
    for n,p in RULES:
        if re.search(p,s): return n
    return "Other equipment"

# manual corrections after reading the answers (main asset of the experiments)
OVERRIDE={
 "akhtari2019intelligent":"Electric motors and generators","yang2026kd":"Electric motors and generators",
 "chen2021embedded":"Rolling bearings","huang2023ffkd":"Rolling bearings","puertosantana2022asymmetric":"Rolling bearings",
 "arciniegas2025iot":"Rolling bearings",
 "huang2024edge":"Gearboxes and other rotating machinery","chen2024application":"Gearboxes and other rotating machinery",
 "tan2026array":"Gearboxes and other rotating machinery","garay2026multimodal":"Gearboxes and other rotating machinery",
 "shubita2023fault":"Gearboxes and other rotating machinery","luo2026novel":"Gearboxes and other rotating machinery",
 "li2025fl":"Gearboxes and other rotating machinery","Mian_2023":"Gearboxes and other rotating machinery",
 "wang2026cryoformer":"Pumps, compressors, fans, valves, and HVAC","vashishth2025device":"Pumps, compressors, fans, valves, and HVAC",
 "Ringler_2023":"Pumps, compressors, fans, valves, and HVAC","lee2026rt":"Pumps, compressors, fans, valves, and HVAC",
 "ciobotaru2025explainable":"Pumps, compressors, fans, valves, and HVAC","kim2024unsupervised":"Pumps, compressors, fans, valves, and HVAC",
 "burresi2019machine":"Pumps, compressors, fans, valves, and HVAC","dsa2025wireless":"Pumps, compressors, fans, valves, and HVAC",
 "delasmorenas2022predictive":"Electric motors and generators","delasmorenas2023edge":"Electric motors and generators",
 "li2025physics":"Electric motors and generators","Zhou_2024":"Electric motors and generators",
 "mayaluri2025computational":"Electric motors and generators","rajasekar2026smart":"Electric motors and generators",
 "hnatushenko2026real":"Energy and process infrastructure","lin2026real":"Energy and process infrastructure",
 "lu2026tinylsn":"Energy and process infrastructure","ji2026explainable":"Energy and process infrastructure",
 "jebari2025vision":"Energy and process infrastructure","vondaniken2024tiny":"Energy and process infrastructure",
 "zhu2026edge":"Energy and process infrastructure","chen2025uav":"Energy and process infrastructure",
 "xu2026research":"Vehicles and mobile machinery","sewioo2026assembly":"Vehicles and mobile machinery",
 "huang2026lmsconvnet":"Other equipment","dagostino2024scalable":"Not specified",
}
_code=code
def code(a, k=None):
    return OVERRIDE.get(k) or _code(a)

LABELS = {  # rotulo CSV -> (rotulo grafico, grupo)
    "Rolling bearings": ("Rolling bearings", "Rotating and electromechanical"),
    "Electric motors and generators": ("Electric motors/generators", "Rotating and electromechanical"),
    "Gearboxes and other rotating machinery": ("Gearboxes/other rotating", "Rotating and electromechanical"),
    "Pumps, compressors, fans, valves, and HVAC": ("Pumps/compressors/fans/HVAC", "Rotating and electromechanical"),
    "Machine tools, robots, and production equipment": ("Machine tools/robots/production", "Manufacturing"),
    "Energy and process infrastructure": ("Energy/process infrastructure", "Energy, power, and mobility"),
    "Power electronics and drives": ("Power electronics/drives", "Energy, power, and mobility"),
    "Vehicles and mobile machinery": ("Vehicles/mobile machinery", "Energy, power, and mobility"),
    "Other equipment": ("Other/not specified", "Other"),
    "Not specified": ("Other/not specified", "Other"),
}
GROUP_COLORS = {"Rotating and electromechanical": g1.BASE_COLORS[0], "Manufacturing": g1.BASE_COLORS[2],
                "Energy, power, and mobility": g1.BASE_COLORS[3], "Other": g1.BASE_COLORS[5]}
CODING_REL = "7_graphics/coding/spq12_equipment_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[15] or "")
    return out


def plot(rows, out: Path, stem: str):
    n = len(rows)
    cnt = Counter(LABELS[r["spq12_equipment"]][0] for r in rows)
    grp = {v[0]: v[1] for v in LABELS.values()}
    items = sorted(cnt, key=lambda x: (x == "Other/not specified", -cnt[x]), reverse=True)
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.barh(items, [cnt[x] for x in items], color=[GROUP_COLORS[grp[x]] for x in items],
            height=0.66, edgecolor="white", linewidth=1)
    for i, x in enumerate(items):
        ax.text(cnt[x] + 1, i, f"{cnt[x]} ({100 * cnt[x] / n:.1f}%)", va="center",
                fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
    ax.set_xlim(0, max(cnt.values()) * 1.3)
    g1._style(ax, f"Number of studies (n = {n}; one main asset per study)")
    ax.legend(handles=[Patch(color=v, label=k) for k, v in GROUP_COLORS.items() if k != "Other"],
              loc="upper center", bbox_to_anchor=(0.4, -0.2), ncol=3, frameon=False,
              fontsize=g1.FONT_SIZE - 2)
    fig.tight_layout()
    g1._save(fig, out, stem)
    return cnt


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq12"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    inc = g1.read_included(base)
    ans = answers(base)
    rows = [dict(study_id=s["study_id"], bib_key=s["bib_key"],
                 spq12_equipment=code(ans.get(s["bib_key"], ""), s["bib_key"]),
                 spq12_answer=ans.get(s["bib_key"], "")) for _, s in inc.iterrows()]
    with open(base / CODING_REL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for k, v in Counter(r["spq12_equipment"] for r in rows).most_common():
        print(f"  {k}: {v} ({100 * v / len(rows):.1f}%)")
    plot(rows, out, "SPQ12_equipment_260")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    main()
