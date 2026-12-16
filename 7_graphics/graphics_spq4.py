# -*- coding: utf-8 -*-
"""
graphics_spq4.py - SPQ4 (algorithms and models)

Le a codificacao estudo a estudo em 7_graphics/coding/spq4_models_coding.csv,
confere que ela cobre exatamente os 260 estudos incluidos, gera a figura e
atualiza a matriz de codificacao (SPQ_Coding_Matrix.xlsx).

Regras de codificacao (SPQ4)
----------------------------
- Familia do modelo: UMA por estudo, a do modelo principal proposto ou
  implantado. Baselines de comparacao nao contam. Em benchmarks sem modelo
  proposto, conta o modelo implantado ou o melhor reportado.
- Hibridos CNN-LSTM/GRU -> recorrentes; autoencoders de qualquer tipo
  (LSTM-AE, VAE) -> autoencoders; ELM e redes rasas -> MLPs; ViT, MobileViT,
  atencao, grafos e Mamba -> Transformers, graph, and state-space; HMM, redes
  bayesianas, SNN, PINN+DRL e modelos automaticos sem tipo -> outros.
- Tarefa analitica: multirrotulo (classificacao supervisionada, deteccao de
  anomalia/novidade, RUL/desgaste/degradacao, outra).
- Aprendizado federado e TinyML nao sao familias de modelo (ver SPQ2/SPQ5/SPQ8).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd

import graphics_stq1 as g1
import coding_matrix as cm

FAMILIES = [  # (rotulo no CSV, rotulo no grafico, grupo)
    ("Convolutional neural networks", "CNNs", "Neural networks"),
    ("MLPs and shallow neural networks", "MLPs/shallow networks", "Neural networks"),
    ("Autoencoders", "Autoencoders", "Neural networks"),
    ("Recurrent and hybrid CNN-RNN networks", "Recurrent/CNN-RNN", "Neural networks"),
    ("Transformers, graph, and state-space models", "Transformers/graph/SSM", "Neural networks"),
    ("Classical machine learning", "Classical ML", "Classical machine learning"),
    ("Probabilistic, spiking, and other models", "Probabilistic/spiking/other", "Other"),
]
TASKS = ["Supervised fault or state classification", "Anomaly or novelty detection",
         "RUL, wear, or degradation estimation", "Other (forecasting)"]
GROUP_COLORS = {
    "Neural networks": g1.BASE_COLORS[0],
    "Classical machine learning": g1.BASE_COLORS[2],
    "Other": g1.BASE_COLORS[3],
}
CODING_REL = "7_graphics/coding/spq4_models_coding.csv"


def load(base: Path) -> pd.DataFrame:
    inc = g1.read_included(base)
    cod = pd.read_csv(base / CODING_REL, encoding="utf-8-sig", dtype=str)
    assert sorted(cod.bib_key) == sorted(inc.bib_key), "codificacao != 260 incluidos"
    assert set(cod.spq4_model_family) <= {f[0] for f in FAMILIES}
    tasks = cod.spq4_task.str.split(";").map(lambda l: [x.strip() for x in l])
    assert {t for l in tasks for t in l} <= set(TASKS)
    cod["tasks"] = tasks
    return cod


def plot(cod: pd.DataFrame, out: Path, stem: str):
    n = len(cod)
    counts = cod.spq4_model_family.value_counts().to_dict()
    items = sorted(FAMILIES, key=lambda f: counts.get(f[0], 0))
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    ax.barh([f[1] for f in items], [counts.get(f[0], 0) for f in items],
            color=[GROUP_COLORS[f[2]] for f in items], height=0.66,
            edgecolor="white", linewidth=1)
    for i, f in enumerate(items):
        v = counts.get(f[0], 0)
        ax.text(v + 1, i, f"{v} ({100 * v / n:.1f}%)", va="center",
                fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
    ax.set_xlim(0, max(counts.values()) * 1.3)
    g1._style(ax, f"Number of studies (n = {n}; one main model family per study)")
    ax.legend(handles=[Patch(color=v, label=k) for k, v in GROUP_COLORS.items()],
              loc="lower right", frameon=False, fontsize=g1.FONT_SIZE - 1)
    fig.tight_layout()
    g1._save(fig, out, stem)
    return counts


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq4"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cod = load(base)
    counts = plot(cod, out, "SPQ4_model_families_260")
    n = len(cod)
    for f in FAMILIES:
        v = counts.get(f[0], 0)
        print(f"  {f[1]}: {v} ({100 * v / n:.1f}%)")
    for t in TASKS:
        v = int(cod.tasks.map(lambda l: t in l).sum())
        print(f"  tarefa {t}: {v} ({100 * v / n:.1f}%)")

    import graphics_stq2 as g2
    d = cod.merge(g2.code_years(base)[["bib_key", "year"]], on="bib_key")
    d["period"] = pd.cut(d.year, [0, 2018, 2022, 2024, 2100],
                         labels=["<=2018", "2019-2022", "2023-2024", "2025-2026"])
    print(pd.crosstab(d.spq4_model_family, d.period, margins=True).to_string())
    cm.build(base)


if __name__ == "__main__":
    main()
