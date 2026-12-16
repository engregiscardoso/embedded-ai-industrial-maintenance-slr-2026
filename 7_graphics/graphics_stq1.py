# -*- coding: utf-8 -*-
"""
graphics_stq1.py - STQ1 (Where have the studies been published?)

Novo script para os graficos da revisao (versao com 260 estudos). O script
original 7_graphics/graphics.py nao e alterado.

O que o script faz
------------------
1. Le os estudos incluidos (coluna "Autor Decision" = Y) em SPQ_Full_Text.xlsx.
2. Recupera os metadados bibliograficos (DOI, veiculo, tipo de documento) de
   cada estudo nos arquivos gerados pela busca nas bases e pelo snowballing:
     - 1_triagem_bases/refs_ago_2026_v3.csv            (busca nas bases)
     - 5_snowballing/saida/candidatos_snowballing.csv  (rodada 1, OpenAlex)
     - 5_snowballing/saida_rodada2/...                 (rodada 2)
     - 5_snowballing/saida_rodada3/...                 (rodada 3)
   A ligacao e feita pelo titulo normalizado (minusculas, so letras e numeros).
3. Codifica cada estudo (uma categoria por estudo em cada dimensao):
     - tipo de publicacao: Journal article / Conference paper. Artigos em
       series de anais (ex.: Procedia CIRP) contam como Conference paper;
     - editora: pelo prefixo do DOI (tabela PUBLISHER_BY_PREFIX); sem DOI ou
       prefixo fora da tabela -> "Other publishers";
     - veiculo: nome do periodico ou do evento, com as variantes do mesmo
       veiculo unificadas (tabela VENUE_ALIASES).
4. Grava a codificacao estudo a estudo (stq1_venue_coding.csv), as tabelas
   agregadas (stq1_summary.csv) e as figuras (PNG 600 dpi + PDF vetorial).

Todos os percentuais usam como denominador os 260 estudos incluidos.

Uso
---
    python graphics_stq1.py                 # pasta do projeto = pasta-mae deste script
    python graphics_stq1.py --base "D:/..." --out "D:/.../7_graphics/stq1"
"""

from __future__ import annotations

import argparse
import re
import unicodedata
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import load_workbook

# =========================================================
# CONFIGURACAO
# =========================================================
N_EXPECTED = 260
ORIGIN_EXPECTED = {"Database search": 58, "Snowballing R1": 49,
                   "Snowballing R2": 93, "Snowballing R3": 60}

METADATA_FILES = [  # (caminho relativo a pasta do projeto, origem)
    ("1_triagem_bases/refs_ago_2026_v3.csv", "Database search"),
    ("5_snowballing/saida/candidatos_snowballing.csv", "Snowballing R1"),
    ("5_snowballing/saida_rodada2/candidatos_snowballing.csv", "Snowballing R2"),
    ("5_snowballing/saida_rodada3/candidatos_snowballing.csv", "Snowballing R3"),
]

JOURNAL, CONFERENCE = "Journal article", "Conference paper"

# Prefixo do DOI -> editora. 10.23919 e usado pelo IEEE em eventos
# co-patrocinados (ex.: EUSIPCO, SpliTech).
PUBLISHER_BY_PREFIX = {
    "10.1109": "IEEE", "10.23919": "IEEE",
    "10.3390": "MDPI",
    "10.1016": "Elsevier",
    "10.1007": "Springer Nature", "10.1038": "Springer Nature",
    "10.1177": "SAGE",
    "10.1145": "ACM",
}
PUBLISHER_ORDER = ["IEEE", "MDPI", "Elsevier", "Springer Nature", "SAGE",
                   "ACM", "Other publishers"]

# Artigos classificados como "article" na fonte, mas publicados em series de
# anais de eventos -> Conference paper.
PROCEEDINGS_SERIES = ["Procedia", "Lecture Notes", "IFAC-PapersOnLine",
                      "Journal of Physics: Conference Series",
                      "IOP Conference Series", "MATEC Web of Conferences",
                      "E3S Web of Conferences"]

# Correcoes estudo a estudo (chave bib) para registros sem nome do veiculo
# ou com tipo incorreto na fonte; conferidas no bibliography.bib.
STUDY_OVERRIDES = {
    "perminov2020fault": {"venue": "UBICOMM (Int. Conf. on Mobile Ubiquitous Computing, Systems, Services and Technologies)",
                          "type": CONFERENCE},
    "hnatushenko2026real": {"venue": "CEUR Workshop Proceedings"},
    "zheng2026ewc": {"venue": "International Conference on Internet of Things, Artificial Intelligence and Electronical Energy (IoTAIEE)"},
    "knoll2026predicting": {"venue": "FLUID POWER: Enabling Future Technologies"},
}

