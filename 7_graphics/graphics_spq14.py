# -*- coding: utf-8 -*-
"""
graphics_spq14.py - SPQ14 (data transformation), 260 estudos.

Script novo (graphics.py antigo intacto). Duas codificacoes:
 1) spq14_input: UMA categoria = representacao efetivamente fornecida ao modelo
    (regras ordenadas + OVERRIDE apos leitura das respostas);
 2) spq14_conditioning: multi-rotulo, etapas de condicionamento relatadas
    (segmentacao, normalizacao, filtragem, limpeza, selecao/reducao, aumento, reamostragem).
As respostas dos estudos de snowballing sao curtas: as contagens de condicionamento sao
limites inferiores e sao reportadas tambem separadamente para os 58 estudos da busca.
Grava 7_graphics/coding/spq14_transformation_coding.csv, gera a figura e atualiza a matriz.
"""
from __future__ import annotations

import argparse, csv, re
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import openpyxl

import graphics_stq1 as g1

NR = "Not reported"
IN_RULES = [
    (NR, r"^(not detailed|na\b|no transformation)|^yes: (preprocessing|simple preprocessing)[^,;]*$"),
    ("Spike encoding", r"spike"),
    ("Images or video", r"image (annotation|preprocessing|enhancement|augmentation)|cyclegan|^yes: image"),
    ("Time-frequency images or maps", r"spectrogram|stft|scalogram|wavelet transform|cwt|wavelet packet decomposition (into|images)|"
                                       r"time.frequency (map|image|matri|represent|analysis|dual)|s-transform|constant-q|signal-to-(grayscale )?image|"
                                       r"(grayscale|2d) (grayscale )?image|image (conversion|encoding|formatting)|mfcc images|"
                                       r"log spectrum converted|feature maps|hilbert.huang|emd"),
    ("Handcrafted features", r"feature|statistic|rms|kurtosis|entropy|mfcc|lpc|linear predictive|band energ|harmonic|"
                             r"fractal|peak current|sideband|bpf|wpd|averag|gas ratio|quaternion|descriptor|psd"),
    ("Frequency spectra", r"fft|spectr|dft|fourier|order|frequency.domain decomposition|envelope"),
    ("Raw or windowed time series", r"segment|window|normali[sz]|standardi|raw|down.?sampl|sub.?sampl|framing|resampl|"
                                    r"partition|buffer|scaling|patching|revin|fir filtering layer|wavelet convolution layer|"
                                    r"noise injection|filter|denois|anomaly screening|compressed sensing|augmentation"),
]
# manual corrections after reading the answers (representation actually fed to the model)
OVERRIDE = {
    # several representations fed to different models or branches
    "garay2026multimodal": "Multiple representations", "xu2026research": "Multiple representations",
    "jorge2026multi": "Multiple representations", "wu2026ldemf": "Multiple representations",
    "artiushenko2024resource": "Multiple representations", "burresi2019machine": "Multiple representations",
    "chen2026ltfanet": "Multiple representations", "hakam2026edge": "Multiple representations",
    "zamudioramirez2020smart": "Time-frequency images or maps", "osorniorios2024fpga": "Handcrafted features",
    # raw signal into end-to-end model, extra steps are not the input
    "qiao2026lightweight": "Raw or windowed time series", "wang2026cryoformer": "Raw or windowed time series",
    "elboughardini2026effective": "Raw or windowed time series", "qiao2020tool": "Raw or windowed time series",
    "sui2026eclad": "Raw or windowed time series", "li2025litediagnet": "Raw or windowed time series",
    "zhou2026robust": "Raw or windowed time series", "xu2026cpunpu": "Raw or windowed time series",
    "xu2026multimodal": "Multiple representations", "shim2024fault": "Raw or windowed time series",
    "an2023edge": "Raw or windowed time series", "shi2021cloud": "Raw or windowed time series",
    "luo2026novel": "Raw or windowed time series", "rokohl2026design": "Raw or windowed time series",
    "lu2023compressed": "Raw or windowed time series", "knap2023boosted": "Raw or windowed time series",
    "chen2025research": "Raw or windowed time series", "Becker_2022": "Raw or windowed time series",
    "delafuente2025enhancing": "Raw or windowed time series", "dagostino2024optimizing": "Raw or windowed time series",
    "martins2025edge": "Raw or windowed time series", "sanchez2026framework": "Handcrafted features",
    "kozovsky2024pmsm": "Raw or windowed time series", "Chen_2023_ISLPED": "Raw or windowed time series",
    "badour2026calibrated": "Handcrafted features", "fahmy2026predictive": "Handcrafted features",
    "wei2026tfgmamba": "Handcrafted features", "lee2024frfconv": "Raw or windowed time series",
    "chen2025uav": "Images or video", "huang2025mobikanvit": "Time-frequency images or maps",
    "li2023distributed": "Time-frequency images or maps", "chung2023cnn": "Time-frequency images or maps",
    "ding2023edge": "Time-frequency images or maps", "chen2022noise": "Time-frequency images or maps",
    "tan2021fpga": "Time-frequency images or maps", "bao2026adaptive": "Time-frequency images or maps",
    "zhou2026extended": "Time-frequency images or maps", "mehrabi2024real": "Spike encoding",
    "luo2025multimodal": NR, "lv2026real": NR, "alhusaini2025hybrid": "Raw or windowed time series",
    "xie2023online": NR, "aasa2026physics": "Raw or windowed time series", "jumaa2025deep": "Raw or windowed time series",
    "ren2022lm": "Raw or windowed time series", "panfilov2018building": NR, "liang2019fog": "Raw or windowed time series",
    "kim2024unsupervised": "Handcrafted features", "zhu2026selfpowered": "Time-frequency images or maps",
    "kuang2025design": "Time-frequency images or maps", "lin2026anomaly": "Multiple representations",
    "fei2026lightweight": "Handcrafted features", "matoscarvalho2026embedded": "Frequency spectra",
    "fang2023lightweight": "Frequency spectra",
    "wang2023structurally": "Time-frequency images or maps", "rui2024signal": "Raw or windowed time series",
    "yao2024online": "Raw or windowed time series", "ma2025real": "Raw or windowed time series",
    "araujo2025evaluating": "Handcrafted features", "khan2019system": "Handcrafted features",
    "wei2018machine": "Handcrafted features", "camarenamartinez2014empirical": "Handcrafted features",
    "guerreirocarvalhocunha2021machine": "Handcrafted features", "markiewicz2019predictive": "Raw or windowed time series",
    "zhan2026edge": "Frequency spectra", "kayan2025real": "Handcrafted features",
}
CONDS = [
    ("Segmentation/windowing", r"segment|window|framing|partition|sequence|patching|cycle|batches|buffer"),
    ("Normalization/standardization", r"normali[sz]|standardi|z-score|min.max|scaling|revin|rescal"),
    ("Filtering/denoising", r"filter|denois|smooth|notch|anti-alias|dc (offset )?removal|noise reduction|noise gate|moving average|pre-emphasis|hampel"),
    ("Cleaning/imputation/outliers", r"clean|imput|outlier|missing|nan|remov|exclusion|elimination|sanity|unlabeled"),
    ("Feature selection/dimensionality reduction", r"feature selection|pca|feature removal|selected frequencies|selection \("),
    ("Augmentation/oversampling", r"augment|smote|oversampl|mixup|cyclegan|synthetic|noise injection|gaussian noise"),
    ("Resampling/downsampling", r"resampl|down.?sampl|sub.?sampl|decimation|averag"),
]
NEGCOND = {"Normalization/standardization": r"no normali"}
CODING_REL = "7_graphics/coding/spq14_transformation_coding.csv"
ORDER = ["Handcrafted features", "Raw or windowed time series", "Time-frequency images or maps",
         "Frequency spectra", "Multiple representations", "Images or video", "Spike encoding", NR]


