# -*- coding: utf-8 -*-
"""
graphics_stq2.py - STQ2 (How many publications occurred per year?)

Segunda parte dos novos graficos da revisao (260 estudos). Reaproveita a
leitura e a ligacao com os metadados de graphics_stq1.py (mesma pasta).

Regras
------
- Ano de publicacao: o ano da entrada no bibliography.bib (o mesmo que aparece
  na lista de referencias do artigo); se a entrada nao tiver ano, usa o ano
  dos metadados da busca/OpenAlex.
- Cada estudo e contado uma vez, no seu ano; as barras sao divididas pela
  origem do estudo (busca nas bases x snowballing).
- Denominador dos percentuais: 260 estudos.

Saidas (pasta --out): stq2_year_coding.csv, stq2_summary.csv e
STQ2_studies_per_year_260.png/.pdf
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import graphics_stq1 as g1   # mesma pasta

BIB_REL = ("A_Systematic_Literature_Review_of_Edge_AI_2026_Main_Manuscript__set_2026_ (1)"
           "/bib/bibliography.bib")
DB, SNOW = "Database search", "Snowballing"
COLORS = {DB: g1.BASE_COLORS[1], SNOW: g1.BASE_COLORS[3]}   # paleta neutra do graphics.py original


def bib_years(path: Path) -> dict:
    bib = path.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", bib, re.S):
        y = re.search(r"\byear\s*=\s*[{\"]?(\d{4})", m.group(2))
        out[m.group(1)] = int(y.group(1)) if y else None
    return out


def code_years(base: Path) -> pd.DataFrame:
    inc = g1.read_included(base)
    frames = []
    for rel, origin in g1.METADATA_FILES:
        d = pd.read_csv(base / rel, encoding="utf-8-sig", sep=None, engine="python")
        d = d[["title", "year"]].copy()
        d["origin"] = origin
        frames.append(d)
    meta = pd.concat(frames, ignore_index=True)
    meta["k"] = meta["title"].map(g1.norm_title)
    meta = meta.drop_duplicates("k")
    inc["k"] = inc["title"].map(g1.norm_title)
    df = inc.merge(meta[["k", "year", "origin"]], on="k", how="left").drop(columns="k")
    assert df["origin"].notna().all(), "estudo sem metadados"
    by = bib_years(base / BIB_REL)
    df["year_bib"] = df["bib_key"].map(by)
    df["year"] = df["year_bib"].fillna(df["year"]).astype(int)
    df["source"] = df["origin"].map(lambda o: SNOW if o.startswith("Snowballing") else DB)
    return df[["study_id", "bib_key", "origin", "source", "year", "title"]]


def fig_years(df: pd.DataFrame, out: Path, stem: str):
    n = len(df)
    years = list(range(df["year"].min(), df["year"].max() + 1))
    ct = pd.crosstab(df["year"], df["source"]).reindex(years, fill_value=0)
    db, sn = ct.get(DB, 0).values, ct.get(SNOW, 0).values
    tot = db + sn

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    kw = dict(width=0.72, edgecolor="white", linewidth=1.2)
    ax.bar(years, sn, color=COLORS[SNOW], label=SNOW, **kw)
    ax.bar(years, db, bottom=sn, color=COLORS[DB], label=DB, **kw)
    for x, t in zip(years, tot):
        if t > 0:
            ax.text(x, t + 1, str(t), ha="center", va="bottom",
                    fontsize=g1.FONT_SIZE - 2, color=g1.TEXT)
    ax.set_xticks(years)
    ax.set_xticklabels(years, rotation=45, ha="right", fontsize=g1.FONT_SIZE - 2)
    ax.set_xlabel("Publication year")
    ax.set_ylabel(f"Number of studies (n = {n})")
    ax.set_ylim(0, max(tot) * 1.15)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.yaxis.grid(True, color=g1.GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    h, l = ax.get_legend_handles_labels()   # legenda na mesma ordem da pilha
    ax.legend(h[::-1], l[::-1], loc="upper left", frameon=False, fontsize=g1.FONT_SIZE - 1)
    fig.tight_layout()
    g1._save(fig, out, stem)


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "stq2"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    df = code_years(base)
    assert len(df) == g1.N_EXPECTED
    df.to_csv(out / "stq2_year_coding.csv", index=False, encoding="utf-8-sig")
    ct = pd.crosstab(df["year"], df["source"], margins=True, margins_name="Total")
    ct.to_csv(out / "stq2_summary.csv", encoding="utf-8-sig")
    fig_years(df, out, "STQ2_studies_per_year_260")

    n = len(df)
    print(ct)
    for lo, hi in [(df.year.min(), 2018), (2019, 2022), (2023, 2024), (2025, 2026)]:
        s = df[(df.year >= lo) & (df.year <= hi)]
        print(f"{lo}-{hi}: {len(s)} ({100 * len(s) / n:.1f}%) | DB {int((s.source == DB).sum())} "
              f"| snowballing {int((s.source == SNOW).sum())}")


if __name__ == "__main__":
    main()
