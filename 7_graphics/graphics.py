from collections import Counter
import csv
from matplotlib.ticker import MaxNLocator
from openpyxl.styles import Alignment
from openpyxl import Workbook, load_workbook
from pathlib import Path
import re
import numpy as np
import matplotlib.pyplot as plt

# =========================
# PADRÃO GLOBAL DE FIGURAS
# =========================
FIG_SIZE = (10, 9)
FONT_SIZE = 16
DPI = 300
START_ANGLE = 90

plt.rcParams.update({
    "font.size": FONT_SIZE,
    "font.family": "serif"
})

# =========================
# PALETA NEUTRA PADRÃO
# =========================
BASE_COLORS = [
    "#9FB3C8",  # soft blue-gray
    "#AFC9A6",  # muted green
    "#E7C693",  # soft beige
    "#C4B2CC",  # light muted purple
    "#E6A8A1",  # soft muted rose
    "#BFC7C9",  # soft gray-blue
    "#D9D9D9"   # light gray
]

# =========================
# FUNÇÃO DE PORCENTAGEM
# =========================


def autopct_format(values):
    def inner(pct):
        total = sum(values)
        absolute = int(round(pct * total / 100.0))
        return f"{pct:.1f}%\n n={absolute}"
    return inner


# =========================
# FUNÇÃO PADRÃO PARA PLOTAR
# =========================


def plot_pie(labels, counts, filename, colors=None, startangle=START_ANGLE,
             small_threshold=8.0, label_gap=0.17):
    if colors is None:
        colors = BASE_COLORS[:len(labels)]

    fig, ax = plt.subplots(figsize=FIG_SIZE)

    wedges, texts, autotexts = ax.pie(
        counts,
        labels=labels,
        colors=colors,
        autopct=autopct_format(counts),
        startangle=startangle,
        counterclock=False,
        wedgeprops={"linewidth": 1, "edgecolor": "white"},
        textprops={"fontsize": FONT_SIZE},
    )

    # small slices: hide default label/% and redraw them with a leader line
    total = sum(counts)
    small = []
    for w, t, at, c in zip(wedges, texts, autotexts, counts):
        if 100 * c / total < small_threshold:
            ang = np.deg2rad((w.theta1 + w.theta2) / 2)
            lab = t.get_text().replace("\n", " ")
            pct = at.get_text().replace("\n", " ")
            small.append((np.cos(ang), np.sin(ang), f"{lab} ({pct})"))
            t.set_visible(False)
            at.set_visible(False)

    for side in (1, -1):  # right / left of the pie
        items = sorted([s for s in small if (s[0] >= 0) == (side == 1)],
                       key=lambda s: -s[1])
        ys = []
        for _, y, _ in items:
            ty = 1.25 * y
            if ys and ys[-1] - ty < label_gap:   # push down to avoid overlap
                ty = ys[-1] - label_gap
            ys.append(ty)
        for (x, y, txt), ty in zip(items, ys):
            ax.annotate(txt, xy=(x, y), xytext=(side * 1.45, ty),
                        fontsize=FONT_SIZE, ha="left" if side == 1 else "right",
                        va="center",
                        arrowprops=dict(arrowstyle="-", color="0.35", lw=0.9,
                                        connectionstyle="angle,angleA=0,angleB=90,rad=0",
                                        shrinkA=0, shrinkB=0))

    ax.axis("equal")
    plt.tight_layout()
    plt.savefig(filename, dpi=DPI, bbox_inches="tight")
    plt.show()

# =========================================================
# 1) Distribution of industrial applications
# =========================================================


ax.xaxis.set_major_locator(MaxNLocator(integer=True))

labels = [
    "Electric motors",
    "Machine tools / manufacturing",
    "Rolling bearings",
    "Gearboxes / rotating machinery",
    "Pumps / compressors",
    "Other systems",
    "Power electronics",
    "Mobile machinery"
]
counts = [13, 11, 10, 7, 7, 3, 2, 2]

