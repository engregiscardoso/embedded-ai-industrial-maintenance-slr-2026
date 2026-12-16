# -*- coding: utf-8 -*-
"""
graphics_spq16.py - SPQ16 (emerging trends / future directions declared by the authors), 260 estudos.

Script novo (graphics.py antigo intacto). Multi-rotulo: cada direcao futura declarada e
codificada em categorias tematicas por regras (regex) + correcoes manuais (ADD/REMOVE).
As extracoes do snowballing sao frases curtas (em geral uma direcao), por isso as contagens
sao tambem dadas separadamente para os 58 estudos da busca.
Grava 7_graphics/coding/spq16_trends_coding.csv, gera a figura e atualiza a matriz.
"""
from __future__ import annotations

import argparse, csv, re
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import openpyxl

import graphics_stq1 as g1

CATS = [  # (label, group, regex)
    ("Real-world or long-term validation", "Evidence maturity",
     r"field|real[- ](industrial|plant|world|machine|environment|data|port|production|operat)|long-term|industrial[- ]scale|"
     r"in real plants|deployment in real|end-to-end validation|larger (industrial )?deployment|large industrial|multi-(well|oilfield|site)|"
     r"realistic|≥20 nodes|industrial settings|real industrial"),
    ("Generalization to other assets or conditions", "Evidence maturity",
     r"generaliz|other (machine|fault|component|motor|converter|sensor position|bearing|engine|application|scenario)|"
     r"more (fault|motor|faults|systems|scenarios|complex)|wider equipment|different (motor|machine|operating|scenario|equipment)|"
     r"variable[- ]speed|changing speed|operating conditions|cross-(domain|machine|session|printer|dataset)|transfer learning|"
     r"domain adaptation|compound fault|multi-fault|multiple (motor|fault)|other faults|non-sinusoidal|new fault|varied operating|"
     r"leave-one-condition|knowledge transfer"),
    ("Data availability and quality", "Evidence maturity",
     r"dataset|data quality|synthetic data|simulated and real|emulated|failure data|run-to-failure|few samples|natural fault|"
     r"signal recovery|self-healing imputation|sensor-health|class imbalance"),
    ("Robustness to noise, drift, or harsh conditions", "Evidence maturity",
     r"robust|noise|harsh|interference|extreme|sensor drift|dropout|missing modalit|packet loss|poor communication"),
    ("Continual, adaptive, or on-device learning", "Learning and models",
     r"continual|incremental|online (learning|adaptation|novelty)|on-device (training|learning|continual)|on-board training|"
     r"adaptive (learning|retraining|edge learning|ewc|models? for|low-power models)|retrain|test-time adaptation|concept drift|drift detection|"
     r"active learning|self-calibrat|mlops|model updates|co-evolving|closed-loop model|lifecycle for drifting|fine-tuning|"
     r"time-varying data|drift in field"),
    ("Federated learning", "Learning and models", r"federated|\bfl\b"),
    ("New models or learning paradigms", "Learning and models",
     r"transformer|mamba|state-space|graph neural|gnn|\bkan\b|kan-based|spiking|snn|unsupervised|self-supervised|few-shot|"
     r"reinforcement|uncertainty|contrastive|physics-(informed|based)|reservoir|bayesian network|recurrent|rnn|denoising autoencoder|"
     r"approximate computing|prototype memory|expert routing|style-transfer|stylegan|supervised and unsupervised"),
    ("Language models and agentic AI", "Learning and models", r"\bllms?\b|language model|\brag\b|agentic"),
    ("Model compression and efficient design", "Embedded systems",
     r"quantiz|prun|distill|compress|lightweight|lighter|\bnas\b|architecture search|efficient (model|nas)|"
     r"lightweighting|model reduction|non-neural|classical ml|extreme quantization|binary"),
    ("Hardware, accelerators, and low-power sensing", "Embedded systems",
     r"accelerator|fpga|asic|npu|tpu|vpu|gpu|risc-v|cgra|chip|ultra-low-power|low-power|energy[- ](efficient|aware|harvest)|"
     r"self-powered|battery|ambient|on-sensor|smart sensor|inside .*sensor|sensors? with built-in|machine learning cores|"
     r"mcus?|microcontroller|single-board|smartphone|portable|low-cost|development board|dual-core|multicore|cpu–npu|"
     r"processing inside|on wireless nodes|wireless sensor|green|sustainab|energy measurement|power evaluation"),
    ("Edge-cloud collaboration and distributed systems", "Embedded systems",
     r"cloud|fog|hierarch|distributed|collaborat|multi-site|fleet|clusters|containeri|end–edge|edge–gateway|edge and end|"
     r"over many tiny|over-the-air"),
    ("Multimodal or additional sensing", "Embedded systems",
     r"multi-?sensor|multimodal|multi-modal|fusion|additional sensor|other sensor|magnetometer|thermal|adding (vibration|electrical)|"
     r"multi-(signal|magnitude|quantity|source)|more control parameters|environmental monitoring|all sampled data"),
    ("Integration with industrial systems and control", "Maintenance and integration",
     r"integrat\w* (with|into|of production)|enterprise|\berp\b|\bplcs?\b|(?<!micro)\bcontrol\b|(?<!micro)controllers?|"
     r"\becu\b|embedded in (electric )?drives|in (motor )?drives|in drives|machine tools|retrofit|plug-and-play|6g|urllc"),
    ("Explainability and trust", "Maintenance and integration", r"explainab|interpretab|\bxai\b|trustworth"),
    ("Prognostics and maintenance decisions", "Maintenance and integration",
     r"\brul\b|prognos|severity|scheduling|prescriptive|maintenance decision|repair|preventive|replacement threshold|"
     r"maintenance optimization|degradation-stage|o&m|ar for maintenance|vr/ar"),
    ("Digital twins", "Maintenance and integration", r"digital twin"),
    ("Security and communication", "Maintenance and integration",
     r"secur|blockchain|intrusion|authenticat|communication|bandwidth|lorawan|codec|cyber|privacy"),
]
NR = "Not reported"
REMOVE = {  # falsos positivos verificados na leitura das respostas
    ("knap2026edge", "Integration with industrial systems and control"),
    ("hakam2026edge", "Integration with industrial systems and control"),
    ("garay2026multimodal", "Integration with industrial systems and control"),
    ("xu2026cpunpu", "Integration with industrial systems and control"),
    ("fukuda2026proposal", "Integration with industrial systems and control"),
    ("silvajuarez2026fpga", "Integration with industrial systems and control"),
    ("lu2023compressed", "Model compression and efficient design"),
    ("kadechkar2025connected", "Integration with industrial systems and control"),
    ("chen2025uav", "Integration with industrial systems and control"),
}
ADD = {
    ("kodric2025development", "Prognostics and maintenance decisions"),
    ("wang2025sample", "Robustness to noise, drift, or harsh conditions"),
    ("zhu2025embedded", "Robustness to noise, drift, or harsh conditions"),
}
CODING_REL = "7_graphics/coding/spq16_trends_coding.csv"
GROUPS = {"Evidence maturity": g1.BASE_COLORS[0], "Learning and models": g1.BASE_COLORS[1],
          "Embedded systems": g1.BASE_COLORS[2], "Maintenance and integration": g1.BASE_COLORS[3]}