# Variantes do mesmo veiculo -> nome unico.
_APEC = "IEEE Applied Power Electronics Conference and Exposition (APEC)"
_I2MTC = "IEEE International Instrumentation and Measurement Technology Conference (I2MTC)"
_ETFA = "IEEE International Conference on Emerging Technologies and Factory Automation (ETFA)"
_ECAI = "International Conference on Electronics, Computers and Artificial Intelligence (ECAI)"
VENUE_ALIASES = {
    "Applied Sciences (Switzerland)": "Applied Sciences",
    "Electronics (Switzerland)": "Electronics",
    "Journal Europeen des Systemes Automatises": "Journal Européen des Systèmes Automatisés",
    "Conference Proceedings - IEEE Applied Power Electronics Conference and Exposition - APEC": _APEC,
    "Conference proceedings/Conference proceedings - IEEE Applied Power Electronics Conference and Exposition": _APEC,
    "Conference Record - IEEE Instrumentation and Measurement Technology Conference": _I2MTC,
    "IEEE International Instrumentation and Measurement Technology Conference": _I2MTC,
    "2025 IEEE 30th International Conference on Emerging Technologies and Factory Automation (ETFA)": _ETFA,
    "IEEE International Conference on Emerging Technologies and Factory Automation, ETFA": _ETFA,
    "International Conference on Electronics, Computers and Artificial Intelligence (ECAI)": _ECAI,
    "Proceedings of the 18th International Conference on Electronics, Computers and Artificial Intelligence, ECAI 2026": _ECAI,
    "Conference proceedings/Conference proceedings - IEEE International Conference on Systems, Man, and Cybernetics":
        "IEEE International Conference on Systems, Man, and Cybernetics (SMC)",
    "Proceedings of IEEE Sensors/Proceedings of IEEE Sensors ...": "IEEE Sensors Conference",
}

# Rotulos curtos para o grafico de veiculos.
VENUE_SHORT = {
    "IEEE Transactions on Instrumentation and Measurement": "IEEE Trans. Instrum. Meas.",
    "IEEE Internet of Things Journal": "IEEE Internet Things J.",
    "IEEE Sensors Journal": "IEEE Sensors J.",
    "IEEE Transactions on Industrial Informatics": "IEEE Trans. Ind. Informat.",
    "IEEE Transactions on Industrial Electronics": "IEEE Trans. Ind. Electron.",
    "Mechanical Systems and Signal Processing": "Mech. Syst. Signal Process.",
    "Annual Conference of the IEEE Industrial Electronics Society (IECON)": "IEEE IECON (conf.)",
    _APEC: "IEEE APEC (conf.)",
}
MIN_STUDIES_VENUE_FIG = 3   # veiculos com >= 3 estudos entram na figura

# =========================================================
# ESTILO (fonte serifada como nas demais figuras do artigo)
# =========================================================
DPI = 600
FONT_SIZE = 12
# Paleta neutra padrao do graphics.py original (usada em todas as figuras)
BASE_COLORS = [
    "#9FB3C8",  # soft blue-gray
    "#AFC9A6",  # muted green
    "#E7C693",  # soft beige
    "#C4B2CC",  # light muted purple
    "#E6A8A1",  # soft muted rose
    "#BFC7C9",  # soft gray-blue
    "#D9D9D9",  # light gray
]
COLORS = {JOURNAL: BASE_COLORS[0], CONFERENCE: BASE_COLORS[2]}
TEXT = "#222222"
GRID = "#E3E3E3"
plt.rcParams.update({
    "font.size": FONT_SIZE, "font.family": "serif",
    "axes.edgecolor": "#666666", "axes.labelcolor": TEXT,
    "xtick.color": TEXT, "ytick.color": TEXT,
    "pdf.fonttype": 42, "ps.fonttype": 42,
})


# =========================================================
# LEITURA E CODIFICACAO
# =========================================================
def norm_title(s) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s.lower())


def read_included(base: Path) -> pd.DataFrame:
    ws = load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    rows = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if str(r[2]).strip().upper() != "Y":
            continue
        num, title = str(r[0]).split(" - ", 1)
        key = re.search(r"\\cite\{([^}]*)\}", str(r[1])).group(1)
        rows.append({"study_id": num.strip(), "bib_key": key, "title": title.strip()})
    return pd.DataFrame(rows)


