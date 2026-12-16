# -*- coding: utf-8 -*-
"""
graphics_spq11.py - SPQ11 (monitored signals), 260 estudos.

Script novo (graphics.py antigo intacto). Codifica a resposta SPQ11 de cada estudo
em modalidades de sinal (multirrotulo), grava 7_graphics/coding/spq11_signals_coding.csv,
gera a figura e atualiza a matriz (SPQ_Coding_Matrix.xlsx).

Regras: contam apenas sinais usados como entrada dos modelos. Trechos que dizem
que um sinal foi coletado mas nao usado ('not used', 'available', 'for future use',
'collected', 'mentioned', 'in the ... architecture', 'for labeling', 'converted to
images') sao removidos antes da codificacao. Cada barra da figura separa os estudos
que usaram a modalidade sozinha dos que a combinaram com outras.
"""
from __future__ import annotations

import argparse, csv, re
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import openpyxl

import graphics_stq1 as g1

CATS = [  # (rotulo CSV, rotulo grafico, regex)
    ("Vibration or inertial", "Vibration/inertial",
     r"vibra|acceler|\bimu\b|gyro|angular (rate|velocity)|inertial|tri-?axial"),
    ("Electrical", "Electrical (current, voltage, power)",
     r"(?<!eddy )current|(?<!sensor )(?<!related )voltage|\bpower\b|harmonic|(?<!piezo)(?<!tribo)electric|stator|smart meter|energy meter|power factor"),
    ("Temperature or humidity", "Temperature/humidity",
     r"temperat|humidity|thermocouple|dew-point"),
    ("Process and operational variables", "Process/operational variables",
     r"pressure|flow|speed|\brpm\b|torque|\bload\b|level|feed|can bus|telemetry|position|encoder|process|tool wear|operational data|running hours|control (signal|command)|weight on bit|barometer|motion error|velocity"),
    ("Acoustic", "Acoustic/acoustic emission", r"sound|acoustic|audio|microphone"),
    ("Images", "Images/video/thermography", r"image|video|vision|thermograph|thermal infrared|infrared"),
    ("Other physical signals", "Other (magnetic, force, gas, etc.)",
     r"magnetic|flux|force|triboelectric|displacement|eddy|dissolved gas|\bdga\b|partial discharge|particulate|\bvoc\b|\bco\b|methane|deformation|strain|maintenance logs"),
]
DROP = (r"[^,;()]*\b(not used|for future use|available|architecture|mentioned|collected|"
        r"for labell?ing|in related tests|converted to)\b[^,;()]*")
CODING_REL = "7_graphics/coding/spq11_signals_coding.csv"
C_ALONE, C_COMB = g1.BASE_COLORS[0], g1.BASE_COLORS[1]


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[14] or "")
    return out


def code(a: str) -> list[str]:
    s = re.sub(DROP, " ", a.lower())
    out = [c for c, _, p in CATS if re.search(p, s)]
    return out or ["Not specified"]


def plot(rows, out: Path, stem: str):
    n = len(rows)
    alone, comb = Counter(), Counter()
    for r in rows:
        c = [x for x in r["spq11_signals"].split("; ") if x != "Not specified"]
        for x in c:
            (alone if len(c) == 1 else comb)[x] += 1
    items = sorted(CATS, key=lambda c: alone[c[0]] + comb[c[0]])
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    y = range(len(items))
    a = [alone[c[0]] for c in items]; b = [comb[c[0]] for c in items]
    ax.barh(y, a, color=C_ALONE, height=0.66, edgecolor="white", linewidth=1)
    ax.barh(y, b, left=a, color=C_COMB, height=0.66, edgecolor="white", linewidth=1)
    for i, (u, v) in enumerate(zip(a, b)):
        t = u + v
        ax.text(t + 1.5, i, f"{t} ({100 * t / n:.1f}%)", va="center",
                fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
    ax.set_yticks(list(y)); ax.set_yticklabels([c[1] for c in items])
    ax.set_xlim(0, max(x + z for x, z in zip(a, b)) * 1.3)
    g1._style(ax, f"Number of studies (n = {n}; a study may use several signals)")
    ax.legend(handles=[Patch(color=C_ALONE, label="Used alone"),
                       Patch(color=C_COMB, label="Combined with other signals")],
              loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2,
              frameon=False, fontsize=g1.FONT_SIZE - 1)
    fig.tight_layout()
    g1._save(fig, out, stem)
    return alone, comb


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq11"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    inc = g1.read_included(base)
    ans = answers(base)
    rows = [dict(study_id=s["study_id"], bib_key=s["bib_key"],
                 spq11_signals="; ".join(code(ans.get(s["bib_key"], ""))),
                 spq11_n_modalities=str(len([x for x in code(ans.get(s["bib_key"], "")) if x != "Not specified"])),
                 spq11_answer=ans.get(s["bib_key"], "")) for _, s in inc.iterrows()]
    p = base / CODING_REL
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    alone, comb = plot(rows, out, "SPQ11_signals_260")
    n = len(rows)
    for c, _, _ in CATS:
        t = alone[c] + comb[c]
        print(f"  {c}: {t} ({100*t/n:.1f}%) sozinho {alone[c]}")
    print("  modalidades:", Counter(r["spq11_n_modalities"] for r in rows))
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    main()
