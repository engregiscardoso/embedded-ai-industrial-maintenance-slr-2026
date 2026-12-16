# -*- coding: utf-8 -*-
"""
graphics_spq3.py - SPQ3 (frameworks and development tools)

Le a codificacao estudo a estudo em 7_graphics/coding/spq3_tools_coding.csv,
confere que ela cobre exatamente os 260 estudos incluidos, gera a figura e
atualiza a matriz de codificacao (SPQ_Coding_Matrix.xlsx, ver coding_matrix.py).

Regras de codificacao (SPQ3)
----------------------------
- Multirrotulo: conta cada familia de ferramenta usada no desenvolvimento,
  treino, conversao/implantacao ou projeto de hardware do modelo.
- NAO conta: ferramentas citadas so em trabalhos relacionados ou como trabalho
  futuro; infraestrutura sem papel no modelo (MQTT, bancos de dados, dashboards,
  Docker/Kubernetes); "Python" sem biblioteca de ML nomeada.
- Os estudos do snowballing foram conferidos no texto completo (PDF); as
  ferramentas acrescentadas assim estao marcadas em spq3_evidence.
- "Not reported" = nenhum framework ou ferramenta de ML nomeado.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd

import graphics_stq1 as g1
import coding_matrix as cm

NR = "Not reported"
CATEGORIES = [  # (rotulo no CSV, rotulo no grafico, etapa)
    ("TensorFlow/Keras", "TensorFlow/Keras", "Development and training"),
    ("PyTorch", "PyTorch", "Development and training"),
    ("scikit-learn/boosting libraries", "scikit-learn/XGBoost/LightGBM", "Development and training"),
    ("MATLAB/LabVIEW", "MATLAB/LabVIEW", "Development and training"),
    ("TensorFlow Lite/LiteRT", "TensorFlow Lite/LiteRT", "Conversion and deployment"),
    ("ONNX/TensorRT/OpenVINO/RKNN", "ONNX/TensorRT/OpenVINO/RKNN", "Conversion and deployment"),
    ("STM32Cube.AI and other MCU vendor tools", "STM32Cube.AI/MCU vendor tools", "Conversion and deployment"),
    ("Lightweight C/MicroPython libraries", "Light C/MicroPython libraries", "Conversion and deployment"),
    ("Edge Impulse", "Edge Impulse", "Conversion and deployment"),
    ("FPGA design tools (Vivado, Vitis, HLS, HDL)", "FPGA tools (Vivado/Vitis/HLS/HDL)", "Hardware design"),
    (NR, "No tool reported", NR),
]
STAGE_COLORS = {
    "Development and training": g1.BASE_COLORS[0],
    "Conversion and deployment": g1.BASE_COLORS[1],
    "Hardware design": g1.BASE_COLORS[2],
    NR: g1.BASE_COLORS[6],
}
CODING_REL = "7_graphics/coding/spq3_tools_coding.csv"


def load(base: Path) -> pd.DataFrame:
    inc = g1.read_included(base)
    cod = pd.read_csv(base / CODING_REL, encoding="utf-8-sig", dtype=str)
    assert sorted(cod.bib_key) == sorted(inc.bib_key), "codificacao != 260 incluidos"
    cats = cod.spq3_tool_categories.str.split(";").map(lambda l: [x.strip() for x in l])
    bad = {c for l in cats for c in l} - {c[0] for c in CATEGORIES}
    assert not bad, f"categorias desconhecidas: {bad}"
    cod["cats"] = cats
    return cod


def plot(cod: pd.DataFrame, out: Path, stem: str):
    n = len(cod)
    counts = {c[0]: int(cod.cats.map(lambda l: c[0] in l).sum()) for c in CATEGORIES}
    tools = sorted([c for c in CATEGORIES if c[0] != NR], key=lambda c: counts[c[0]])
    items = [c for c in CATEGORIES if c[0] == NR] + tools      # "nao reportado" embaixo
    fig, ax = plt.subplots(figsize=(7.2, 5.0))
    ax.barh([c[1] for c in items], [counts[c[0]] for c in items],
            color=[STAGE_COLORS[c[2]] for c in items], height=0.66,
            edgecolor="white", linewidth=1)
    for i, c in enumerate(items):
        v = counts[c[0]]
        ax.text(v + 0.8, i, f"{v} ({100 * v / n:.1f}%)", va="center",
                fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
    ax.set_xlim(0, max(counts.values()) * 1.32)
    g1._style(ax, f"Number of studies (n = {n}; a study may report several tools)")
    fig.legend(handles=[Patch(color=v, label=k) for k, v in STAGE_COLORS.items() if k != NR],
               loc="lower center", ncol=3, frameon=False, fontsize=g1.FONT_SIZE - 2,
               columnspacing=1.0, handlelength=1.4)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    g1._save(fig, out, stem)
    return counts


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq3"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cod = load(base)
    counts = plot(cod, out, "SPQ3_frameworks_tools_260")
    n = len(cod)
    rep = cod.cats.map(lambda l: NR not in l)
    print(f"Estudos: {n} | com ferramenta: {rep.sum()} ({100 * rep.mean():.1f}%) | "
          f">1 categoria: {(cod.cats.map(len) > 1).sum()}")
    for c in CATEGORIES:
        print(f"  {c[1]}: {counts[c[0]]} ({100 * counts[c[0]] / n:.1f}%)")
    for st in STAGE_COLORS:
        members = [c[0] for c in CATEGORIES if c[2] == st]
        k = int(cod.cats.map(lambda l: any(m in l for m in members)).sum())
        print(f"  etapa {st}: {k} ({100 * k / n:.1f}%)")
    print("  evidencia:", cod.spq3_evidence.value_counts().to_dict())

    # tendencia TensorFlow x PyTorch e relacao com o hardware (SPQ1)
    import graphics_stq2 as g2
    yrs = g2.code_years(base)[["bib_key", "year"]]
    d = cod.merge(yrs, on="bib_key")
    for lo, hi in [(0, 2022), (2023, 2024), (2025, 2026)]:
        s = d[(d.year >= lo) & (d.year <= hi)]
        tf = s.cats.map(lambda l: "TensorFlow/Keras" in l).sum()
        pt = s.cats.map(lambda l: "PyTorch" in l).sum()
        print(f"  {lo}-{hi}: n={len(s)} TF/Keras={tf} PyTorch={pt}")
    hw = pd.read_csv(base / "7_graphics/coding/spq1_hardware_coding.csv", encoding="utf-8-sig", dtype=str)
    d = cod.merge(hw[["bib_key", "spq1_hardware_categories"]], on="bib_key")
    groups = {"MCU": ["STM32", "ESP32", "Other MCUs"], "Jetson": ["NVIDIA Jetson"],
              "FPGA": ["FPGA"], "RPi": ["Raspberry Pi"]}
    for g, keys in groups.items():
        s = d[d.spq1_hardware_categories.map(lambda x: any(k in x for k in keys))]
        tops = s.cats.explode().value_counts().head(5).to_dict()
        print(f"  hardware {g} (n={len(s)}): {tops}")

    cm.build(base)


if __name__ == "__main__":
    main()