def read_metadata(base: Path) -> pd.DataFrame:
    frames = []
    for rel, origin in METADATA_FILES:
        d = pd.read_csv(base / rel, encoding="utf-8-sig", sep=None, engine="python")
        d = d[["title", "doi", "src_title", "doc_type"]].copy()
        d["origin"] = origin
        frames.append(d)
    meta = pd.concat(frames, ignore_index=True)
    meta["k"] = meta["title"].map(norm_title)
    return meta.drop_duplicates("k", keep="first")


def code_studies(inc: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    inc = inc.assign(k=inc["title"].map(norm_title))
    df = inc.merge(meta.drop(columns="title"), on="k", how="left").drop(columns="k")
    missing = df[df["origin"].isna()]
    assert missing.empty, f"Estudos sem metadados: {missing['bib_key'].tolist()}"

    def pub_type(r):
        ov = STUDY_OVERRIDES.get(r.bib_key, {})
        if "type" in ov:
            return ov["type"]
        if r.doc_type == "conf_paper":
            return CONFERENCE
        if any(s.lower() in str(r.src_title).lower() for s in PROCEEDINGS_SERIES):
            return CONFERENCE
        return JOURNAL

    def publisher(doi):
        m = re.match(r"(10\.\d+)/", str(doi).strip().lower())
        return PUBLISHER_BY_PREFIX.get(m.group(1), "Other publishers") if m else "Other publishers"

    def venue(r):
        v = STUDY_OVERRIDES.get(r.bib_key, {}).get("venue") or r.src_title
        assert isinstance(v, str) and v.strip(), f"Veiculo ausente: {r.bib_key}"
        v = v.strip()
        return VENUE_ALIASES.get(v, v)

    df["publication_type"] = df.apply(pub_type, axis=1)
    df["publisher"] = df["doi"].map(publisher)
    df["venue"] = df.apply(venue, axis=1)
    return df[["study_id", "bib_key", "origin", "doi", "src_title", "doc_type",
               "venue", "publication_type", "publisher", "title"]]


# =========================================================
# TABELAS
# =========================================================
def summarize(df: pd.DataFrame) -> pd.DataFrame:
    n = len(df)
    out = []

    def add(block, cat, sub):
        out.append({"block": block, "category": cat, "studies": len(sub),
                    "percent_of_260": round(100 * len(sub) / n, 1),
                    "journal": int((sub.publication_type == JOURNAL).sum()),
                    "conference": int((sub.publication_type == CONFERENCE).sum())})

    for t in (JOURNAL, CONFERENCE):
        add("publication_type", t, df[df.publication_type == t])
    for p in PUBLISHER_ORDER:
        add("publisher", p, df[df.publisher == p])
    for o in ORIGIN_EXPECTED:
        add("origin", o, df[df.origin == o])
    vc = df["venue"].value_counts()
    for v, c in vc.items():
        add("venue", v, df[df.venue == v])
    return pd.DataFrame(out)


# =========================================================
# FIGURAS
# =========================================================
def _style(ax, xlabel):
    ax.set_xlabel(xlabel)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _save(fig, out: Path, stem: str):
    fig.savefig(out / f"{stem}.png", dpi=DPI, bbox_inches="tight")
    fig.savefig(out / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)


def fig_publishers(df: pd.DataFrame, out: Path, stem: str):
    """Barras horizontais empilhadas: editora x tipo de publicacao."""
    n = len(df)
    order = PUBLISHER_ORDER[::-1]  # maior no topo
    jour = [int(((df.publisher == p) & (df.publication_type == JOURNAL)).sum()) for p in order]
    conf = [int(((df.publisher == p) & (df.publication_type == CONFERENCE)).sum()) for p in order]
    tot = [a + b for a, b in zip(jour, conf)]

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    kw = dict(height=0.62, edgecolor="white", linewidth=1)
    ax.barh(order, jour, color=COLORS[JOURNAL], label=f"{JOURNAL}s", **kw)
    ax.barh(order, conf, left=jour, color=COLORS[CONFERENCE], label=f"{CONFERENCE}s", **kw)
    xmax = max(tot)
    for i, (j, c, t) in enumerate(zip(jour, conf, tot)):
        ax.text(t + xmax * 0.015, i, f"{t} ({100 * t / n:.1f}%)", va="center",
                fontsize=FONT_SIZE - 1, color=TEXT)
        for start, val in ((0, j), (j, c)):   # valor dentro do segmento, se couber
            if val >= 8:
                ax.text(start + val / 2, i, str(val), va="center", ha="center",
                        fontsize=FONT_SIZE - 2, color=TEXT)
    ax.set_xlim(0, xmax * 1.28)
    _style(ax, f"Number of studies (n = {n})")
    ax.legend(loc="lower right", frameon=False, fontsize=FONT_SIZE - 1)
    fig.tight_layout()
    _save(fig, out, stem)


def fig_venues(df: pd.DataFrame, out: Path, stem: str):
    """Veiculos com >= MIN_STUDIES_VENUE_FIG estudos, cor = tipo de publicacao."""
    n = len(df)
    vc = df["venue"].value_counts()
    vc = vc[vc >= MIN_STUDIES_VENUE_FIG]
    vtype = df.drop_duplicates("venue").set_index("venue")["publication_type"]
    # ordem: contagem desc., empate pelo nome
    items = sorted(vc.items(), key=lambda kv: (-kv[1], kv[0]))[::-1]
    labels = [VENUE_SHORT.get(v, v) for v, _ in items]
    vals = [c for _, c in items]
    cols = [COLORS[vtype[v]] for v, _ in items]

    fig, ax = plt.subplots(figsize=(7.2, 0.36 * len(items) + 1.3))
    ax.barh(labels, vals, color=cols, height=0.66, edgecolor="white", linewidth=1)
    for i, v in enumerate(vals):
        ax.text(v + 0.3, i, f"{v} ({100 * v / n:.1f}%)", va="center",
                fontsize=FONT_SIZE - 1, color=TEXT)
    ax.set_xlim(0, max(vals) * 1.3)
    _style(ax, f"Number of studies (n = {n})")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=COLORS[JOURNAL], label="Journal"),
                       Patch(color=COLORS[CONFERENCE], label="Conference")],
              loc="lower right", frameon=False, fontsize=FONT_SIZE - 1)
    fig.tight_layout()
    _save(fig, out, stem)