plot_barh(labels, counts, "Distribution of industrial applications.png")


def plot_barh(labels, counts, filename, n_studies=55, color=None,
              figsize=(7, 4.8), xlabel="Number of studies", bottom_label=None):
    """Horizontal bars sorted by count; each bar shows n (% of n_studies).
    bottom_label: optional label kept as the last bar (e.g. "Not specified")."""
    if color is None:
        color = BASE_COLORS[0]
    pairs = sorted(zip(labels, counts), key=lambda p: p[1])   # largest on top
    if bottom_label is not None:
        pairs = ([p for p in pairs if p[0] == bottom_label]
                 + [p for p in pairs if p[0] != bottom_label])
    labs = [p[0] for p in pairs]
    vals = [p[1] for p in pairs]

    fig, ax = plt.subplots(figsize=figsize)
    ax.barh(labs, vals, color=color, edgecolor="white", height=0.65)
    for i, v in enumerate(vals):
        ax.text(v + 0.3, i, f"{v} ({100 * v / n_studies:.1f}%)",
                va="center", fontsize=FONT_SIZE - 1)
    ax.set_xlabel(f"{xlabel} (n = {n_studies})", fontsize=FONT_SIZE)
    ax.tick_params(axis="y", labelsize=FONT_SIZE, length=0)
    ax.tick_params(axis="x", labelsize=FONT_SIZE - 1)
    ax.set_xlim(0, max(vals) * 1.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.xaxis.grid(True, color="#e6e6e6", linewidth=0.8)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.savefig(filename, dpi=DPI, bbox_inches="tight")
    plt.show()


# =========================================================
# 2) Distribution of physical signals and sensor types
# =========================================================
labels = [
    "Vibration / inertial",
    "Temperature / humidity",
    "Electrical (current, voltage, power)",
    "Process variables (pressure, flow,\nspeed, load, CAN telemetry)",
    "Acoustic",
    "Images (optical, video, thermal)",
    "Other mechanical (strain, magnetic field)",
    "Not specified"
]
counts = [37, 17, 16, 11, 8, 3, 2, 2]

plot_barh(labels, counts,
          "Distribution of physical signals and sensor types.png")

# =========================================================
# 3) Distribution of signal processing and feature extraction
# =========================================================
labels = [
    "Handcrafted features",
    "Raw time-domain signals",
    "Time-frequency images",
    "Multiple representations",
    "Images / video",
    "Not reported",
]
counts = [24, 19, 5, 4, 2, 1]

plot_barh(labels, counts,
          "Distribution of signal processing and feature extraction.png",
          n_studies=55, figsize=(7, 3.8))


# =========================================================
# 4) Distribution of AI techniques and learning algorithms
# =========================================================
labels = [
    "Classical ML\n(SVM/RF/DT/\nKNN/XGBoost)",
    "Deep Learning\n(CNN/LSTM/\nMLP/DNN)",
    "Autoencoders\n(AE/VAE/\nLSTM-AE)",
    "TinyML /\nLightweight\nModels",
    "Emerging AI\n(Transformers/\nFL/SNN/LLMs)",
    "Computer Vision\n(CNN/YOLO/\nU-Net)",
    "Unsupervised /\nClustering"
]

counts = [
    22,
    20,
    10,
    8,
    9,
    6,
    6
]

plot_pie(
    labels=labels,
    counts=counts,
    filename="Distribution of AI techniques and learning algorithms for embedded predictive maintenance.png"
)


# =========================================================
# 5) Distribution of Software Frameworks and Development Tools
# =========================================================
labels = [
    "TensorFlow /\nKeras /\nTF Lite",
    "Scikit-Learn /\nClassical ML",
    "Embedded C /\nMicroPython",
    "STMicroelectronics\n(CubeAI)",
    "MATLAB /\nLabVIEW",
    "Others\n(Niche Tools)"
]

counts = [
    27,  # TensorFlow, TF Lite, TensorFlow Lite Micro, Keras, Edge Impulse, EON Compiler
    13,  # Scikit-Learn, Classical ML, PyTorch, XGBoost
    6,   # C, Genann, micromlgen, MicroPython, ulab
    5,   # CubeAI / STM32Cube.AI
    5,   # MATLAB, Simulink, Classification Learner, LabVIEW
    # ONNX, TensorRT, Vitis AI, OASEES SDK, Azure Custom Vision, Unico-GUI, Docker, OpenVINO...
    14
]

plot_pie(
    labels=labels,
    counts=counts,
    filename="Distribution of Software Frameworks and Development Tools.png"
)


# =========================================================
# 6) Dominant AI Architectures in Embedded Systems
# =========================================================
labels = [
    "Offline training,\nedge inference",
    "Cloud training,\nedge inference",
    "Edge inference,\ntraining not reported",
    "Training and inference\nat the edge",
    "Federated\nedge–cloud learning"
]

counts = [
    # offline (workstation/PC, Edge Impulse, MATLAB, Unico-GUI) + edge inference
    30,
    4,   # cloud training + edge inference
    11,  # edge inference, training location not reported
    # training and inference locally (RPi, gateways, CMAI SoC, on-prem server)
    6,
    4    # federated learning (ESP32-S3, RPi/NUC, RPi/server/VMs, Jetson)
]

plot_pie(
    labels=labels,
    counts=counts,
    filename="Dominant AI Architectures in Embedded Systems.png"
)


# =========================================================
# 7) Hardware platforms executing the AI models (SPQ1, n = 376)
# =========================================================
# Codificação por estudo em spq1_hardware_coding.csv (gerada a partir da
# coluna SPQ1 de SPQ_Full_Text.md/.xlsx). Regras:
# - conta a plataforma em que o modelo foi executado (inferência ou treino
#   no dispositivo), mesmo sem o modelo exato da placa;
# - não conta dispositivos só de aquisição, comunicação ou treino offline,
#   nem plataformas citadas só como candidatas ou trabalho futuro;
# - multirrótulo: um estudo pode ter várias categorias (416 atribuições);
#   percentuais sobre os 376 estudos;
# - "Not specified": plataforma de execução não identificada (44 estudos).
# Resultado esperado: RPi 81, Jetson 62, outros MCUs 48, NS 44, FPGA 42,
# STM32 39, PCs/gateways/servidores 35, ESP32 30, outras SBCs 23,
# aceleradores 9, smartphones/wearables 3.

try:
    HERE = Path(__file__).resolve().parent
except NameError:            # Spyder / execução por células
    HERE = Path.cwd()

HW_SHORT = {   # rótulo no CSV -> rótulo no gráfico
    "Raspberry Pi": "Raspberry Pi",
    "NVIDIA Jetson": "NVIDIA Jetson",
    "Other MCUs, DSPs, and smart sensors": "Other MCUs/DSPs",
    "FPGAs and FPGA SoCs": "FPGAs/FPGA SoCs",
    "STM32": "STM32",
    "Edge computers, gateways, and servers": "PCs/gateways/servers",
    "ESP32": "ESP32",
    "Other SBCs and SoC boards": "Other SBCs/SoCs",
    "ASICs, NPUs, and AI accelerators": "AI accelerators/ASICs",
    "Smartphones and wearables": "Smartphones/wearables",
    "Not specified": "Not specified",
}

with open(HERE / "spq1_hardware_coding.csv", encoding="utf-8-sig") as f:
    hw_rows = list(csv.DictReader(f))
hw_counts = Counter(c.strip() for r in hw_rows
                    for c in r["hardware_categories"].split(";"))
assert len(hw_rows) == 376 and set(hw_counts) <= set(HW_SHORT)

labels = [HW_SHORT[k] for k in HW_SHORT]
counts = [hw_counts[k] for k in HW_SHORT]

plot_barh(labels, counts, "hardware_platforms_376.png",
          n_studies=len(hw_rows), figsize=(7, 4.4),
          bottom_label="Not specified")


# =========================
# PADRÃO GLOBAL (MESMO DOS PIES)
# =========================
FIG_SIZE = (10, 9)
FONT_SIZE = 16
DPI = 300

plt.rcParams.update({
    "font.size": FONT_SIZE,
    "font.family": "serif"
})


# =========================
# DADOS ATUALIZADOS
# =========================
years = [2010, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
counts = [1, 3, 5, 4, 5, 13, 18, 7, 46, 14]

total = sum(counts)
print(total)

# Para mostrar todos os anos no eixo, inclusive o intervalo sem publicações
all_years = list(range(2010, 2027))
count_map = dict(zip(years, counts))
all_counts = [count_map.get(year, 0) for year in all_years]

# =========================
# ESTILO
# =========================
bar_color = "#9FB3C8"  # soft blue-gray

fig, ax = plt.subplots(figsize=FIG_SIZE)

bars = ax.bar(
    all_years,
    all_counts,
    color=bar_color,
    edgecolor="white",
    linewidth=1,
    width=0.78
)

# =========================
# TÍTULOS E EIXOS
# =========================
ax.set_xlabel("Year", fontsize=FONT_SIZE)
ax.set_ylabel("Frequency", fontsize=FONT_SIZE)
# ax.set_title("Distribution by Year of Publication", fontsize=FONT_SIZE, pad=20)

ax.set_xticks(all_years)
ax.set_xticklabels(all_years, rotation=45, ha="right", fontsize=FONT_SIZE - 1)

ax.tick_params(axis="y", labelsize=FONT_SIZE - 1)

# Grid leve como na imagem
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)

# Remover bordas superiores/direitas
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Deixar bordas esquerda/inferior mais discretas
ax.spines["left"].set_color("#666666")
ax.spines["bottom"].set_color("#666666")

# Limite do eixo Y ajustado ao novo valor máximo
ax.set_ylim(0, max(all_counts) + 5)

# =========================
# ANOTAÇÃO DO GAP
# =========================
ax.text(
    2014,
    max(all_counts) * 0.06,
    "Gap in the\npublications",
    ha="center",
    va="bottom",
    fontsize=FONT_SIZE - 2
)

# =========================
# VALORES ACIMA DAS BARRAS
# =========================
for bar, value in zip(bars, all_counts):
    if value > 0:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.6,
            str(value),
            ha="center",
            va="bottom",
            fontsize=FONT_SIZE - 2
        )

