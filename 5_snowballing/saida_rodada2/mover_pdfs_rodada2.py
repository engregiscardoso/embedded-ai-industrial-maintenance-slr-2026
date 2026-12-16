r"""Move os PDFs da rodada 2 do snowballing da pasta Downloads para snowballing_pdfs.

- Arquivos "Sxxxxx - titulo.pdf" sao movidos como estao.
- PDFs da MDPI (ex.: sensors-20-00823.pdf) sao renomeados para "Sxxxxx - titulo.pdf".
- Copias duplicadas do Chrome ("... (1).pdf") sao ignoradas.
- Ao final grava saida_rodada2/status_downloads_rodada2.csv com baixado/faltando
  para os artigos com 2 ou mais votos Y (Claude, GPT e Grok).

Uso (dentro de Final/5_snowballing):
    ..\..\.venv\Scripts\python.exe saida_rodada2\mover_pdfs_rodada2.py
    ..\..\.venv\Scripts\python.exe saida_rodada2\mover_pdfs_rodada2.py --downloads "C:\caminho\Downloads"
"""
import argparse, csv, re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent            # saida_rodada2
DEST = HERE.parent / "snowballing_pdfs"
LISTAS = [HERE / "baixar_rodada2_claude_gpt.csv", HERE / "baixar_rodada2_novos_grok.csv"]
OUTROS = {"ubicomm_2020_1_10_18001.pdf": "S00790"}  # baixados com o nome do site
MDPI = [["S00563", "sensors", 12, 11989, "S00563 - smart sensor for online detection of multiple-combined faults in vsd-fed induction motors.pdf"], ["S00595", "sensors", 20, 823, "S00595 - a real-time fault early warning method for a high-speed emu axle box bearing.pdf"], ["S00612", "sensors", 20, 6886, "S00612 - deep learning-based bearing fault diagnosis method for embedded systems.pdf"], ["S00615", "applsci", 11, 1251, "S00615 - a fault diagnosis and visualization method for high-speed train based on edge and cloud collaboration.pdf"], ["S00620", "sensors", 21, 4805, "S00620 - outliernets highly compact deep autoencoder network architectures for on-device acoustic anomaly detection.pdf"], ["S00665", "sensors", 23, 7546, "S00665 - a low complexity rolling bearing diagnosis technique based on machine learning and smart preprocessing.pdf"], ["S00699", "applsci", 14, 9439, "S00699 - ai-driven predictive maintenance in modern maritime transport—enhancing operational efficiency and reliability.pdf"], ["S00720", "electronics", 14, 2061, "S00720 - large language models for predictive maintenance in the leather tanning industry multimodal anomaly detection in compressors.pdf"], ["S00730", "sensors", 25, 5797, "S00730 - an explainable deep learning-based predictive maintenance solution for air compressor condition monitoring.pdf"], ["S00746", "applsci", 10, 5933, "S00746 - real-time and robust hydraulic system fault detection via edge computing.pdf"], ["S00748", "sensors", 22, 5296, "S00748 - lightfd real-time fault diagnosis with edge intelligence for power transformers.pdf"], ["S00756", "entropy", 27, 403, "S00756 - explainable fault classification and severity diagnosis in rotating machinery using kolmogorov–arnold networks.pdf"], ["S00780", "sensors", 20, 1477, "S00780 - smart-sensor for the automatic detection of electromechanical faults in induction motors based on the transient stray flux analysis.pdf"], ["S00805", "sensors", 22, 586, "S00805 - providing fault detection from sensor data in complex machines that build the smart city.pdf"], ["S00816", "sensors", 22, 3997, "S00816 - fast fault diagnosis in industrial embedded systems based on compressed sensing and deep kernel extreme learning machines.pdf"], ["S00831", "processes", 11, 668, "S00831 - a tool condition monitoring system based on low-cost sensors and an iot platform for rapid deployment.pdf"], ["S00834", "applsci", 13, 4192, "S00834 - motor on-line fault diagnosis method research based on 1d-cnn and multi-sensor information.pdf"], ["S00846", "entropy", 25, 1188, "S00846 - analysis of vibration signals based on machine learning for crack detection in a low-power wind turbine.pdf"], ["S00853", "energies", 16, 7340, "S00853 - a low-cost microcontroller-based normal and abnormal conditions classification model for induction motors using self-organizing feature maps (sofm).pdf"], ["S00873", "sensors", 24, 2653, "S00873 - fpga-microprocessor based sensor for faults detection in induction motors using time-frequency and machine learning methods.pdf"], ["S00896", "electronics", 13, 3081, "S00896 - effimultiorthobearnet an efficient lightweight architecture for bearing fault diagnosis.pdf"], ["S00897", "sensors", 24, 5156, "S00897 - edge computing and fault diagnosis of rotating machinery based on mobilenet in wireless sensor networks for mechanical vibration.pdf"], ["S00909", "sensors", 24, 6416, "S00909 - data poisoning attack against neural network-based on-device learning anomaly detector by physical attacks on sensors.pdf"], ["S00913", "electronics", 13, 3946, "S00913 - motor fault diagnosis and detection with convolutional autoencoder (cae) based on analysis of electrical energy data.pdf"], ["S00931", "sensors", 25, 9, "S00931 - a deployment method for motor fault diagnosis application based on edge intelligence.pdf"], ["S00946", "electronics", 14, 925, "S00946 - defect detection in freight trains using a lightweight and effective multi-scale fusion framework with knowledge distillation.pdf"], ["S00958", "applsci", 15, 4579, "S00958 - a lightweight fault diagnosis with domain adaptation for defected bearings.pdf"], ["S00959", "machines", 13, 357, "S00959 - streamlined bearing fault detection using artificial intelligence in permanent magnet synchronous motors.pdf"], ["S00964", "BDCC", 9, 121, "S00964 - edge vs. cloud empirical insights into data-driven condition monitoring.pdf"], ["S01024", "applsci", 15, 12431, "S01024 - transformer attention-guided dual-path framework for bearing fault diagnosis.pdf"], ["S01037", "technologies", 13, 534, "S01037 - unsupervised real-time anomaly detection in hydropower systems via time series clustering and autoencoders.pdf"], ["S01079", "applsci", 16, 2689, "S01079 - a low-cost predictive maintenance system for co2 laser cutting machines based on multi-sensor data and supervised machine learning.pdf"], ["S01092", "sensors", 26, 2063, "S01092 - edge intelligence-driven bearing fault diagnosis a lightweight anti-noise diagnostic framework.pdf"], ["S01127", "machines", 14, 689, "S01127 - relation knowledge-guided federated model compression for rare-fault preservation in motor fault diagnosis.pdf"], ["S01136", "sustainability", 18, 6641, "S01136 - a resource-aware method for evaluating ai models in data streaming systems for predictive maintenance.pdf"], ["S01164", "sensors", 26, 5125, "S01164 - a cpu–npu heterogeneous edge fault diagnosis framework for industrial sensor data.pdf"], ["S01181", "sensors", 26, 5861, "S01181 - frequency-aware lightweight convolutional neural network for edge-enabled intelligent bearing fault diagnosis and health management.pdf"], ["S01221", "computers", 15, 784, "S01221 - secure edge-ai sensing on an fpga soc lightweight ascon authentication of model updates and interface-bound inference for bearing-fault detection.pdf"], ["S00576", "BDCC", 2, 30, "S00576 - an experimental evaluation of fault diagnosis from imbalanced and incomplete data for smart semiconductor manufacturing.pdf"], ["S00582", "applsci", 9, 1823, "S00582 - a deep learning method for bearing fault diagnosis through stacked residual dilated convolutions.pdf"], ["S00593", "sensors", 20, 571, "S00593 - predictive maintenance of boiler feed water pumps using scada data.pdf"], ["S00649", "electronics", 11, 4110, "S00649 - a lightweight bearing fault diagnosis method based on multi-channel depthwise separable convolutional neural network.pdf"], ["S00674", "electronics", 13, 438, "S00674 - comparative analysis of machine learning models for predictive maintenance of ball bearing systems.pdf"], ["S00677", "energies", 17, 781, "S00677 - a novel data-driven approach for predicting the performance degradation of a gas turbine.pdf"], ["S00707", "applsci", 15, 1457, "S00707 - an analytical benchmark of feature selection techniques for industrial fault classification leveraging time-domain features.pdf"], ["S00797", "processes", 9, 1450, "S00797 - evaluation of one-class classifiers for fault detection mahalanobis classifiers and the mahalanobis–taguchi system.pdf"], ["S00820", "entropy", 24, 1277, "S00820 - research on the rapid diagnostic method of rolling bearing fault based on cloud–edge collaboration.pdf"], ["S00862", "actuators", 12, 466, "S00862 - bearing fault diagnosis method based on adversarial transfer learning for imbalanced samples of portal crane drive motor.pdf"], ["S00923", "engproc", 79, 36, "S00923 - gearbox fault diagnosis using industrial machine learning techniques.pdf"], ["S00930", "sensors", 24, 8157, "S00930 - a lightweight and small sample bearing fault diagnosis algorithm based on probabilistic decoupling knowledge distillation and meta-learning.pdf"], ["S00945", "actuators", 14, 113, "S00945 - multi-signal induction motor broken rotor bar detection based on merged convolutional neural network.pdf"], ["S00960", "applsci", 15, 4902, "S00960 - hfdf-effnetv2 a lightweight, noise-robust model for fault diagnosis in rolling bearings.pdf"], ["S01032", "sensors", 25, 7656, "S01032 - a knowledge-guide data-driven model with selective wavelet kernel fusion neural network for gearbox intelligent fault diagnosis.pdf"], ["S01043", "electronics", 15, 79, "S01043 - a deepwalk graph embedding-enhanced extreme learning machine method for online gearbox fault diagnosis.pdf"], ["S01048", "technologies", 14, 25, "S01048 - intelligent fault detection in the mechanical structure of a wheeled mobile robot.pdf"], ["S01053", "electronics", 15, 416, "S01053 - an intelligent predictive maintenance architecture for substation automation real-world validation of a digital twin and ai framework of the badra oil.pdf"], ["S01118", "applsci", 16, 5602, "S01118 - beam-net a lightweight bearing fault diagnosis network via spectral trend decomposition and weighted convolution.pdf"], ["S01186", "electronics", 15, 4298, "S01186 - lightweight multi-task cnn for simultaneous igbt switch aging diagnosis using cwt-based rgb images.pdf"]]