def code_input(a, k):
    if k in OVERRIDE:
        return OVERRIDE[k]
    s = a.lower().strip()
    for n, p in IN_RULES:
        if re.search(p, s):
            return n
    return NR


def code_cond(a):
    s = a.lower()
    if s.startswith(("not detailed", "na ", "na(")):
        return []
    out = []
    for n, p in CONDS:
        if re.search(p, s) and not (n in NEGCOND and re.search(NEGCOND[n], s) and len(re.findall(p, s)) <= 1):
            out.append(n)
    return out


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[17] or "")
    return out


def plot(rows, out: Path, stem: str):
    n = len(rows)
    cnt = Counter(r["spq14_input"] for r in rows)
    items = [x for x in ORDER if cnt[x]][::-1]
    colors = [g1.BASE_COLORS[5] if x == NR else g1.BASE_COLORS[0] for x in items]
    fig, ax = plt.subplots(figsize=(7.2, 3.3))
    ax.barh(items, [cnt[x] for x in items], color=colors, height=0.66, edgecolor="white", linewidth=1)
    for i, x in enumerate(items):
        ax.text(cnt[x] + 1, i, f"{cnt[x]} ({100 * cnt[x] / n:.1f}%)", va="center",
                fontsize=g1.FONT_SIZE - 1, color=g1.TEXT)
    ax.set_xlim(0, max(cnt.values()) * 1.3)
    g1._style(ax, f"Number of studies (n = {n}; one input representation per study)")
    fig.tight_layout()
    g1._save(fig, out, stem)


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "spq14"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    inc = g1.read_included(base)
    ans = answers(base)
    rows = []
    for _, s in inc.iterrows():
        a = ans.get(s["bib_key"], "")
        rows.append(dict(study_id=s["study_id"], bib_key=s["bib_key"],
                         source="snowballing" if str(s["study_id"]).startswith("S") else "database",
                         spq14_input=code_input(a, s["bib_key"]),
                         spq14_conditioning="; ".join(code_cond(a)) or "None reported",
                         spq14_answer=a))
    with open(base / CODING_REL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    n = len(rows)
    print("INPUT")
    for k, v in Counter(r["spq14_input"] for r in rows).most_common():
        print(f"  {k}: {v} ({100 * v / n:.1f}%)")
    print("CONDITIONING (all | database)")
    db = [r for r in rows if r["source"] == "database"]
    for c, _ in CONDS:
        a1 = sum(c in r["spq14_conditioning"] for r in rows); a2 = sum(c in r["spq14_conditioning"] for r in db)
        print(f"  {c}: {a1} ({100*a1/n:.1f}%) | {a2}/{len(db)}")
    plot(rows, out, "SPQ14_input_representation_260")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    main()