# =========================
# EXPORTAÇÃO
# =========================
plt.tight_layout()
plt.savefig("Distribution_by_Year.png", dpi=DPI, bbox_inches="tight")
plt.show()


# =========================
# AUTOMAÇÃO TELA
# =========================


# Configuracao para rodar direto no Spyder.
# Se o arquivo nao estiver na mesma pasta atual do Spyder, coloque o caminho completo.
ARQUIVO_EXCEL = "refs_antigas_novas.xlsx"
ABA = "Final_total_julho_2026"
COLUNA_TITULO = "cite"
COLUNA_RESUMO = "REsumo"
MAX_QUESTOES = 18
GERAR_PDFS = True


def normalize_header(value):
    return str(value or "").strip().lower()


def find_required_column(ws, header_name):
    wanted = normalize_header(header_name)
    for cell in ws[1]:
        if normalize_header(cell.value) == wanted:
            return cell.column

    headers = [str(cell.value) for cell in ws[1] if cell.value]
    raise ValueError(
        f"Coluna obrigatoria nao encontrada: {header_name}. "
        f"Colunas encontradas: {', '.join(headers)}"
    )


def resolve_input_path(input_path):
    path = Path(input_path).expanduser()
    candidates = [path]

    if path.suffix == "":
        candidates.extend([path.with_suffix(".xlsx"),
                          path.with_suffix(".xlsm")])

    try:
        script_dir = Path(__file__).resolve().parent
    except NameError:
        script_dir = Path.cwd()

    for candidate in list(candidates):
        if not candidate.is_absolute():
            candidates.append(script_dir / candidate)

    for candidate in candidates:
        if candidate.exists():
            return candidate.resolve()

    raise FileNotFoundError(
        "Arquivo nao encontrado. Tente colocar o caminho completo em ARQUIVO_EXCEL. "
        f"Valor atual: {input_path}"
    )