# =========================================================
# MAIN
# =========================================================
def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:  # Spyder / execucao por celulas
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent), help="pasta do projeto (Final)")
    ap.add_argument("--out", default=str(here / "stq1"), help="pasta de saida")
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    df = code_studies(read_included(base), read_metadata(base))
    assert len(df) == N_EXPECTED, len(df)
    assert df["origin"].value_counts().to_dict() == ORIGIN_EXPECTED, df["origin"].value_counts()

    df.to_csv(out / "stq1_venue_coding.csv", index=False, encoding="utf-8-sig")
    summ = summarize(df)
    summ.to_csv(out / "stq1_summary.csv", index=False, encoding="utf-8-sig")

    fig_publishers(df, out, "STQ1_publishers_by_type_260")
    fig_venues(df, out, "STQ1_top_venues_260")

    # resumo no console (numeros usados no texto do artigo)
    n = len(df)
    pct = lambda c: f"{c} ({100 * c / n:.1f}%)"
    print(f"Estudos: {n}")
    for t, c in df["publication_type"].value_counts().items():
        print(f"  {t}: {pct(c)}")
    vc = df["venue"].value_counts()
    print(f"Veiculos distintos: {len(vc)} | com >1 estudo: {(vc > 1).sum()} "
          f"| estudos nesses veiculos: {vc[vc > 1].sum()} | veiculos com 1 estudo: {(vc == 1).sum()}")
    print(f"  periodicos distintos: {df[df.publication_type == JOURNAL].venue.nunique()} | "
          f"eventos distintos: {df[df.publication_type == CONFERENCE].venue.nunique()}")
    for p in PUBLISHER_ORDER:
        s = df[df.publisher == p]
        print(f"  {p}: {pct(len(s))} (J {int((s.publication_type == JOURNAL).sum())}, "
              f"C {int((s.publication_type == CONFERENCE).sum())})")
    print("Veiculos com >= 3 estudos:")
    for v, c in vc[vc >= 3].items():
        print(f"  {v}: {pct(c)}")
    print("Tipo por origem:")
    print(pd.crosstab(df["origin"], df["publication_type"], margins=True))
    print(f"Sem DOI: {df['doi'].isna().sum()}")
    print(f"Arquivos em: {out}")


if __name__ == "__main__":
    main()