ap = argparse.ArgumentParser()
ap.add_argument("--downloads", default=str(Path.home() / "Downloads"))
ap.add_argument("--simular", action="store_true", help="so mostra o que faria")
a = ap.parse_args()
down = Path(a.downloads)
DEST.mkdir(exist_ok=True)

alvo = {}
for lista in LISTAS:
    if not lista.exists():
        continue
    with open(lista, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            alvo[r["id"]] = r

def nome_final(sid):
    t = re.sub(r'[:"/\\|?*<>]', "", str(alvo[sid]["title"]).lower())
    t = re.sub(r"\s+", " ", t).strip()[:150]
    return f"{sid} - {t}.pdf"

movidos = 0
def mover(src, nome):
    global movidos
    dst = DEST / nome
    if dst.exists():
        return
    print(("[simular] " if a.simular else "") + f"{src.name}  ->  {nome}")
    if not a.simular:
        shutil.move(str(src), str(dst))
    movidos += 1

# 1) arquivos ja nomeados Sxxxxx - ...pdf
for p in sorted(down.glob("S0*.pdf")):
    if re.search(r"\(\d+\)\.pdf$", p.name):
        continue
    sid = p.name[:6]
    if sid in alvo:
        # "S00553.pdf" (so o id) vira "S00553 - titulo.pdf"
        mover(p, nome_final(sid) if p.stem == sid else p.name)

# 1b) PDFs salvos com o nome do site
for arq, sid in OUTROS.items():
    if (down / arq).exists() and sid in alvo:
        mover(down / arq, nome_final(sid))

# 2) MDPI: <revista>-<vol>-<artigo>.pdf  (pode ter -v2 no fim)
for sid, rev, vol, art, nome in MDPI:
    pad = re.compile(rf"^{re.escape(rev)}-{vol:02d}-0*{art}(-v\d+)?\.pdf$", re.I)
    achados = [p for p in down.glob("*.pdf") if pad.match(p.name)]
    if achados:
        mover(sorted(achados)[-1], nome)

# 3) status
tem = {p.name[:6] for p in DEST.glob("S0*.pdf")}
with open(HERE / "status_downloads_rodada2.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "doi", "titulo", "status"])
    for sid, r in alvo.items():
        w.writerow([sid, r["doi"], r["title"], "baixado" if sid in tem else "faltando"])
falt = [s for s in alvo if s not in tem]
print(f"\nMovidos agora: {movidos}. Com PDF: {len(alvo) - len(falt)} de {len(alvo)}. Faltando: {len(falt)}")
print(" ".join(falt))
