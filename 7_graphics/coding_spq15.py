# -*- coding: utf-8 -*-
"""
coding_spq15.py - SPQ15 (types of maintenance), 260 estudos.

Script novo (graphics.py antigo intacto); sem figura (a secao nao tinha). Tres codificacoes:
 - spq15_strategy (categoria unica): estrategia de manutencao abordada;
 - spq15_output (multi-rotulo, herdado da tarefa SPQ4): saida do modelo embarcado;
 - spq15_decision_support (categoria unica): ligacao entre predicao e acao de manutencao,
   lida no texto completo (lista manual; extracoes do snowballing sao curtas, logo limite inferior);
 - spq15_economic_evidence (categoria unica): tipo de evidencia de ganho em parada/custo.
Grava 7_graphics/coding/spq15_maintenance_coding.csv e atualiza a matriz.
"""
from __future__ import annotations

import csv, re, sys
from collections import Counter
from pathlib import Path

import openpyxl
import graphics_stq1 as g1

PRESCRIPTIVE = r"prescripti"
PREVENTIVE = r"preventive|planned maintenance|scheduling"

IMPLEMENTED = {  # mecanismo implementado entre predicao e acao
    "velasco2025interpretable": "Bayesian network identifying variables behind a high fault probability",
    "prakash2025hybrid": "maintenance advisories sent to a dashboard",
    "safiullin2025investigation": "RUL sent to maintenance planning software (REST/OPC UA)",
    "fahmy2026predictive": "cost-informed risk matrix recommending or deferring actions",
    "congzhong2025research": "LLM with retrieval generating repair plans (cloud layer)",
    "an2023edge": "diagnosis coupled to fault-tolerant motor control",
}
DESCRIBED = {  # ligacao apenas descrita, sem avaliacao
    "Montes_S_nchez_2025": "unvalidated replacement protocol",
    "venkateswarlu2025hybrid": "digital twin generating preventive actions, not evaluated",
    "chen2025uav": "maintenance planned from corrosion-rate trends, not evaluated",
    "kim2025edge": "preventive maintenance optimization claimed, not evaluated",
    "delafuente2025enhancing": "prescriptive maintenance discussed in a maturity model",
}
ECON = {  # evidencia de ganho em parada ou custo
    "senthilkumar2025ai": "Estimate from assumed parameters", "safiullin2025investigation": "Estimate from assumed parameters",
    "kim2025edge": "Estimate from assumed parameters", "prakash2025hybrid": "Estimate from assumed parameters",
    "mayaluri2025computational": "Estimate from assumed parameters", "kadechkar2025connected": "Cited from literature",
    "xu2026multimodal": "Before-after observation of a deployment", "congzhong2025research": "Before-after observation of a deployment",
    "fahmy2026predictive": "Before-after observation of a deployment",
}
CODING_REL = "7_graphics/coding/spq15_maintenance_coding.csv"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[18] or "")
    return out


def strategy(a, k):
    s = a.lower()
    if re.search(PRESCRIPTIVE, s) or k in IMPLEMENTED and k in ("fahmy2026predictive", "congzhong2025research"):
        return "Predictive, with prescriptive elements"
    if re.search(PREVENTIVE, s) and not re.search(r"vs\.? (reactive and |corrective and )?preventive|contrasting|replace preventive|also discusses", s):
        return "Predictive, supporting preventive scheduling"
    return "Predictive only"


def main():
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    inc = g1.read_included(base)
    ans = answers(base)
    t4 = {r["bib_key"]: r["spq4_task"] for r in csv.DictReader(open(base / "7_graphics/coding/spq4_models_coding.csv", encoding="utf-8-sig"))}
    rows = []
    for _, s in inc.iterrows():
        k = s["bib_key"]; a = ans.get(k, "")
        ds = ("Implemented: " + IMPLEMENTED[k]) if k in IMPLEMENTED else (("Described only: " + DESCRIBED[k]) if k in DESCRIBED else "None reported")
        rows.append(dict(study_id=s["study_id"], bib_key=k, spq15_strategy=strategy(a, k), spq15_output=t4.get(k, ""),
                         spq15_decision_support=ds, spq15_economic_evidence=ECON.get(k, "None reported"), spq15_answer=a))
    with open(base / CODING_REL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for col in ("spq15_strategy", "spq15_economic_evidence"):
        print(col, Counter(r[col] for r in rows).most_common())
    print("decision", Counter(r["spq15_decision_support"].split(":")[0] for r in rows))
    out = Counter()
    for r in rows:
        for t in r["spq15_output"].split("; "):
            out[t] += 1
    print("output", out.most_common())
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    main()