def clean_text(value):
    return str(value or "").replace("\r\n", "\n").replace("\r", "\n").strip()


def extract_questions(resumo, max_questions=18):
    text = clean_text(resumo)
    answers = {}

    # Captura marcadores como SPQ1, SPQ 1, QS1, QS 1, SPQ-1, QS:1.
    marker_pattern = re.compile(
        r"\b(SPQ|QS)\s*[-:.]?\s*(1[0-8]|[1-9])\b", re.IGNORECASE)
    matches = list(marker_pattern.finditer(text))

    for index, match in enumerate(matches):
        number = int(match.group(2))
        if number > max_questions:
            continue

        start = match.end()
        end = matches[index + 1].start() if index + \
            1 < len(matches) else len(text)
        answer = text[start:end].strip()
        answer = re.sub(r"^\s*[-:.)]\s*", "", answer)
        answer = keep_only_after_resposta(answer)
        answer = re.sub(r"\n{3,}", "\n\n", answer).strip()

        if answer:
            answers[f"Q{number}"] = answer

    return answers


def extract_question_labels(resumo, max_questions=18):
    text = clean_text(resumo)
    labels = {}

    marker_pattern = re.compile(
        r"\b(SPQ|QS)\s*[-:.]?\s*(1[0-8]|[1-9])\b", re.IGNORECASE)
    matches = list(marker_pattern.finditer(text))

    for index, match in enumerate(matches):
        number = int(match.group(2))
        if number > max_questions:
            continue

        start = match.end()
        end = matches[index + 1].start() if index + \
            1 < len(matches) else len(text)
        block = re.sub(r"^\s*[-:.)]\s*", "", text[start:end].strip())
        label = keep_only_before_resposta(block)

        if label and f"Q{number}" not in labels:
            labels[f"Q{number}"] = label

    return labels


