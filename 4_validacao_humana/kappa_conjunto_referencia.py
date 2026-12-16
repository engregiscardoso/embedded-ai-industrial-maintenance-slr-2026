"""Agreement (Cohen's kappa) between the pipeline and the authors on the reference set.

Read-only: it reads `Final Analysis.xlsx` and `validacao_complementar_sorteados.csv` and writes nothing.

Reference set (99 reports): records with `Validação humana` = `Sim`, minus the 163 records of the complementary
sample (CSV) and minus `Nº` 1176 (marked later, after the kappa was computed).
Authors' decision: eligible when the decision column starts with `Y`.
Pipeline decision for a configuration: include only if the title and abstract filter has >= 2 approvals AND the
full-text decision of the configuration is `Y`. Records that did not reach the full text count as excluded.

Usage (from inside `4_validacao_humana/`):
    python kappa_conjunto_referencia.py
    python kappa_conjunto_referencia.py "..\\Final Analysis.xlsx"
"""
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
XLSX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "Final Analysis.xlsx"
CSV = HERE / "validacao_complementar_sorteados.csv"
ADDED_LATER = {1176}

df = pd.read_excel(XLSX)
complementary = set(pd.read_csv(CSV, sep=";", encoding="utf-8-sig")["Nº"].astype(int))
ref = df[(df["Validação humana"] == "Sim") & ~df["Nº"].isin(complementary | ADDED_LATER)].copy()

human = ref["Validação humana - decisão do autor (Incluir/Excluir)"].astype(str).str.startswith("Y")
ta = pd.to_numeric(ref["Abstract and Title Filter"], errors="coerce").fillna(0) >= 2
ft_cols = {"Claude": "API Claude (full text)", "GPT": "API GPT (full text)", "Grok": "API Grok (full text)"}
ft_votes = sum((ref[c] == "Y").astype(int) for c in ft_cols.values())

configs = {"Title/abstract majority only": ta}
configs.update({f"TA majority + {m} full text": ta & (ref[c] == "Y") for m, c in ft_cols.items()})
configs["TA majority + full-text majority"] = ta & (ft_votes >= 2)


def kappa(pred, truth):
    tp = int((pred & truth).sum()); fp = int((pred & ~truth).sum())
    fn = int((~pred & truth).sum()); tn = int((~pred & ~truth).sum())
    n = tp + fp + fn + tn
    po = (tp + tn) / n
    pe = ((tp + fp) * (tp + fn) + (fn + tn) * (fp + tn)) / n ** 2
    return dict(TP=tp, FP=fp, FN=fn, TN=tn, sens=tp / (tp + fn), spec=tn / (tn + fp),
                prec=tp / (tp + fp) if tp + fp else float("nan"), kappa=(po - pe) / (1 - pe))


print(f"Reference set: {len(ref)} reports ({int(human.sum())} eligible, {int((~human).sum())} ineligible)\n")
out = pd.DataFrame({name: kappa(pred, human) for name, pred in configs.items()}).T
out[["TP", "FP", "FN", "TN"]] = out[["TP", "FP", "FN", "TN"]].astype(int)
print(out.to_string(float_format=lambda v: f"{v:.2f}"))