def code(a, k):
    s = a.lower().strip()
    if not s or s in ("na", "not reported", "none"):
        return [NR]
    out = [n for n, _, p in CATS if re.search(p, s)]
    out = [c for c in out if (k, c) not in REMOVE] + [c for (kk, c) in ADD if kk == k and c not in out]
    return out or ["Other"]


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[19] or "")
    return out


def plot(rows, out: Path, stem: str):
    n = len(rows)
    cnt = Counter(c for r in rows for c in r["spq16_directions"].split("; "))
    grp = {c: g for c, g, _ in CATS}
    items = sorted([c for c in grp if cnt[c]], key=lambda c: cnt[c])
    fig, ax = plt.subplots(figsize=(7.2, 5.2))
    ax.barh(items, [cnt[c] for c in items], color=[GROUPS[grp[c]] for c in items], height=0.66,
            edgecolor="white", linewidth=1)
    for i, c in enumerate(items):
        ax.text(cnt[c] + 1, i, f"{cnt[c]} ({100 * cnt[c] / n:.1f}%)", va="center", fontsize=g1.FONT_SIZE - 2, color=g1.TEXT)
    ax.set_xlim(0, max(cnt.values()) * 1.3)
    ax.tick_params(axis="y", labelsize=g1.FONT_SIZE - 2)
    g1._style(ax, f"Number of studies (n = {n}; multi-label)")
    ax.legend(handles=[Patch(color=v, label=k) for k, v in GROUPS.items()], loc="upper center",
              bbox_to_anchor=(0.25, -0.13), ncol=2, frameon=False, fontsize=g1.FONT_SIZE - 2)
    fig.tight_layout()
    g1._save(fig, out, stem)


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq16"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    inc = g1.read_included(base)
    ans = answers(base)
    rows = []
    for _, s in inc.iterrows():
        a = ans.get(s["bib_key"], "")
        c = code(a, s["bib_key"])
        rows.append(dict(study_id=s["study_id"], bib_key=s["bib_key"],
                         source="snowballing" if str(s["study_id"]).startswith("S") else "database",
                         spq16_directions="; ".join(c), spq16_n_directions=0 if c == [NR] else len(c), spq16_answer=a))
    with open(base / CODING_REL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    n = len(rows); db = [r for r in rows if r["source"] == "database"]
    for c in [x for x, _, _ in CATS] + ["Other", NR]:
        a1 = sum(c in r["spq16_directions"].split("; ") for r in rows); a2 = sum(c in r["spq16_directions"].split("; ") for r in db)
        print(f"  {c}: {a1} ({100*a1/n:.1f}%) | db {a2}/{len(db)}")
    for src in ("database", "snowballing"):
        rr = [r for r in rows if r["source"] == src]
        print(src, "mean directions", sum(r["spq16_n_directions"] for r in rr) / len(rr))
    plot(rows, out, "SPQ16_future_directions_260")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    main()
