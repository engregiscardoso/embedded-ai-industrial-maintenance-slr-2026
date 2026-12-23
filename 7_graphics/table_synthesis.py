# -*- coding: utf-8 -*-
"""
table_synthesis.py - tabela de sintese SPQ1-SPQ5 (tab:comparative_analysis_edge_ai)

Gera a tabela LaTeX a partir das codificacoes estudo a estudo em
7_graphics/coding/ (spq1..spq5), para que cada numero da tabela seja
rastreavel ate a matriz de codificacao. Um estudo entra em todas as linhas de
hardware que usou; os numeros entre parenteses sao estudos dentro da linha.
Tambem imprime os resumos da SPQ5 e atualiza a matriz (coding_matrix.py).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

import graphics_stq1 as g1
import coding_matrix as cm

C = "7_graphics/coding/"
ROWS = [  # (rotulo na tabela, categorias SPQ1)
    ("MCUs and embedded controllers", ["STM32", "ESP32", "Other MCUs, DSPs, and smart sensors"]),
    ("Raspberry Pi", ["Raspberry Pi"]),
    ("NVIDIA Jetson", ["NVIDIA Jetson"]),
    ("FPGAs", ["FPGAs and FPGA SoCs"]),
    ("Other SBCs/SoC boards", ["Other SBCs and SoC boards"]),
    ("PCs/gateways, accelerators, phones", ["Edge computers, gateways, and servers",
                                            "ASICs, NPUs, and AI accelerators", "Smartphones"]),
]
SHORT = {  # rotulos curtos para a tabela
    "Convolutional neural networks": "CNN", "Classical machine learning": "classical ML",
    "MLPs and shallow neural networks": "MLP", "Autoencoders": "autoencoders",
    "Recurrent and hybrid CNN-RNN networks": "recurrent",
    "Transformers, graph, and state-space models": "Transformers",
    "Probabilistic, spiking, and other models": "spiking/other",
    "TensorFlow/Keras": "TensorFlow/Keras", "PyTorch": "PyTorch",
    "TensorFlow Lite/LiteRT": "TFLite/LiteRT", "ONNX/TensorRT/OpenVINO/RKNN": "ONNX/TensorRT/RKNN",
    "STM32Cube.AI and other MCU vendor tools": "STM32Cube.AI and vendor tools",
    "FPGA design tools (Vivado, Vitis, HLS, HDL)": "Vivado/Vitis/HLS/HDL",
    "MATLAB/LabVIEW": "MATLAB", "scikit-learn/boosting libraries": "scikit-learn/boosting",
    "Lightweight C/MicroPython libraries": "C/MicroPython libraries", "Edge Impulse": "Edge Impulse",
    "Quantization and fixed-point arithmetic": "quantization/fixed-point",
    "Lightweight architecture design or search": "lightweight design",
    "Input and data reduction": "input reduction",
    "Deployment toolchains and compilers": "toolchains",
    "Hardware-level acceleration": "hardware-level design",
    "Knowledge distillation": "distillation", "Pruning and sparsification": "pruning",
    "System-level strategies": "system-level",
}
NONE = {"Not reported", "None reported"}


def load(base: Path) -> pd.DataFrame:
    r = lambda f: pd.read_csv(base / C / f, encoding="utf-8-sig", dtype=str)
    d = (r("spq1_hardware_coding.csv")[["bib_key", "spq1_hardware_categories"]]
         .merge(r("spq2_architecture_coding.csv")[["bib_key", "spq2_training_location"]], on="bib_key")
         .merge(r("spq3_tools_coding.csv")[["bib_key", "spq3_tool_categories"]], on="bib_key")
         .merge(r("spq4_models_coding.csv")[["bib_key", "spq4_model_family"]], on="bib_key")
         .merge(r("spq5_optimization_coding.csv")[["bib_key", "spq5_strategies"]], on="bib_key"))
    assert len(d) == 260 and sorted(d.bib_key) == sorted(g1.read_included(base).bib_key)
    return d


def top(s: pd.Series, k: int, multi: bool) -> str:
    v = (s.str.split(";").explode().str.strip() if multi else s).value_counts()
    v = v[[i for i in v.index if i not in NONE]].head(k)
    return ", ".join(f"{SHORT.get(i, i)} ({n})" for i, n in v.items())


def build_table(d: pd.DataFrame) -> str:
    lines = []
    for label, cats in ROWS:
        s = d[d.spq1_hardware_categories.map(lambda x: any(c in x.split("; ") or c in x for c in cats))]
        tr = s.spq2_training_location
        edge = tr.isin(["On the edge device", "Federated (edge devices + aggregator)"]).sum()
        train = (f"{(tr.str.startswith('Off-device')).sum()} / {(tr == 'Cloud').sum()} / "
                 f"{edge} / {(tr == 'Not reported').sum()}")
        lines.append(f"{label} & {len(s)} & {top(s.spq4_model_family, 3, False)} & "
                     f"{top(s.spq3_tool_categories, 3, True)} & "
                     f"{top(s.spq5_strategies, 3, True)} & {train} \\\\")
    body = "\n".join(lines)
    return r"""\begin{table*}[!t]
\centering
\caption{\hl{Cross-tabulation of hardware (SPQ1), training location (SPQ2), tools (SPQ3), main model family (SPQ4), and optimization strategies (SPQ5) in the 260 included studies. A study appears in every hardware row it used; numbers in parentheses are studies within the row, and only the three most frequent categories are listed. NR = not reported.}}
\label{tab:comparative_analysis_edge_ai}
\scriptsize
\begin{tabularx}{\textwidth}{>{\raggedright\arraybackslash}p{2.3cm} r X X X >{\centering\arraybackslash}p{2.2cm}}
\toprule
\textbf{Hardware (SPQ1)} & \textbf{n} & \textbf{Main model families (SPQ4)} & \textbf{Main tools (SPQ3)} & \textbf{Main optimizations (SPQ5)} & \textbf{Training: off-device / cloud / edge / NR (SPQ2)} \\
\midrule
""" + body + r"""
\bottomrule
\end{tabularx}
\end{table*}
"""


def main():
    try:
        here = Path(__file__).resolve().parent
    except NameError:
        here = Path.cwd()
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(here.parent))
    ap.add_argument("--out", default=str(here / "synthesis"))
    args, _ = ap.parse_known_args()
    base, out = Path(args.base), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    d = load(base)
    tex = build_table(d)
    (out / "tab_synthesis_spq1_5.tex").write_text(tex, encoding="utf-8")
    print(tex)
    s5 = d.spq5_strategies.str.split(";").map(lambda l: [x.strip() for x in l])
    print("SPQ5:", s5.explode().value_counts().to_dict())
    print("SPQ5 com estrategia:", (~s5.map(lambda l: l == ["None reported"])).sum())
    cm.build(base)


if __name__ == "__main__":
    main()
