# -*- coding: utf-8 -*-
"""
coding_matrix.py - junta as codificacoes estudo a estudo numa matriz unica.

Saida: SPQ_Coding_Matrix.xlsx na pasta do projeto, com duas abas:
  - "Matrix":   uma linha por estudo incluido (260), uma coluna por questao
                ja codificada (STQ1, STQ2, SPQ1, ...);
  - "Codebook": definicao de cada coluna e de cada categoria.
Os arquivos SPQ_Full_Text.md/.xlsx (respostas em texto livre) nao sao
alterados. A cada nova SPQ, acrescente o CSV em SOURCES e as linhas em CODEBOOK.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl.styles import Alignment, Font

import graphics_stq1 as g1

OUT_NAME = "SPQ_Coding_Matrix.xlsx"

# (arquivo relativo a pasta do projeto, colunas -> nome na matriz)
SOURCES = [
    ("7_graphics/stq1/stq1_venue_coding.csv",
     {"origin": "Source", "publication_type": "STQ1 publication type",
      "publisher": "STQ1 publisher", "venue": "STQ1 venue", "doi": "DOI"}),
    ("7_graphics/stq2/stq2_year_coding.csv", {"year": "STQ2 year"}),
    ("7_graphics/coding/spq1_hardware_coding.csv",
     {"spq1_hardware_categories": "SPQ1 hardware platforms"}),
    ("7_graphics/coding/spq2_architecture_coding.csv",
     {"spq2_inference_location": "SPQ2 inference location",
      "spq2_training_location": "SPQ2 training location",
      "spq2_training_evidence": "SPQ2 training evidence"}),
    ("7_graphics/coding/spq3_tools_coding.csv",
     {"spq3_tool_categories": "SPQ3 frameworks and tools",
      "spq3_evidence": "SPQ3 evidence"}),
    ("7_graphics/coding/spq4_models_coding.csv",
     {"spq4_model_family": "SPQ4 main model family",
      "spq4_task": "SPQ4 analytical task"}),
    ("7_graphics/coding/spq5_optimization_coding.csv",
     {"spq5_strategies": "SPQ5 optimization strategies"}),
    ("7_graphics/coding/spq6_benefits_coding.csv",
     {"spq6_edge_cloud_comparison": "SPQ6 measured edge-cloud comparison",
      "spq6_latency_reported": "SPQ6 on-device latency reported",
      "spq6_energy_reported": "SPQ6 energy or power reported",
      "spq6_data_reduction_quantified": "SPQ6 data reduction quantified",
      "spq6_argued_benefits": "SPQ6 argued benefits"}),
    ("7_graphics/coding/spq7_challenges_coding.csv",
     {"spq7_challenges": "SPQ7 technical challenges"}),
    ("7_graphics/coding/spq8_continuous_learning_coding.csv",
     {"spq8_category": "SPQ8 continuous learning"}),
    ("7_graphics/coding/spq9_dataset_challenges_coding.csv",
     {"spq9_challenges": "SPQ9 dataset challenges"}),
    ("7_graphics/coding/spq10_metrics_coding.csv",
     {"spq10_metrics": "SPQ10 evaluation metrics"}),
    ("7_graphics/coding/spq11_signals_coding.csv",
     {"spq11_signals": "SPQ11 monitored signals",
      "spq11_n_modalities": "SPQ11 number of modalities"}),
    ("7_graphics/coding/spq12_equipment_coding.csv",
     {"spq12_equipment": "SPQ12 main equipment"}),
    ("7_graphics/coding/spq13_datasets_coding.csv",
     {"spq13_availability": "SPQ13 data availability",
      "spq13_origin": "SPQ13 data origin"}),
    ("7_graphics/coding/spq14_transformation_coding.csv",
     {"spq14_input": "SPQ14 input representation",
      "spq14_conditioning": "SPQ14 conditioning steps"}),
    ("7_graphics/coding/spq15_maintenance_coding.csv",
     {"spq15_strategy": "SPQ15 maintenance strategy",
      "spq15_decision_support": "SPQ15 decision support",
      "spq15_economic_evidence": "SPQ15 economic evidence"}),
    ("7_graphics/coding/spq16_trends_coding.csv",
     {"spq16_directions": "SPQ16 future directions",
      "spq16_n_directions": "SPQ16 number of directions"}),
]

CODEBOOK = [
    ("Source", "Database search / Snowballing R1-R3",
     "How the study was identified. Single category."),
    ("STQ1 publication type", "Journal article / Conference paper",
     "From the bibliographic metadata; papers in proceedings series (e.g., Procedia) are conference papers. Single category."),
    ("STQ1 publisher", "IEEE, MDPI, Elsevier, Springer Nature, SAGE, ACM, Other publishers",
     "From the DOI prefix (10.1109 and 10.23919 IEEE; 10.3390 MDPI; 10.1016 Elsevier; 10.1007 and 10.1038 Springer Nature; 10.1177 SAGE; 10.1145 ACM). No DOI or other prefix: Other publishers. Single category."),
    ("STQ1 venue", "Journal or conference name",
     "Name variants and editions of the same venue merged. Single category."),
    ("STQ2 year", "Publication year", "Year in the reference list (bibliography.bib). Single category."),
    ("SPQ1 hardware platforms", "(multi-label; separated by ';')",
     "Platform on which the AI model was executed (inference or on-device training), even without the exact board model. "
     "Not coded: devices used only for acquisition, communication, or display; machines used only for offline training; "
     "platforms named only as candidates or future work."),
    ("SPQ1 hardware platforms", "Raspberry Pi", "Raspberry Pi single-board computers (Pico/RP2040/RP2350 excluded)."),
    ("SPQ1 hardware platforms", "NVIDIA Jetson", "Jetson modules (Nano, TX1/TX2, Xavier, Orin) and other NVIDIA Tegra boards."),
    ("SPQ1 hardware platforms", "Other SBCs and SoC boards", "Rockchip, Orange Pi, BeagleBone, NanoPi, UP Squared, K230 and other Linux-capable boards."),
    ("SPQ1 hardware platforms", "STM32", "STMicroelectronics STM32 microcontrollers and boards based on them (e.g., SensorTile, OpenMV H7)."),
    ("SPQ1 hardware platforms", "ESP32", "Espressif ESP32 family (ESP32, -S3, -C3, ESP-EYE)."),
    ("SPQ1 hardware platforms", "Other MCUs, DSPs, and smart sensors", "Arduino, nRF52, RP2040/RP2350, Teensy, TI C2000, Infineon AURIX, wireless sensor-node MCUs, unspecified Cortex-M, sensors with an embedded ML core, and PLCs that run the model on the signals they acquire (one study: wkoodtalang2026real)."),
    ("SPQ1 hardware platforms", "FPGAs and FPGA SoCs", "FPGAs and FPGA-based SoCs (e.g., Xilinx Zynq)."),
    ("SPQ1 hardware platforms", "ASICs, NPUs, and AI accelerators", "Intel NCS, Google Coral, Syntiant NDP, custom neural chips; counted together with the host board."),
    ("SPQ1 hardware platforms", "Edge computers, gateways, and servers", "Industrial PCs, NUCs, IIoT gateways, real-time target machines, edge servers, and PLCs that concentrate data from several sources (none among the included studies)."),
    ("SPQ1 hardware platforms", "Smartphones", "Smartphones used as the execution device."),
    ("SPQ2 inference location", "Local (edge/embedded device)",
     "Inference executed on the edge or embedded device; a server or cloud, if present, only stores data, shows dashboards, or receives alerts. Single category."),
    ("SPQ2 inference location", "Distributed between edge and server/cloud",
     "Part of the inference, or the uncertain cases, is executed on a server or in the cloud (offloading, cascades, fusion at a coordinator)."),
    ("SPQ2 training location", "Off-device (workstation, PC, or server)",
     "Model trained before deployment on a workstation, PC, or local server, or training explicitly reported as offline. Single category."),
    ("SPQ2 training location", "Cloud", "Training explicitly reported in the cloud (e.g., cloud platform, Google Colab, Edge Impulse, cloud MLOps pipeline)."),
    ("SPQ2 training location", "On the edge device", "Training (not only inference) executed on the edge or embedded device."),
    ("SPQ2 training location", "Federated (edge devices + aggregator)", "Local training on edge devices with aggregation on a server or in the cloud."),
    ("SPQ2 training location", "Not reported", "Training location not stated in the full text; not inferred from the software framework."),
    ("SPQ2 training evidence", "SPQ extraction / Full-text (PDF) check",
     "Source of the training-location code. Snowballing studies without this information in the SPQ extraction (158) were checked in the full text; 76 were recoded and 82 remained Not reported."),
    ("SPQ3 frameworks and tools", "TensorFlow/Keras", "TensorFlow or Keras (incl. QKeras) used to build or train the model. Multi-label: a study may report several tool families."),
    ("SPQ3 frameworks and tools", "PyTorch", "PyTorch used to build or train the model."),
    ("SPQ3 frameworks and tools", "scikit-learn/boosting libraries", "scikit-learn, XGBoost, LightGBM, or CatBoost libraries."),
    ("SPQ3 frameworks and tools", "MATLAB/LabVIEW", "MATLAB, Simulink, or LabVIEW used for training, feature extraction, simulation, or comparison."),
    ("SPQ3 frameworks and tools", "TensorFlow Lite/LiteRT", "TensorFlow Lite, TensorFlow Lite for Microcontrollers, or LiteRT used for conversion or on-device inference."),
    ("SPQ3 frameworks and tools", "ONNX/TensorRT/OpenVINO/RKNN", "Model exchange formats and inference optimizers/runtimes for edge GPUs, CPUs, and NPUs (ONNX/ONNX Runtime, TensorRT, JetPack, OpenVINO, RKNN, Ascend, Edge TPU compiler, PyTorch Mobile)."),
    ("SPQ3 frameworks and tools", "STM32Cube.AI and other MCU vendor tools", "STM32Cube.AI/X-CUBE-AI, ST Edge AI Core, NanoEdge AI Studio, STM32CubeIDE/MX, Unico-GUI, Keil."),
    ("SPQ3 frameworks and tools", "Lightweight C/MicroPython libraries", "emlearn, micromlgen, CMSIS-NN, Genann, keras2c, MicroPython/ulab."),
    ("SPQ3 frameworks and tools", "Edge Impulse", "End-to-end Edge Impulse platform (processing, training, and deployment)."),
    ("SPQ3 frameworks and tools", "FPGA design tools (Vivado, Vitis, HLS, HDL)", "Vivado, Vitis/Vitis AI, high-level synthesis, PYNQ, FINN, or hand-written VHDL/Verilog."),
    ("SPQ3 frameworks and tools", "Not reported", "No ML framework or tool named (infrastructure such as MQTT, Docker, or databases, and plain Python, are not counted)."),
    ("SPQ3 evidence", "SPQ extraction / SPQ extraction + full-text check", "Snowballing studies were re-checked in the full text; tools found only there are marked."),
    ("SPQ4 main model family", "Convolutional neural networks", "Main proposed or deployed model is a CNN (1D/2D, lightweight or distilled CNNs, detection/segmentation CNNs, TCNs). Single category; comparison baselines not counted; in benchmarks, the deployed or best model."),
    ("SPQ4 main model family", "Classical machine learning", "Trees, ensembles and gradient boosting, SVM, k-NN, logistic regression, naive Bayes, clustering, Isolation Forest, LOF, Gaussian models."),
    ("SPQ4 main model family", "MLPs and shallow neural networks", "Feedforward/MLP networks, extreme learning machines, and other shallow networks, usually on handcrafted features."),
    ("SPQ4 main model family", "Autoencoders", "Any autoencoder used as the main model (dense, convolutional, LSTM, variational)."),
    ("SPQ4 main model family", "Recurrent and hybrid CNN-RNN networks", "LSTM, GRU, echo state networks, and hybrid CNN-LSTM/GRU models."),
    ("SPQ4 main model family", "Transformers, graph, and state-space models", "Transformers, vision transformers (incl. MobileViT), attention-based fusion networks, graph networks, and Mamba."),
    ("SPQ4 main model family", "Probabilistic, spiking, and other models", "Bayesian networks, hidden Markov models, spiking networks, physics-informed + reinforcement learning, automatically generated models of unreported type, and hybrid TCN/CNN + boosting pipelines."),
    ("SPQ4 analytical task", "Supervised classification / Anomaly detection / RUL-wear-degradation / Other", "Multi-label: a study may address more than one task."),
    ("SPQ5 optimization strategies", "Quantization and fixed-point arithmetic", "INT8/INT4/binary or FP16 quantization (post-training or quantization-aware) and fixed-point implementations. Multi-label; only strategies actually applied are counted (not future work or claims of possibility)."),
    ("SPQ5 optimization strategies", "Pruning and sparsification", "Weight, channel, kernel, or tree pruning and sparsification of models or updates."),
    ("SPQ5 optimization strategies", "Knowledge distillation", "Teacher-student, self-, or multi-teacher distillation."),
    ("SPQ5 optimization strategies", "Lightweight architecture design or search", "Explicitly compact network design (depthwise separable, ghost, group convolutions, re-parameterization, sized networks) or architecture search. Choosing an inherently light classical algorithm alone is not counted."),
    ("SPQ5 optimization strategies", "Input and data reduction", "Compact handcrafted features, feature selection, PCA/LDA, downsampling, short windows, or compressed inputs."),
    ("SPQ5 optimization strategies", "Deployment toolchains and compilers", "Optimization through TensorRT, TFLite, ONNX graph optimization, STM32Cube.AI compression, CMSIS-NN, operator fusion, conversion to C, or code-level profiling."),
    ("SPQ5 optimization strategies", "Hardware-level acceleration", "FPGA/ASIC custom cores, parallel or streaming architectures, buffering, SIMD kernels, NPUs/NCS accelerators, arithmetic approximations."),
    ("SPQ5 optimization strategies", "System-level strategies", "Offloading, early exit, model partitioning across devices, duty cycling or hibernation, energy harvesting, adaptive sampling, and transmitting results instead of raw data."),
    ("SPQ5 optimization strategies", "None reported", "No explicit optimization reported beyond the model choice."),
    ("SPQ6 measured edge-cloud comparison", "Y / N", "Y when the study measures latency, bandwidth, or energy of the edge solution against a cloud or remote-server baseline in its own experiments. Literature figures and projections are not counted."),
    ("SPQ6 on-device latency reported", "Y / N", "Y when inference latency or throughput measured on the edge device is reported (SPQ6 answer or full text). N means not reported, not slow."),
    ("SPQ6 energy or power reported", "Y / N", "Y when power, energy per inference, or battery life measured or estimated for the device is reported."),
    ("SPQ6 data reduction quantified", "Y / N", "Y when the reduction in transmitted data, bandwidth, or payload is given as a number."),
    ("SPQ6 argued benefits", "Low latency or real-time operation; Reduced data transmission or bandwidth; Energy or power efficiency; Privacy or security; Offline operation or autonomy; Low cost; Not reported", "Benefits the authors state, measured or not. Multi-label (separated by ';'). Coded from the SPQ6 answer text."),
    ("SPQ7 technical challenges", 'Hardware resource constraints', "Limited memory, storage, computation, energy, or numeric precision of the device; models too large or slow for the target. Multi-label (separated by ';'); challenges are coded as stated by the authors, whether met in the experiments or given as motivation."),
    ("SPQ7 technical challenges", 'Accuracy-efficiency trade-off', 'Explicit trade-off between accuracy and model size, latency, or cost, including accuracy lost to compression.'),
    ("SPQ7 technical challenges", 'Real-time and latency requirements', 'Real-time deadlines, latency budgets, or high-rate data that the system must keep up with.'),
    ("SPQ7 technical challenges", 'Robustness to noise and operating conditions', 'Noise, varying speed, load, or environment, non-stationarity, drift, domain shift, and generalization to new machines or conditions.'),
    ("SPQ7 technical challenges", 'Similar or combined fault signatures', 'Overlapping, similar, incipient, compound, or simultaneous faults that are hard to separate.'),
    ("SPQ7 technical challenges", 'Data scarcity, labelling and imbalance', 'Few fault or run-to-failure data, labelling effort, class imbalance, non-IID data, incomplete datasets (detailed in SPQ9).'),
    ("SPQ7 technical challenges", 'Communication and connectivity', 'Bandwidth, network latency or outages, LPWAN/wireless limits, cloud dependence, and communication overhead.'),
    ("SPQ7 technical challenges", 'Integration, deployment and lifecycle', 'Integration with legacy, PLC/SCADA, or enterprise systems, toolchains and portability, heterogeneity and orchestration, retraining and updates, scalability, interpretability and trust, security and privacy.'),
    ("SPQ7 technical challenges", 'Sensing and physical installation', 'Sensor placement, mounting, cost, quality, failure, or drift, invasive or inaccessible sensors, and signal acquisition.'),
    ("SPQ7 technical challenges", 'Limited validation scope', 'Authors acknowledge a single machine or site, laboratory or controlled conditions, simulated or induced faults, or short evaluation periods.'),
    ("SPQ7 technical challenges", 'Other / Not reported', 'Other challenge (e.g., cost of conventional setups) or no answer.'),
    ("SPQ8 continuous learning", 'Edge updating implemented and evaluated', 'The model is updated on the edge device (online, incremental, federated, or on-device adaptation) after deployment, and the effect of the update on new data or conditions is evaluated. Single category: strongest evidence; independent of the initial training location (SPQ2).'),
    ("SPQ8 continuous learning", 'On-device training implemented, adaptation not evaluated', 'The device trains or retrains the model on its own data, but adaptation over time is not isolated or evaluated.'),
    ("SPQ8 continuous learning", 'Cloud or fog retraining with redeployment implemented', 'Retraining runs in the cloud or fog and the updated model is redeployed to the edge in the implemented system.'),
    ("SPQ8 continuous learning", 'Pre-deployment adaptation only', 'Transfer learning, domain adaptation, few-shot fine-tuning, or recalibration before deployment; no update after deployment.'),
    ("SPQ8 continuous learning", 'Proposed at architecture level', 'Update loop described in the architecture or claimed as a capability, without a demonstrated update cycle.'),
    ("SPQ8 continuous learning", 'Future work only', 'Continuous or online learning mentioned only as future work or a limitation.'),
    ("SPQ8 continuous learning", 'Not addressed or not reported', 'Static model or no information on model updating (unknown is kept as not reported).'),
    ("SPQ9 dataset challenges", 'Scarcity of data or fault samples', "Few, rare, or hard-to-obtain fault or run-to-failure data, small datasets, need for augmentation or synthetic samples. Multi-label (separated by ';'); only challenges concerning the data actually used."),
    ("SPQ9 dataset challenges", 'Laboratory, induced, or single-source data', 'Faults induced, seeded, injected, or simulated; laboratory or benchmark data only (e.g., CWRU); a single machine, site, failure mode, or session.'),
    ("SPQ9 dataset challenges", 'Labelling', 'Labelling cost or effort, missing or unreliable labels, labels derived from logs, thresholds, or experts.'),
    ("SPQ9 dataset challenges", 'Class imbalance', 'Imbalanced or skewed classes, minority fault classes.'),
    ("SPQ9 dataset challenges", 'Noise, missing values, and data quality', 'Noise and interference, missing values, outliers, distortion, synchronization, leakage risks, and other quality issues.'),
    ("SPQ9 dataset challenges", 'Operating-condition variability, drift, and domain shift', 'Variable speed, load, or regime, drift, aging, seasonal effects, non-stationarity, and generalization across machines, sensors, or domains.'),
    ("SPQ9 dataset challenges", 'Hardware-imposed data limits', 'Downsampling, short windows, sampling rate, memory, storage, or bandwidth limits imposed by the device.'),
    ("SPQ9 dataset challenges", 'Privacy and data sharing', 'Privacy, confidentiality, or release restrictions on sharing data.'),
    ("SPQ9 dataset challenges", 'Other / Not reported', 'Other data challenge, or none reported (kept as not reported).'),
    ("SPQ10 evaluation metrics", 'Predictive metrics', 'Accuracy; Precision, recall, or F1; Confusion matrix; ROC or PR AUC; Regression or prognostic error (RMSE, MAE, R2, MAPE, PHM/NASA score); Detection or segmentation metrics (mAP, IoU). Multi-label; metrics stated as not used are not coded.'),
    ("SPQ10 evaluation metrics", 'Operational alarm metrics', 'False alarm or false-positive rates, lead time, detection delay.'),
    ("SPQ10 evaluation metrics", 'Deployment metrics', 'Latency, execution time, or throughput (on any platform; union with SPQ6); Memory or model size; Parameters, FLOPs, or MACs; Hardware resource utilization (CPU, LUT/DSP/BRAM); Energy or power (union with SPQ6); Communication metrics; Training or search time.'),
    ("SPQ10 evaluation metrics", 'Rigor indicators', 'Robustness evaluation (noise, cross-domain, unseen conditions); Repeated runs or cross-validation (folds, seeds, mean +/- SD, confidence intervals, statistical tests). Short snowballing answers under-report these.'),
    ("SPQ10 evaluation metrics", 'Other / Not reported', 'Other metric, or no metric reported.'),
    ("SPQ11 monitored signals", 'Vibration or inertial', 'Accelerometers, IMUs, gyroscopes, piezoelectric vibration sensors. Multi-label; only signals used as model inputs (signals collected but not used are not coded).'),
    ("SPQ11 monitored signals", 'Electrical', 'Current, voltage, power, harmonics, smart or energy meter variables.'),
    ("SPQ11 monitored signals", 'Temperature or humidity', 'Temperature, humidity, thermocouples.'),
    ("SPQ11 monitored signals", 'Process and operational variables', 'Pressure, flow, speed, torque, load, level, feed, position, CAN-bus or process telemetry, control signals.'),
    ("SPQ11 monitored signals", 'Acoustic', 'Sound, audio, microphones, acoustic emission.'),
    ("SPQ11 monitored signals", 'Images', 'Optical images, video, machine vision, infrared thermography.'),
    ("SPQ11 monitored signals", 'Other physical signals', 'Magnetic flux, force, displacement, triboelectric signals, dissolved gases, partial discharge, particulate matter, maintenance logs.'),
    ("SPQ11 monitored signals", 'Not specified', 'Signals not identified.'),
    ("SPQ11 number of modalities", "0, 1, 2, ...", "Number of signal categories used as model inputs (0 = not specified)."),
    ("SPQ12 main equipment", 'Rolling bearings', 'Bearing test rigs and bearing datasets (e.g., CWRU), including motor bearings. Single category: the main asset of the experiments, not the target asset mentioned only as motivation.'),
    ("SPQ12 main equipment", 'Electric motors and generators', 'Induction, PMSM, BLDC, DC, servo, and synchronous motors and generators (stator, rotor, and mixed motor faults).'),
    ("SPQ12 main equipment", 'Gearboxes and other rotating machinery', 'Gearboxes, gears, rotor and drivetrain simulators, vibration platforms, and other rotating test rigs.'),
    ("SPQ12 main equipment", 'Pumps, compressors, fans, valves, and HVAC', 'Pumps, compressors, fans, valves, chillers, and HVAC systems.'),
    ("SPQ12 main equipment", 'Machine tools, robots, and production equipment', 'CNC machines, cutting tools, lathes, milling, grinding, presses, 3D printers, robots, conveyors, and other production machines.'),
    ("SPQ12 main equipment", 'Energy and process infrastructure', 'Power transformers, wind turbine blades, photovoltaic modules, pipelines, oilfield and drilling equipment, process plants, wire ropes, cabinets.'),
    ("SPQ12 main equipment", 'Power electronics and drives', 'Inverters, converters, power supplies, and power switches.'),
    ("SPQ12 main equipment", 'Vehicles and mobile machinery', 'Trucks, trains, forklifts, transfer vehicles, construction and agricultural machinery, automobile engines.'),
    ("SPQ12 main equipment", 'Other equipment / Not specified', 'Electronic circuits, lubricated equipment, or equipment not identified.'),
    ('SPQ13 data availability', 'Public only', 'Only public datasets (e.g., CWRU, Paderborn, IMS, XJTU-SY, MIMII, MetroPT). Single category.'),
    ('SPQ13 data availability', 'Proprietary only', 'Only data collected by the authors or partners and not released.'),
    ('SPQ13 data availability', 'Public and proprietary', 'Own data combined with public datasets (training, testing, or generalization).'),
    ('SPQ13 data availability', 'Own data publicly released', 'The authors released the data they collected (e.g., Kaggle, GitHub, institutional repository).'),
    ('SPQ13 data availability', 'Not reported or unclear', 'Availability not stated or described inconsistently.'),
    ('SPQ13 data origin', 'Real industrial or field operation', 'At least part of the data comes from equipment in real industrial or field operation (plants, fleets, substations, oilfields). Single category.'),
    ('SPQ13 data origin', 'Laboratory test bench, prototype, or simulation', 'Own data from test benches, prototypes, pilot lines, emulated equipment, or simulation, with no data from real operation.'),
    ('SPQ13 data origin', 'Public benchmarks only', 'Only public datasets, mostly laboratory benchmarks.'),
    ('SPQ13 data origin', 'Not reported or unclear', 'Origin not stated.'),
    ('SPQ14 input representation', 'Handcrafted features', 'Vector of time-, frequency-, or time-frequency-domain descriptors computed per window (e.g., RMS, kurtosis, band energies, MFCC/LPC coefficients, characteristic-frequency amplitudes). Single category: representation actually fed to the model.'),
    ('SPQ14 input representation', 'Raw or windowed time series', 'Time-domain signals or process variables fed directly to the model after segmentation and/or normalization; the representation is learned by the model.'),
    ('SPQ14 input representation', 'Frequency spectra', 'FFT, envelope, or order spectra fed as a vector, without further descriptor extraction.'),
    ('SPQ14 input representation', 'Time-frequency images or maps', 'Spectrograms (STFT, Mel, constant-Q), wavelet scalograms or packet maps, S-transform matrices, or signal-to-image conversions.'),
    ('SPQ14 input representation', 'Images or video', 'Camera images or video frames (visual inspection).'),
    ('SPQ14 input representation', 'Spike encoding', 'Signals encoded as spike trains for spiking neural networks.'),
    ('SPQ14 input representation', 'Multiple representations', 'Different representations fed to different models or branches of the same model.'),
    ('SPQ14 input representation', 'Not reported', 'Input representation not described.'),
    ('SPQ14 conditioning steps', 'Segmentation/windowing; Normalization/standardization; Filtering/denoising; Cleaning/imputation/outliers; Feature selection/dimensionality reduction; Augmentation/oversampling; Resampling/downsampling; None reported', 'Multi-label. Lower bound: snowballing extractions are shorter, so counts are also reported for the 58 database-search studies.'),
    ('SPQ15 maintenance strategy', 'Predictive only / Predictive, supporting preventive scheduling / Predictive, with prescriptive elements', 'Single category. All 260 studies address predictive maintenance; the other labels mark studies that also link predictions to preventive scheduling or include a prescriptive-style element.'),
    ('SPQ15 decision support', 'Implemented / Described only / None reported', 'Single category. Implemented: a mechanism between the prediction and a maintenance or control action was built (advisories, planning-software interface, risk matrix, repair-plan generation, fault-tolerant control). Described only: the link is described but not built or evaluated. Lower bound for snowballing studies (short extractions).'),
    ('SPQ15 economic evidence', 'Estimate from assumed parameters / Cited from literature / Before-after observation of a deployment / None reported', 'Single category. Type of evidence behind reported downtime or cost gains; no study made a controlled comparison with another maintenance strategy.'),
    ('SPQ16 future directions', 'Evidence maturity: real-world or long-term validation; generalization to other assets or conditions; data availability and quality; robustness. Learning and models: continual/adaptive/on-device learning; federated learning; new models or paradigms; language models and agentic AI. Embedded systems: model compression; hardware, accelerators, and low-power sensing; edge-cloud collaboration; multimodal sensing. Maintenance and integration: integration with industrial systems and control; explainability; prognostics and maintenance decisions; digital twins; security and communication. Other.', 'Multi-label, from the authors\' future-work statements (intentions, not results). Lower bound for snowballing studies (shorter extractions: 1.5 vs 3.7 directions per study).'),
]


def build(base: Path) -> Path:
    inc = g1.read_included(base)[["study_id", "bib_key", "title"]]
    m = inc.rename(columns={"study_id": "Study ID", "bib_key": "Bib key", "title": "Title"})
    for rel, cols in SOURCES:
        p = base / rel
        if not p.exists():
            print(f"[matriz] ainda nao existe: {rel}")
            continue
        d = pd.read_csv(p, encoding="utf-8-sig", dtype=str)
        d = d[["bib_key"] + list(cols)].rename(columns={"bib_key": "Bib key", **cols})
        m = m.merge(d, on="Bib key", how="left")
    assert len(m) == g1.N_EXPECTED
    out = base / OUT_NAME
    with pd.ExcelWriter(out, engine="openpyxl") as xw:
        m.to_excel(xw, sheet_name="Matrix", index=False)
        pd.DataFrame(CODEBOOK, columns=["Column", "Category", "Definition / rule"]).to_excel(
            xw, sheet_name="Codebook", index=False)
        for ws in xw.book.worksheets:
            ws.freeze_panes = "A2"
            for c in ws[1]:
                c.font = Font(bold=True)
            for col in ws.columns:
                width = min(60, max(len(str(c.value or "")) for c in col) + 2)
                ws.column_dimensions[col[0].column_letter].width = width
                for c in col[1:]:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
    print(f"[matriz] {out} ({len(m)} estudos, {m.shape[1]} colunas)")
    return out
