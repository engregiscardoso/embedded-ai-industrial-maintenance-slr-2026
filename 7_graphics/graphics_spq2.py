# -*- coding: utf-8 -*-
"""
graphics_spq2.py - SPQ2 (deployment architecture)

Seguindo o comentario 6 do Revisor 1, a arquitetura e codificada em dimensoes
separadas (uma categoria por estudo em cada uma):
  - local da inferencia: Local (no dispositivo embarcado/de borda; nuvem ou
    servidor apenas para telemetria, armazenamento, dashboards ou alertas) ou
    Distribuida (parte da inferencia, ou os casos dificeis, executada num
    servidor/nuvem: offloading, cascata, fusao no coordenador);
  - local do treino: Off-device (workstation/PC/servidor ou treino "offline"
    declarado), Cloud (declarado: nuvem, Colab, MLOps em nuvem), On the edge
    device (treino executado no proprio dispositivo), Federated, ou
    Not reported (o artigo/extracao nao informa onde o modelo foi treinado;
    NAO e inferido a partir do framework).
A estrategia de atualizacao apos a implantacao fica para a SPQ8.

Entrada: 7_graphics/coding/spq2_architecture_coding.csv
Saida:   SPQ2_architecture_260.png/.pdf e atualizacao da matriz.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import graphics_stq1 as g1
import coding_matrix as cm

CODING_REL = "7_graphics/coding/spq2_architecture_coding.csv"
INFERENCE = [("Local (edge/embedded device)", "Local"),
             ("Distributed between edge and server/cloud", "Distributed")]
TRAINING = [("Off-device (workstation, PC, or server)", "Off-device"),
            ("Cloud", "Cloud"),
            ("On the edge device", "On-device"),
            ("Federated (edge devices + aggregator)", "Federated"),
            ("Not reported", "Not reported")]
SEG_COLORS = [g1.BASE_COLORS[0], g1.BASE_COLORS[1], g1.BASE_COLORS[2],
              g1.BASE_COLORS[3], g1.BASE_COLORS[6]]   # "Not reported" em cinza


def load(base: Path) -> pd.DataFrame:
    inc = g1.read_included(base)
    cod = pd.read_csv(base / CODING_REL, encoding="utf-8-sig", dtype=str)
    assert sorted(cod.bib_key) == sorted(inc.bib_key), "codificacao != 260 incluidos"
    assert set(cod.spq2_inference_location) <= {k for k, _ in INFERENCE}
    assert set(cod.spq2_training_location) <= {k for k, _ in TRAINING}
    return cod


def plot(cod: pd.DataFrame, out: Path, stem: str):
    """Duas barras 100% empilhadas (treino e inferencia): figura baixa.
    Contagens dentro dos segmentos largos; legenda com n (%) de todas as categorias."""
    n = len(cod)
    rows = [("Inference", "spq2_inference_location", INFERENCE,
             [g1.BASE_COLORS[0], g1.BASE_COLORS[4]]),
            ("Training", "spq2_training_location", TRAINING, SEG_COLORS)]
    fig, ax = plt.subplots(figsize=(7.2, 3.3))
    handles = []
    for y, (name, col, cats, colors) in enumerate(rows):
        left = 0
        for (key, short), color in zip(cats, colors):
            v = int((cod[col] == key).sum())
            h = ax.barh(y, v, left=left, color=color, height=0.62,
                        edgecolor="white", linewidth=1,
                        label=f"{name}: {short} ({v}, {100 * v / n:.1f}%)")
            handles.append(h)
            if v / n >= 0.05:
                ax.text(left + v / 2, y, str(v), ha="center", va="center",
                        fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
            left += v
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xlim(0, n)
    for s_ in ("top", "right", "left"):
        ax.spines[s_].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel(f"Number of studies (n = {n}; one category per study in each bar)")
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.55, 0.0),
               ncol=2, frameon=False, fontsize=g1.FONT_SIZE - 3, columnspacing=1.2,
               handlelength=1.2)
    fig.subplots_adjust(left=0.16, right=0.98, top=0.97, bottom=0.52)
    g1._save(fig, out, stem)


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq2"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cod = load(base)
    plot(cod, out, "SPQ2_architecture_260")
    n = len(cod)
    print(pd.crosstab(cod.spq2_training_location, cod.spq2_inference_location, margins=True))
    src = cod.study_id.str.startswith("S").map({True: "Snowballing", False: "Database"})
    print(pd.crosstab(cod.spq2_training_location, src, margins=True))
    cm.build(base)


if __name__ == "__main__":
    main()