def keep_only_after_resposta(text):
    # Alguns blocos vêm como "Resposta: ..."; nesses casos, guarda só a resposta.
    match = re.search(r"\bresposta\b\s*[-:.)]?\s*", text, flags=re.IGNORECASE)
    if match:
        return text[match.end():].strip()
    return text.strip()


def keep_only_before_resposta(text):
    match = re.search(r"\bresposta\b\s*[-:.)]?\s*", text, flags=re.IGNORECASE)
    if match:
        return text[: match.start()].strip(" \n\t-:.)")
    return ""


def autosize_columns(ws):
    for column_cells in ws.columns:
        column_letter = column_cells[0].column_letter
        max_length = 0

        for cell in column_cells:
            value = str(cell.value or "")
            first_line = value.splitlines()[0] if value else ""
            max_length = max(max_length, len(first_line))

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 2, 10), 60)


def apply_excel_format(ws):
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")


def criar_arquivo_questoes(
    input_path=ARQUIVO_EXCEL,
    sheet_name=ABA,
    title_column=COLUNA_TITULO,
    resumo_column=COLUNA_RESUMO,
    max_questions=MAX_QUESTOES,
):
    input_path = resolve_input_path(input_path)

    wb_in = load_workbook(input_path, data_only=False)
    ws_in = wb_in[sheet_name]

    title_col = find_required_column(ws_in, title_column)
    resumo_col = find_required_column(ws_in, resumo_column)

    wb_out = Workbook()
    ws_out = wb_out.active
    ws_out.title = "questoes_extraidas"

    headers = ["cite"] + [f"Q{i}" for i in range(1, max_questions + 1)]
    ws_out.append(headers)
    rows_for_pdf = []
    question_labels = {}

    for row in range(2, ws_in.max_row + 1):
        title = ws_in.cell(row=row, column=title_col).value
        resumo = ws_in.cell(row=row, column=resumo_col).value

        if not title and not resumo:
            continue

        answers = extract_questions(resumo, max_questions=max_questions)
        labels = extract_question_labels(resumo, max_questions=max_questions)
        question_labels.update(
            {key: value for key, value in labels.items() if key not in question_labels})

        output_row = [
            title] + [answers.get(f"Q{i}", "") for i in range(1, max_questions + 1)]
        ws_out.append(output_row)
        rows_for_pdf.append(
            {"title": str(title or "").strip(), "answers": answers})

    autosize_columns(ws_out)
    apply_excel_format(ws_out)

    output_path = input_path.with_name(
        f"{input_path.stem}_questoes_resumo.xlsx")
    wb_out.save(output_path)

    pdf_dir = None
    if GERAR_PDFS:
        pdf_dir = criar_pdfs_por_questao(
            input_path, rows_for_pdf, question_labels, max_questions)

    print(f"Concluido. Excel salvo em: {output_path}")
    if pdf_dir:
        print(f"PDFs salvos na pasta: {pdf_dir}")
    return output_path


