"""SPQ10 - Evaluation metrics (260 estudos).
Script novo (graphics.py antigo intacto). Nao gera figura: codifica a resposta SPQ10
em familias de metricas (multi-rotulo; expressoes regulares abaixo, com remocao de
oracoes negativas do tipo 'no energy metric'), revisadas por amostragem.
Latencia e energia sao unidas as marcacoes da SPQ6 (mesmo conjunto de estudos).
Grava 7_graphics/coding/spq10_metrics_coding.csv e atualiza a matriz.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
import graphics_stq1 as g1
CATS=[
("Accuracy", r"accura|classification error|error rate|recognition rate|correct"),
("Precision, recall, or F1", r"precision|recall|f1|f-score|f-measure|sensitivity|specificity|\btpr\b|\btnr\b|detection rate|true positive|kappa|mcc\b|matthews|g-mean"),
("Confusion matrix", r"confusion"),
("ROC or PR AUC", r"\bauc\b|roc|auprc|pr-auc|area under"),
("Regression or prognostic error", r"rmse|\bmae\b|mse\b|r²|r2\b|r\^2|mape|phm|nasa score|scoring function|rul error|prognos|\bscore\b(?! ?\()"),
("Detection or segmentation metrics", r"map@|\bmap \(|\bmap,|mean average precision|\biou\b"),
("Operational alarm metrics", r"false[- ]?(alarm|positive|negative)|lead time|missed|warning time|alarm|detection delay|time to detect|early warning"),
("Latency, execution time, or throughput", r"latenc|inference time|execution time|processing time|response time|diagnosis time|run ?time|computation time|computing time|\bfps\b|throughput|clock cycles|cycles|speed|time per|ms\b|samples/s|real-time|frame rate|detection time|delay"),
("Memory or model size", r"memory|model size|\bram\b|flash|footprint|storage|\bkb\b|\bmb\b|size"),
("Parameters, FLOPs, or MACs", r"param|flop|\bmacs?\b|operations|multipl"),
("Hardware resource utilization", r"\bcpu\b|gpu (use|util|load)|utili[sz]ation|resource (use|usage|utili|consumption)|\blut|\bdsp\b|\bbram\b|flip-?flop|slice|hardware resources|resource use|area"),
("Energy or power", r"energ|power|battery|\bmw\b|\bw\b|joule|\bmj\b|µj|current consumption"),
("Communication metrics", r"bandwidth|uplink|message count|traffic|payload|transmi|network|communication|packet|data volume|data reduction"),
("Training or search time", r"training time|train time|search time|time per epoch|training cost|convergence time|training duration"),
("Robustness evaluation", r"robust|noise (test|level|injection|condition)|\bsnr\b|cross-(domain|load|condition|machine|dataset)|unseen|transfer task|generaliz"),
("Repeated runs or cross-validation", r"fold|cross-validation|cross validation|repeated|runs\b|seeds?\b|± ?\d|std|standard deviation|confidence interval|statistical test|t-test|wilcoxon|mean of \d"),
]
NEG = r"\bno (latency|energy|power|accuracy|timing|on-device|numerical|real|[a-z/ ]{0,30}metric|statistic|repeated|measure)|\bnot (measured|reported|evaluated|given|provided)|without|only in (the )?(abstract|introduction)|given only"


def clean(a):
    """Drop clauses that state a metric was NOT used."""
    parts = re.split(r"(?<=[;.])\s+|\s+—\s+", a)
    return " ".join(x for x in parts if not re.search(NEG, x.lower()))


def code(a):
    s=a.lower().strip()
    if s in ('','na','n/a','not reported.','not reported'): return ['Not reported']
    s=clean(s)
    out=[n for n,p in CATS if re.search(p,s)]
    return out or ['Other']

# Correcoes manuais conferidas no artigo (23/12/2026). Ringler_2023: a resposta lista
# acuracia, sensibilidade, precisao, F1 e matriz de confusao, mas a oracao foi
# descartada pela regra NEG por conter "without GPU". kim2024unsupervised: o artigo
# reporta precisao, recall e acuracia (eq. 10-12; todas iguais a 1 no limiar escolhido),
# mas a resposta da extracao diz so "detection performance".
MANUAL_ADD = {
    "Ringler_2023": ["Accuracy", "Precision, recall, or F1", "Confusion matrix"],
    "kim2024unsupervised": ["Accuracy", "Precision, recall, or F1"],
}

OUT = "7_graphics/coding/spq10_metrics_coding.csv"
SPQ6 = "7_graphics/coding/spq6_benefits_coding.csv"
LAT, EN = "Latency, execution time, or throughput", "Energy or power"


def answers(base: Path) -> dict:
    ws = openpyxl.load_workbook(base / "SPQ_Full_Text.xlsx", read_only=True)["SPQ Answers"]
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[2] != "Y" or not r[1]:
            continue
        m = re.search(r"\\cite\{([^}]+)\}", str(r[1]))
        if m:
            out[m.group(1)] = str(r[13] or "")
    return out


def run(base: Path) -> None:
    inc = g1.read_included(base)
    ans = answers(base)
    with open(base / SPQ6, encoding="utf-8-sig") as f:
        s6 = {r["bib_key"]: r for r in csv.DictReader(f)}
    order = [n for n, _ in CATS]
    rows = []
    for _, s in inc.iterrows():
        k = s["bib_key"]; c = code(ans.get(k, ""))
        if s6[k]["spq6_latency_reported"] == "Y" and LAT not in c: c.append(LAT)
        if s6[k]["spq6_energy_reported"] == "Y" and EN not in c: c.append(EN)
        c += [x for x in MANUAL_ADD.get(k, []) if x not in c]
        c = [x for x in order if x in c] or [x for x in c if x not in order]
        if len(c) > 1: c = [x for x in c if x not in ("Other", "Not reported")]
        rows.append(dict(study_id=s["study_id"], bib_key=k,
                         spq10_metrics="; ".join(c), spq10_answer=ans.get(k, "")))
    with open(base / OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for n, v in Counter(x for r in rows for x in r["spq10_metrics"].split("; ")).most_common():
        print(f"{n}: {v} ({100*v/len(rows):.1f}%)")
    import coding_matrix as cm
    cm.build(base)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
