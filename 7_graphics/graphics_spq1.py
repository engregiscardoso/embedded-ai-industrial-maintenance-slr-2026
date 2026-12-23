# -*- coding: utf-8 -*-
"""
graphics_spq1.py - SPQ1 (hardware platforms that execute the AI models)

Le a codificacao estudo a estudo em 7_graphics/coding/spq1_hardware_coding.csv,
confere que ela cobre exatamente os 260 estudos incluidos (SPQ_Full_Text.xlsx,
Autor Decision = Y), gera a figura e atualiza a matriz de codificacao
(SPQ_Coding_Matrix.xlsx, ver coding_matrix.py).

Regras de codificacao (SPQ1)
----------------------------
- Conta a plataforma em que o modelo de IA foi executado (inferencia ou treino
  no dispositivo), mesmo sem o modelo exato da placa.
- NAO conta: dispositivos usados so para aquisicao, comunicacao ou exibicao;
  maquinas usadas so para treino offline; plataformas citadas so como
  candidatas ou trabalho futuro.
- Multirrotulo: um estudo pode ter varias categorias (ex.: benchmark em
  Raspberry Pi e Jetson). Percentuais sobre os 260 estudos.
- Raspberry Pi Pico / RP2040 / RP2350 -> Other MCUs (sao microcontroladores);
  sensores com nucleo de ML embarcado -> Other MCUs; aceleradores (Intel NCS,
  Coral, Syntiant) contam junto com a placa hospedeira; FPGAs SoC (Zynq) -> FPGA;
  PCs industriais, gateways e servidores de borda -> Edge computers.
- PLC: depende do papel no estudo. Se roda o modelo sobre os sinais que ele
  mesmo adquire -> Other MCUs, DSPs, and smart sensors (embarcado); se
  concentra dados de varias fontes -> Edge computers. So um estudo executa o
  modelo num PLC (wkoodtalang2026real, S7-1200 com I/O analogico proprio) e
  foi classificado como embarcado (decisao dos autores, 23/12/2026).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd

import graphics_stq1 as g1
import coding_matrix as cm

CATEGORIES = [  # (rotulo no CSV, rotulo no grafico, classe do dispositivo)
    ("Raspberry Pi", "Raspberry Pi", "Single-board computers"),
    ("NVIDIA Jetson", "NVIDIA Jetson", "Single-board computers"),
    ("Other SBCs and SoC boards", "Other SBCs/SoC boards", "Single-board computers"),
    ("STM32", "STM32", "MCUs and embedded controllers"),
    ("ESP32", "ESP32", "MCUs and embedded controllers"),
    ("Other MCUs, DSPs, and smart sensors", "Other MCUs/DSPs/PLC", "MCUs and embedded controllers"),
    ("FPGAs and FPGA SoCs", "FPGAs/FPGA SoCs", "FPGAs"),
    ("Edge computers, gateways, and servers", "PCs/gateways/servers", "Other"),
    ("ASICs, NPUs, and AI accelerators", "AI accelerators/ASICs", "Other"),
    ("Smartphones", "Smartphones", "Other"),
]
CLASS_COLORS = {
    "Single-board computers": g1.BASE_COLORS[0],
    "MCUs and embedded controllers": g1.BASE_COLORS[1],
    "FPGAs": g1.BASE_COLORS[2],
    "Other": g1.BASE_COLORS[3],
}
CODING_REL = "7_graphics/coding/spq1_hardware_coding.csv"


def load(base: Path) -> pd.DataFrame:
    inc = g1.read_included(base)
    cod = pd.read_csv(base / CODING_REL, encoding="utf-8-sig", dtype=str)
    assert sorted(cod.bib_key) == sorted(inc.bib_key), "codificacao != 260 incluidos"
    valid = {c[0] for c in CATEGORIES}
    cats = cod.spq1_hardware_categories.str.split(";").map(lambda l: [x.strip() for x in l])
    bad = {c for l in cats for c in l} - valid
    assert not bad, f"categorias desconhecidas: {bad}"
    cod["cats"] = cats
    return cod


def plot(cod: pd.DataFrame, out: Path, stem: str):
    n = len(cod)
    counts = {c[0]: int(cod.cats.map(lambda l: c[0] in l).sum()) for c in CATEGORIES}
    items = sorted(CATEGORIES, key=lambda c: counts[c[0]])   # maior no topo
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.barh([c[1] for c in items], [counts[c[0]] for c in items],
            color=[CLASS_COLORS[c[2]] for c in items], height=0.66,
            edgecolor="white", linewidth=1)
    for i, c in enumerate(items):
        v = counts[c[0]]
        ax.text(v + 0.8, i, f"{v} ({100 * v / n:.1f}%)", va="center",
                fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
    ax.set_xlim(0, max(counts.values()) * 1.3)
    g1._style(ax, f"Number of studies (n = {n}; a study may use several platforms)")
    ax.legend(handles=[Patch(color=v, label=k) for k, v in CLASS_COLORS.items()],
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
    ap.add_argument("--out", default=str(here / "spq1"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cod = load(base)
    counts = plot(cod, out, "SPQ1_hardware_platforms_260")
    n = len(cod)
    print(f"Estudos: {n} | atribuicoes: {sum(len(l) for l in cod.cats)} | "
          f"estudos com >1 categoria: {(cod.cats.map(len) > 1).sum()}")
    for c in CATEGORIES:
        print(f"  {c[1]}: {counts[c[0]]} ({100 * counts[c[0]] / n:.1f}%)")
    for cls in CLASS_COLORS:
        members = [c[0] for c in CATEGORIES if c[2] == cls]
        k = int(cod.cats.map(lambda l: any(m in l for m in members)).sum())
        print(f"  classe {cls}: {k} ({100 * k / n:.1f}%)")

    # evolucao temporal por classe (ano do STQ2)
    import graphics_stq2 as g2
    yrs = g2.code_years(base)[["bib_key", "year"]]
    d = cod.merge(yrs, on="bib_key")
    recent = d.year >= 2025
    print(f"  2025-2026: {recent.sum()} ({100 * recent.mean():.1f}%) de todos os estudos")
    for c in CATEGORIES:
        has = d.cats.map(lambda l: c[0] in l)
        if has.sum():
            print(f"    {c[1]}: ate 2018 {int((has & (d.year <= 2018)).sum())} | "
                  f"2025-2026 {int((has & recent).sum())}/{int(has.sum())} "
                  f"({100 * (has & recent).sum() / has.sum():.1f}%)")

    cm.build(base)


if __name__ == "__main__":
    main()