def criar_pdfs_por_questao(input_path, rows_for_pdf, question_labels, max_questions):
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import cm
        from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer
    except ImportError as exc:
        raise ImportError(
            "Para gerar os PDFs, instale o reportlab no mesmo Python do Spyder: pip install reportlab"
        ) from exc

    pdf_dir = input_path.with_name(f"{input_path.stem}_pdfs_questoes")
    pdf_dir.mkdir(exist_ok=True)

    styles = getSampleStyleSheet()
    question_style = ParagraphStyle(
        "QuestionTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        spaceAfter=12,
        textColor=colors.HexColor("#1F2937"),
    )
    article_style = ParagraphStyle(
        "ArticleTitle",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=13,
        spaceBefore=8,
        spaceAfter=4,
        textColor=colors.HexColor("#111827"),
    )
    answer_style = ParagraphStyle(
        "Answer",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=13,
        spaceAfter=9,
        textColor=colors.HexColor("#374151"),
    )
    empty_style = ParagraphStyle(
        "Empty",
        parent=styles["BodyText"],
        fontName="Helvetica-Oblique",
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#6B7280"),
    )

    for question_number in range(1, max_questions + 1):
        question_key = f"Q{question_number}"
        question_text = question_labels.get(question_key) or question_key
        pdf_path = pdf_dir / f"{question_key}.pdf"

        doc = SimpleDocTemplate(
            str(pdf_path),
            pagesize=A4,
            rightMargin=1.7 * cm,
            leftMargin=1.7 * cm,
            topMargin=1.5 * cm,
            bottomMargin=1.5 * cm,
            title=question_text[:120],
        )

        story = [Paragraph(escape_xml(question_text),
                           question_style), Spacer(1, 0.2 * cm)]
        count_answers = 0

        for item in rows_for_pdf:
            answer = item["answers"].get(question_key, "").strip()
            if not answer:
                continue

            count_answers += 1
            title = item["title"] or "Sem cite"
            story.append(Paragraph(escape_xml(title), article_style))
            story.append(Paragraph(format_answer(answer), answer_style))

        if count_answers == 0:
            story.append(
                Paragraph("Nenhuma resposta encontrada para esta questao.", empty_style))

        doc.build(story)

    return pdf_dir


def escape_xml(value):
    return (
        str(value or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def format_answer(value):
    text = escape_xml(value)
    text = re.sub(r"\n{2,}", "<br/><br/>", text)
    text = text.replace("\n", "<br/>")
    return text


if __name__ == "__main__":
    criar_arquivo_questoes()
