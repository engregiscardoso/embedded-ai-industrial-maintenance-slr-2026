# SPQ Full Text
Extraction of the 260 included studies. Each study lists its title, citation key and answers to SPQ1–SPQ16.

## 20 — TFG-Mamba: Temporal-Frequency Domain Fusion via Gating Mamba for Computationally Efficient Bearing RUL Prediction

**Cite:** `\cite{wei2026tfgmamba}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B (Broadcom BCM2711, quad-core ARM Cortex-A72 @1.5 GHz, 8 GB RAM) as edge device; training/benchmark on workstation (Intel i7-13700KF, NVIDIA RTX 4070).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Offline training on a workstation (Intel i7 / RTX 4070) with fully local inference on the edge device (Raspberry Pi 4B); no cloud training or cloud dependency reported.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Not reported (deep learning implementation; TPE hyperparameter optimization; specific frameworks not named).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
TFG-Mamba: Temporal Convolutional Network (TCN) + Squeeze-and-Excitation Feature Attention (SEFA) dual-path feature extractor, Gated Residual Skip Module (GRSM) fusion and Mamba selective state-space backbone for bearing RUL regression; baselines ConvLSTM, TT-ConvLSTM, MLP-MSCNN, GCU-/Conv-/DMW-Transformer, TCN, CT-MLP.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight architecture design: linear-complexity Mamba (O(n)) instead of quadratic attention; compact model — 121K parameters, 0.46 MB FP32 (Table 11), fitting in ARM L2 cache; ~3.2 MFLOPs vs 5.7 MFLOPs for the Transformer (Estimated: bottom-up theoretical FLOPs analysis; Table 13 lists 0.01 GFLOPs at L=100). Divergences: the introduction and conclusion report 0.081M/81K parameters vs 121K in Table 11; parameter reduction vs Transformer is given as 48.9% (abstract), 48.6% (Sec. 4.5) and 49.4% (conclusion) (121K vs 235K = 48.5%). Dimensionality reduction via 26 statistical features instead of raw signals; ablation-guided component prioritization (e.g., SEFA can be disabled). No quantization/pruning.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on hardware (Raspberry Pi 4B), relative to a Transformer on the same platform: 77.46 ms latency and 3.02 W for TFG-Mamba vs 86.20 ms and 3.85 W for the Transformer (21.6% lower power); 12.91 samples/s; linear latency scaling with sequence length (~2x faster at L=500). Projected (not measured): ~28% longer battery life for wireless nodes. General benefit claimed: real-time local inference without continuous cloud connectivity. Privacy not discussed.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Transformer models' high GFLOPs/memory exceed edge capabilities; extracting degradation features from high-frequency vibration is computationally intensive; balancing accuracy vs efficiency; memory-bandwidth/cache bottlenecks on ARM CPUs; robustness to noise and operating-condition variability.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
High-frequency raw signals with noise and excessive dimensionality (>60k points/sample) hinder convergence; need to define first prediction time (healthy vs degradation); bearings with catastrophic, highly non-stationary composite faults excluded; limited run-to-failure samples (leave-one-out CV); operating-condition variability.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy: RMSE, MAE (and R² in the DPFE ablation); efficiency: parameters, model size, (G)FLOPs, mean inference latency, throughput (samples/s), average power (W), latency vs sequence length. Real Raspberry Pi measurements show practical deployability (lowest RMSE with smallest footprint, Pareto-efficient). Divergence: abstract reports a 28%-32% RMSE reduction vs Transformer-based baselines, the conclusion reports 20%-25%, and the 31.1% gain in Sec. 4.3 is vs TT-ConvLSTM (0.082 vs 0.119; FEMTO 0.075 vs 0.110 = 31.8%), not a Transformer; recalculated vs the best Transformer baseline (DMW-Transformer) the reduction is ~47% (XJTU-SY, 0.082 vs 0.155) and ~50% (FEMTO, 0.075 vs 0.149).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration acquired at 25.6 kHz (XJTU-SY test bench recorded horizontal and vertical axes); the study used only the horizontal vibration signals of the 13 selected bearings.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling element bearings (rotating machinery) from accelerated life test rigs.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public datasets: XJTU-SY bearing dataset and FEMTO/PRONOSTIA (IEEE PHM 2012).

**SPQ14 - Was data transformation applied?**  
Yes: RMS-based 3-sigma first-prediction-time detection, sliding-window segmentation, min–max normalization, linear RUL labels, FFT magnitude/phase, extraction of 13 time-domain + 13 frequency-domain statistical features.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (bearing RUL prognostics supporting condition-based maintenance).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Linear-complexity state-space models (Mamba) for long-sequence prognostics on edge hardware; time–frequency fusion; energy-efficient prognostics for battery-operated wireless sensor nodes; scalable distributed IIoT health monitoring.

## 32 — Smart Vibe Cube -- A Vibration Analysis System

**Cite:** `\cite{rajasekar2026smart}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B (Raspberry Pi OS) as edge processor with MPU6050 3-axis accelerometer/gyroscope sensor.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local processing: model deployed and run on the Raspberry Pi without continuous cloud connectivity; React dashboard accessed over the local network (cloud storage only proposed as future work). Training done offline on logged labeled data.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python libraries on Raspberry Pi OS; React web dashboard (React Native/Flutter suggested for future mobile app).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Random Forest classifier (Gini, bootstrap, majority voting) on handcrafted vibration features; compared with SVM, Logistic Regression and XGBoost.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight classical ML (Random Forest) with compact handcrafted features (RMS, kurtosis, crest factor, spectral entropy, band energy) instead of deep models; no compression/quantization reported.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Edge processing avoids cloud latency, wireless interference/packet loss and continuous connectivity; low cost and low response latency for real-time fault classification suited to SMEs. Energy and privacy not quantified.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise from environment/electrical sources; vibration patterns change with speed, load, environment and wear; overlapping patterns and transient disturbances; low-cost MEMS sensor has lower sensitivity/frequency range than industrial piezoelectric accelerometers.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented; auto-retraining on new operational data to handle machine behaviour drift proposed as future work.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Need for labeled normal/faulty data (collected from the target machine); scarcity of fault data (unsupervised learning suggested for unknown faults); behaviour drift over time; noise affecting features.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Measured on the validation set of the authors' DC-motor data (Random Forest on Raspberry Pi 4B): accuracy 96%, precision 95%, recall 94%, F1 94.5%, specificity 93%, AUC 97% (Fig. 2); per-class prediction accuracy in Table 1: normal 98%, faulty 96% (a weighted mean of these could round to 96%, so this is not by itself a contradiction). Divergence: within Fig. 2, accuracy 96% is not compatible with recall 94% and specificity 93% if all come from the same binary confusion matrix and the same set (accuracy should lie between recall and specificity). Baselines (Table 2): SVM 92%, Logistic Regression 91%, XGBoost 94% accuracy. Robustness to ambient noise and sustained-operation tests reported qualitatively; dashboard response latency described qualitatively only (not measured).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (3-axis acceleration; also gyroscope from MPU6050).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machines: DC motor (test), motors, ceiling fans and CNC machines (target applications).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary dataset collected in the authors' experiments (normal and controlled rotor-imbalance fault).

**SPQ14 - Was data transformation applied?**  
Yes: digital filtering (low-pass, high-pass, band-pass, moving average), normalization, windowing, time/frequency feature extraction via FFT and wavelet analysis.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early fault detection/condition monitoring).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud-based long-term storage and multi-machine dashboards, mobile alerts, FFT-based fault-frequency analysis for bearings/gears, unsupervised learning for unknown faults, automatic retraining for drift, combining electrical energy monitoring with vibration.

## 41 — A Hybrid CNN-LSTM Framework for Intelligent Fault Diagnosis and Predictive Maintenance of Electronic Systems

**Cite:** `\cite{janani2026hybrid}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 for deployment/inference; Arduino and STM32 microcontroller test benches (ADC acquisition); FPGA/microcontrollers mentioned as constrained targets.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Offline training (TensorFlow) on simulated+real data, with fully local inference on the embedded device (Raspberry Pi 4).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (training; Table I); SPICE/LTspice and MATLAB/Simulink for fault data generation; XAI tools SHAP, LIME and Grad-CAM (Claimed, no quantitative XAI results). (MQTT appears only in related work, not in the proposed system.)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid CNN–LSTM with softmax classifier; baselines standalone CNN, LSTM and SVM; XAI (SHAP, LIME, Grad-CAM).

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Quantization and pruning (Claimed; no implementation details or before/after measurements reported) to reduce storage and energy while keeping accuracy. Divergence: abstract says optimization gives an energy decrease of ~12%, Table II says '12% less than CNN' (baseline = standalone CNN, not the unoptimized model), and Sec. IV-B text says the hybrid 'consumed 12 percent of the energy used by the pure CNN model'.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time on-device inference (18.5 ms latency on Raspberry Pi 4, 120 MB RAM, 2.5 W); energy efficiency after optimization; scalability for IIoT. Privacy only as future work (federated learning).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Deploying large networks on memory/compute-limited microcontrollers/FPGAs; lack of labeled fault data; non-stationarity from environment, component tolerances and operating modes affecting generalization; need for interpretability in safety-critical settings; confusion between similar faults (resistor drift vs capacitor failure).

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarcity of labeled real failures (expensive and infrequent), addressed with simulated faults; non-stationary data due to environmental/operational variation and component tolerances.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy 97.4%, precision 96.9%, recall 96.2%, F1 96.5%; confusion matrices (Fig. 4); inference latency on Raspberry Pi 4 (Measured: 18.5 ms in Tables II/III; divergence: Table I and Sec. IV-A say ~18 ms), power (2.5 W), memory (120 MB), relative energy consumption (12% vs CNN); comparison with CNN/LSTM/SVM accuracy and latencies (22/20/15 ms). Divergence: accuracies recalculated from Fig. 4 confusion matrices do not match published values (CNN-LSTM 383/395 = 97.0% vs 97.4%; CNN 91.75% vs 92.8%; LSTM 90.25% vs 91.7%; SVM 86.75% vs 88.5%). Communication cost and robustness to attacks are said to be evaluated but no results are given (Claimed).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Electrical signals: voltage, current and temperature (sampled at 10 kHz).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Electronic circuits/systems (resistors, capacitors; short/open circuit faults).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary hybrid dataset: simulated signals (LTspice/SPICE, MATLAB/Simulink) plus real-time measurements from Arduino/STM32 test bench.

**SPQ14 - Was data transformation applied?**  
Yes: noise filtering, min–max normalization, FFT frequency-domain features, windowing, labeling.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Transformer and Graph Neural Network architectures, federated learning for privacy-preserving collaborative training, multi-sensor fusion (vibration, thermal, acoustic), robustness under diverse conditions, explainable and energy-efficient PdM.

## 44 — A Framework for Tiny Federated Learning in Resource-Constrained IIoT Environments: A Case Study

**Cite:** `\cite{sanchez2026framework}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3 microcontroller (dual-core Xtensa LX7 @240 MHz, 512 KB SRAM, 8 MB PSRAM, 16 MB flash) with SD card, CAN bus (J1939) and LoRaWAN; Python aggregation server via The Things Network.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local (on-device) training and inference on ESP32 nodes with federated aggregation (FedAvg) on a server over LoRaWAN; TTFL combines centralized pretraining (transfer learning) with conditional weekly federated on-device updates — i.e., both local and cloud/server training.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Genann (lightweight C neural network library, extended with tanh LUT, streaming CSV reading, FedAvg support); Flower (emulated FL baseline); Python server; TTN/LoRaWAN; comparisons citing TensorFlow Lite Micro, uTensor, ELL.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Autoencoder (12–64–64–12) for reconstruction-error anomaly detection with MSE-percentile threshold optimization; federated learning (FedAvg) and federated transfer learning (TTFL); baselines: on-device MLP, Flower FL, centralized AE, Isolation Forest, One-Class SVM.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact AE (5,772 weights, ~22.5 KB); tanh lookup table; streaming data from SD card (256-byte buffer) to train beyond SRAM; incremental Z-score normalization; mean aggregation of features; model fragmentation for LoRaWAN payloads; topology study (Cases 1–8) balancing size vs accuracy; selective weekly updates to reduce communication/computation.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed: avoids centralized training of large data volumes over constrained LPWAN; only model updates are exchanged (privacy, reduced communication). Measured on ESP32-S3 (Table V): single-input inference 2.3 ms (text) / 2.4E-3 s (Table V) and 0.36 mJ; anomaly estimation on full test set ~16 s and ~4.3 J; one training round (5 epochs) on M1 314.51 s and 29.66 J. Full training (5 epochs x 16 rounds) on M1: 468 J at ~93 mW average — divergence: text says '468 J in 314 s (93 mW average)', but 468 J/314 s ≈ 1.49 W; 314 s matches one round in Table V, while 93 mW matches ~16 rounds (~5,030 s). Calculated: a 3.7 V 1000 mAh LiPo (13,320 J) would last ~40 h ≈ 28 weekly training cycles or >2,200 epochs. TTFL (selective weekly updates, compared with updating whenever possible — not with cloud) reduces local training time/energy by ~50% (M1), 45.45% (M2) and 46.66% (M3), with cumulative savings over 52 weeks and ~257 h of avoided LoRaWAN transmissions (Calculated from per-task costs and Estimated LoRaWAN session times, Table VI). No direct latency/energy comparison with a cloud-based approach.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited processing/memory and energy on MCUs; LoRaWAN low data rates, payload limits and duty-cycle rules (Estimated FL session time for the reference model ~18–20 h at SF9 — Table VI: 3,212 messages, min. 18.4 h — obtained under controlled conditions replicating LoRaWAN, not on a real LoRaWAN network; up to >70 h for larger topologies); packet loss, asynchronous fragment arrival and synchronization; slowest device delays aggregation; non-IID data; class imbalance; threshold selection; deeper models exceed RAM; LoRaWAN transmission energy not measured.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Implemented via TTFL: weekly conditional federated on-device retraining starting from transferred centralized weights. Eligibility per week: the machine must have been active and, after preprocessing, have ≥100 training and ≥30 test entries; FL occurs only if at least two machines in total meet the training requirement — if only one machine qualifies, it performs only local testing. Scenario 3 adds sliding-window (4-week) adaptive threshold updates to track changing machine behaviour.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Non-IID heterogeneous data across machines; uneven/intermittent machine usage leading to insufficient weekly data; class imbalance; labels derived from operating limits/manuals/expert knowledge (start-up periods labeled normal); concept/data drift from temporary operational changes degrading static models (weeks 31–32, 42–43).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, F1-score (97.46%), TPR, TNR; on-device training time per epoch, energy (J), power (mW), memory footprint, single-inference latency/energy; LoRaWAN message count and session time per spreading factor; weekly F1 over 54 weeks to assess adaptability.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Machine operational data from CAN bus (J1939) and analog/digital inputs: engine speed (RPM), oil pressure, battery voltage, engine temperature, fuel consumption, desired RPM, engine load, utilization, friction, ambient pressure, exhaust gas temperature and pressure.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Construction machinery: Manitou multifunction vehicle, Terex J-1175 jaw crusher and Doosan DL200 wheel loader.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary real-world dataset collected over 12 months/54 weeks from the authors' IIoT prototypes on construction machines.

**SPQ14 - Was data transformation applied?**  
Yes: data cleaning, feature selection (12 features), frequency alignment and mean aggregation, hybrid anomaly labeling, Z-score standardization (streaming).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection for early fault detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Deployment in real industrial environments, resilience to packet loss/delays/desynchronization in LoRaWAN FL, measuring transmission energy, adaptive aggregation and automated threshold optimization, on-device federated training on ultra-constrained hardware.

## 57 — A Lightweight Digital Twin Model for Bearing Remaining Useful Life Prediction with Edge-Cloud Task Offloading

**Cite:** `\cite{qiao2026lightweight}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano (4 GB, 128-core Maxwell GPU) as edge device; RTX 3080 workstation/server for training and cloud inference.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Hybrid edge–cloud: lightweight student model runs locally on the edge; low-confidence predictions are offloaded to the cloud teacher model; training/distillation in the cloud with periodic parameter updates pushed to the edge.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Not reported (Adam optimizer; deep learning implementation not named).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Digital twin framework with lightweight student network (depthwise separable CNN + single-layer GRU) distilled from a CNN-LSTM teacher; Monte Carlo dropout confidence estimation for task allocation; baselines CNN, attention-LSTM, TCN with residual self-attention, Transformer.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolutions (~1/9 computation, 0.58M parameters, ~92% fewer than CNN-LSTM) and knowledge distillation (teacher 7.2M params); confidence-based edge–cloud offloading.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured (Jetson Nano edge vs RTX 3080 cloud server, network transmission time included; Table II): edge-only inference 4.6 ms vs 68.5 ms cloud-only (14.9x faster) with small RMSE increase (0.112 vs 0.109); edge-cloud mode θ=0.5: 9.3 ms, RMSE 0.110, 18% cloud requests; θ=0.7: 15.8 ms, RMSE 0.109, 28% cloud requests. Divergence: Table I reports the proposed student RMSE as 0.109 and the cloud teacher (CNN-LSTM) as 0.114, whereas Table II reports Edge-only (Proposed) 0.112 and Cloud-only 0.109. Bandwidth saving is only implied (fewer cloud requests), not measured; energy and privacy not reported.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Sophisticated DL/Transformer models have tens of millions of parameters exceeding edge memory/compute; cloud inference adds latency unsuitable for real time; lightweight models converge poorly without distillation; balancing accuracy and latency.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported beyond the cloud periodically refining and pushing updated parameters to the edge as operational data accumulate.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noisy RUL labels; limited run-to-failure bearings (train/test split by bearing); varying operating conditions.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
RMSE, MAE, parameter count, inference latency (including network transmission), cloud request rate; ablation of DSC/KD; results averaged over 5 seeds.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (horizontal and vertical acceleration, 25.6 kHz).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling element bearings (rotating machinery).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public XJTU-SY bearing dataset (Condition 2).

**SPQ14 - Was data transformation applied?**  
Yes: windowing of raw vibration from horizontal and vertical accelerometers (32,768-sample windows, 1.28 s at 25.6 kHz) used directly as model input (automatic feature extraction by depthwise separable CNN); RUL label scaling not described (RMSE values <1 suggest normalized labels, not stated).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (RUL prognostics).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive confidence thresholds for task allocation, multi-sensor inputs, edge–cloud collaborative digital twins for distributed edge intelligence.

## 72 — A Predictive Maintenance Framework Using Deep Learning and IoT Techniques to Power the Digital Transformation in Service Organizations

**Cite:** `\cite{fahmy2026predictive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B (8 GB RAM) edge node per cabinet with BME680, SGP30, MQ-7, optical PM and MPU-6050 sensors; training on NVIDIA V100 GPU and Intel Xeon 16-core CPU.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Centralized (HPC/cloud) training with fully local edge inference (quantized LSTM-RF pipeline and LIME explanations on Raspberry Pi, no cloud dependency at inference); results stored in InfluxDB/Grafana; monthly retraining with technician feedback (active learning).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite (INT8 model), Node-RED with MQTT, I2C/GPIO, InfluxDB, Grafana, SHAP and LIME; alerts via Telegram/Email/SMS.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid multivariate LSTM 'digital twin' forecaster + residual analysis + class-weighted Random Forest classifier with domain-weighted severity scoring; SMOTE-Tomek; SHAP/LIME XAI; cost-informed risk matrix with uncertainty-based deferment; baselines rule-based, SVM, MLP, XGBoost, CNN-LSTM.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 post-training quantization (model 1.8 MB), architectural pruning mentioned; edge–algorithm co-design to meet <50 ms latency.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured edge benchmark on Raspberry Pi 4B (10,000-inference stress test, INT8 PTQ, Table 16): average latency 46.7 ms (p95 62.1 ms, max 89.4 ms), 28% peak CPU, 112 MB RAM, 3.2 W; the CNN-LSTM cloud-style model would violate edge latency (245 ms, Table 15). Operational indicators vs a reactive maintenance baseline (Table 17): 71% fewer unnecessary dispatches, 66% lower MTTR (14.2 h to 4.8 h), 39% cost reduction (divergence/evidence type unclear: the paper presents them as field results but also describes the Months 10-12 evaluation as a 'deployment simulation'/'simulated deployment'). Connectivity uptime of 99.3% comes from a simulated pilot. Claimed (not measured against cloud): avoids cloud latency, bandwidth costs and connectivity risks.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Deploying LSTMs on constrained hardware requires quantization/pruning; black-box models erode trust; translating probabilities into actions (alarm fatigue); vulnerability to sensor malfunction; uncertainty sources not captured; generalization limited to one company/domain; lower forecasting accuracy for volatile humidity and PM2.5.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Human-in-the-loop active learning: technician feedback/override logs fed back into training; monthly retraining protocol to mitigate concept drift; federated learning proposed for continuous adaptation.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Severe class imbalance (234 failures in ~15.7M rows); lack of labeled failure data (labels built from alarms, technician logs, customer outages, SLA violations); labelling bias of threshold-based labels; temporal leakage risk; concept drift with ageing/seasons; sensor calibration drift; volatile environmental variables.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy 97.4%, precision 86.5%, recall 89.2%, F1 87.8%, PR-AUC 0.885 (primary metric), ROC-AUC (divergence: 0.935 in the Fig. 9/10 text vs 0.955 in Table 13; CNN-LSTM ROC-AUC 0.940), MCC defined but no value reported, McNemar's test, false alarm rate (1.8%), detection lead time (18.7 h), forecasting RMSE 0.054/MAE 0.035/MAPE 4.2%, ablation (divergence: standalone RF PR-AUC 0.750 in Table 14 vs 0.740 in Table 18); edge benchmark measured on Raspberry Pi 4B over 10,000 inferences (mean/p95/max latency, CPU/RAM, model size, power); operational KPIs vs reactive maintenance baseline (MTTR, dispatches, cost, 89% trust rating, 94% first-visit repair rate) from the Months 10-12 evaluation, which the paper describes both as field validation and as a 'deployment simulation'/'simulated deployment'; connectivity uptime 99.3% from a simulated pilot.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Environmental and physical signals: temperature, humidity, VOC, CO, particulate matter (PM2.5/PM10), vibration/orientation (6-axis IMU).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Outdoor telecom (optical fiber) cabinets housing networking and power equipment.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary real-world dataset: 150 telecom cabinets over 12 months at 5-min intervals (~15.7M records) plus operational failure logs.

**SPQ14 - Was data transformation applied?**  
Yes: low-pass denoising, 60-min rolling-window feature engineering (47 features: means, std, deltas, entropy, corrosion index), min–max scaling fit on training only, SMOTE-Tomek oversampling, chronological splits.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance, with a prescriptive-style decision layer (risk matrix recommending actions); prescriptive maintenance via edge LLMs proposed as future work.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge-optimized time-series Transformers (Informer, PatchTST), digital twins and blockchain for data integrity, sensor-health validation/self-healing imputation, federated learning for concept drift, prescriptive maintenance with edge LLMs, cross-domain transfer (5G towers, grid transformers, HVAC), Bayesian uncertainty.

## 155 — LMS-ConvNet: A CycleGAN-Augmented Lightweight Recognition Model for Wear Debris

**Cite:** `\cite{huang2026lmsconvnet}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Rockchip RK3588 chip (edge inference platform); training on two NVIDIA RTX 2080 GPUs; oil wear debris visual sensor (OWDVS) with PC and syringe pump.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Offline GPU training with local on-device inference on the RK3588 edge platform for online monitoring; no cloud component described.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch (Python 3.10, Ubuntu); Adam optimizer with cosine annealing.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LMS-ConvNet lightweight multiscale CNN (improved universal inverted bottleneck modules from MobileNetV4 with dilated depthwise convolutions, dual-channel fusion attention module, GAP, softmax); CycleGAN data augmentation; multi-object tracking for debris extraction; baselines incl. ResNet18, MobileNetV4, ShuffleNetV2, FWDNet.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight architecture design (depthwise separable and dilated convolutions, 1×1 channel mapping, GAP) — 0.51M parameters, 268.36M FLOPs; knowledge distillation and pruning proposed as future work.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time edge inference at 153.64 FPS on RK3588 enabling industrial online monitoring; energy and privacy not reported.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Class imbalance of debris classes, large size variation of debris, real-time deployment constraints on edge devices (computational burden at high debris concentration), confusion among small fatigue/sliding debris.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Severe class imbalance (sludge and fiber >60%, others <7%) addressed by CycleGAN; scarce minority samples; size-distribution bias in data partitioning (multiscale interval partitioning).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.71%), precision, recall, F1, confusion matrix, parameters, FLOPs, FPS on edge device, t-tests; image generation quality for CycleGAN.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Optical images/video of wear debris in lubricating oil.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Lubricated mechanical equipment / friction pairs (oil samples from different equipment).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary dataset (~4000 debris images from >30 oil samples) augmented with CycleGAN.

**SPQ14 - Was data transformation applied?**  
Yes: CycleGAN synthetic images, resizing, random cropping/scaling, zero-padding to 224×224, multiscale size-interval partitioning.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (wear state monitoring/fault diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Advanced style-transfer augmentation (StyleGAN), knowledge distillation and pruning for edge deployment.

## 157 — Lightweight Edge-AI Inference Pipeline for Multi-Sensor Industrial Monitoring: Architecture and Empirical Validation

**Cite:** `\cite{zhezherya2026lightweight}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano (Cortex-A57 + 128-core Maxwell GPU), Raspberry Pi 4 Model B (Cortex-A72), STM32F746 Discovery (ARM Cortex-M7, 320 KB RAM) (divergence: contributions and compilation section name the MCU platform as ARM Cortex-M4, while Sec. V.C and Table IV use STM32F746/Cortex-M7); training on NVIDIA RTX 3080.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Training on an NVIDIA RTX 3080 GPU (cloud not identified as training environment) with fully local inference evaluated on edge devices/microcontrollers (avoids cloud inference latency).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.0 (FX Graph Mode Quantization), TensorFlow 2.12 (Model Optimization Toolkit), NVIDIA NeMo (pruning), TensorRT 8.6, OpenVINO 2023.0, TFLite Micro 2.14.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D-CNN, bidirectional LSTM and Transformer encoder classifiers for failure/anomaly classification; compression pipeline (quantization, structured pruning, hardware-aware compilation); knowledge distillation discussed.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 post-training static and quantization-aware training (per-channel symmetric; dynamic quantization for LSTM), FP16, Taylor-importance structured channel pruning (10–70%, greedy search under latency constraint), operator fusion, constant folding, memory planning. 1D-CNN with quantization + pruning (Table III, Measured): 9.6 → 1.2 MB (8.0× from the values shown), 4.2× speedup, 1.2% accuracy drop. Divergences: Sec. VI.D and conclusion report 8.5× total compression (vs 8.0× from Table III); the abstract reports 4.2× reduction in model size and 3.8× inference speedup (metrics inconsistent with Table III/conclusion).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on edge hardware (Table IV, optimized models): 1D-CNN 3.2 ms / 5.2 W / 16.6 mJ per inference on Jetson Nano, 8.7 ms / 4.1 W / 35.7 mJ on Raspberry Pi 4, 45.2 ms / 0.8 W / 36.2 mJ on STM32F746; LSTM 4.8 ms (Jetson) and 12.3 ms (RPi4). Baseline is the unoptimized model on the same pipeline (4.2× speedup for 1D-CNN quant+prune), not cloud. Divergence: Sec. VI.E states all optimized models meet the 10 ms target on Jetson Nano and RPi4, but Table IV shows RPi4 LSTM at 12.3 ms. The 2.1× energy-efficiency improvement is stated in abstract/conclusion without baseline energy data (Claimed). Advantages over cloud (lower latency, reduced bandwidth and cloud dependency, privacy) are Claimed only; no cloud comparison was performed.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Strict memory (<4 GB), compute (1–10 GFLOPS) and energy (1–10 W) limits of industrial hardware; integration of optimization techniques and hardware-specific compilation; Transformers need heavy optimization; GPU required for training.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Class imbalance (3.3% and 6.6% failure rates); datasets lack high-frequency vibration and multimodal fusion; regression (RUL) not covered.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, F1, ROC-AUC, parameters/model size, inference latency (ms over 1000 samples), power (W), energy per inference (mJ), peak memory; compression ratio, speedup, accuracy drop.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Process telemetry: temperatures, rotational speed, torque, tool wear (AI4I) and semiconductor process sensor features (SECOM).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Milling/machining production equipment (AI4I) and semiconductor fabrication process equipment (SECOM).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: UCI AI4I 2020 Predictive Maintenance dataset and SECOM semiconductor manufacturing dataset.

**SPQ14 - Was data transformation applied?**  
Not detailed beyond windowed multivariate time-series formatting (no specific transformation reported).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (failure/anomaly detection and quality control).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Hardware-aware neural architecture search, federated learning across factories, adaptive inference for dynamic resources, digital twin integration for continuous validation, extension to RUL regression and multimodal vibration data.

## 239 — Hybrid Deep Learning Model for Fault Diagnosis in Smart Manufacturing using Edge AI and Digital Twin Integration

**Cite:** `\cite{venkateswarlu2025hybrid}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano (deployment); Raspberry Pi and Intel NUC cited as candidate edge devices; optional cloud servers (AWS/Azure/private cloud).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local edge inference (CNN-LSTM on Jetson Nano) synchronized with a digital twin; optional cloud layer for aggregation, model versioning and retraining (cloud training + edge inference).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow; ONNX/TensorRT for edge deployment; Unity 3D (also FMU/OpenModelica) for digital twin.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid CNN-LSTM classifier (softmax) compared with CNN-only and LSTM-only; digital twin simulation of fault progression.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Conversion to ONNX/TensorRT with quantization (latency reduced from 150 ms to 78 ms); further model compression proposed.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed: Edge AI reduces latency, conserves bandwidth, improves privacy and responsiveness versus cloud (no cloud baseline measured). Measured on Jetson Nano (model-vs-model, not edge-vs-cloud): hybrid CNN-LSTM latency 78 ms (150 ms before TensorRT optimization) vs 110 ms (CNN) and 120 ms (LSTM); power 415 mW vs 450 mW (CNN) and 470 mW (LSTM).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Cloud dependence (latency, communication overhead, privacy), high-dimensional noisy dynamic data, integration with legacy systems, cybersecurity of edge–DT communication, need for broader validation.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (cloud retraining with aggregated data mentioned optionally).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noisy, high-dimensional and dynamic sensor data; labeling of windows as faulty/normal.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96%), precision, recall, F1 (0.95), inference latency (78 ms), edge power of 415 mW (the paper labels it 'energy consumption', but mW is a power unit), DT synchronization delay.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature, vibration and current (also pressure mentioned).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC milling machine (also motors, robotic arms in architecture).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Real-time sensor data from a CNC milling machine (proprietary), as described in the experimental setup; the abstract mentions 'publicly available benchmark datasets' without identifying them.

**SPQ14 - Was data transformation applied?**  
Yes: min–max/z-score normalization and sliding-window segmentation (window 50, stride 10).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lightweight model compression, Transformer architectures for long-term dependencies, explainable AI, edge AI + digital twin integration for Industry 4.0/5.0.

## 309 — Edge AI-powered vibration monitoring system with IEPE sensors for predictive maintenance in industrial machinery

**Cite:** `\cite{hakam2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 (ESP32 WROOM) microcontroller (acquisition) and NanoPi Neo ARM single-board computer (Armbian Linux, preprocessing and inference); IEPE piezoelectric accelerometer AS-062 with custom conditioning board. Divergence: ADC described as a 12-bit ADC on the IEPE board connected to the ESP32 via SPI (hardware section) vs the ESP32's built-in ADC (data acquisition section).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local processing at the edge (acquisition, preprocessing, feature extraction and inference on device, no cloud); models trained offline and exported to the device.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, NumPy/SciPy, scikit-learn, TensorFlow and TensorFlow Lite; Armbian Linux.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SVM (RBF), Random Forest, k-NN, 1D-CNN, ANN/MLP, LSTM-based RNN; classical ML outperformed DL on the edge.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Choice of lightweight classical models and small networks; TFLite conversion for CNN; feature engineering to reduce input size.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on NanoPi Neo (Table 3): embedded processing pipeline 2.11 ± 0.07 ms once the 1 s window (10,000 samples) is available — preprocessing 0.41 ms + FFT/statistical features 0.37 ms + SVM inference 1.33 ms (window acquisition time not included). Model inference alone: RF 1.56 ms (F1 99.17%), SVM 1.33 ms (F1 98.99%). Claimed: offline operation without network dependence, data kept on site, low cost and scalability.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited compute/memory on embedded boards; DL models too slow (12–15 ms); controlled lab conditions limit generalization to variable-speed industrial settings.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented (adaptive learning proposed as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Lack of public embedded vibration datasets (authors released one); lab-only data with limited operating variability.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision, recall, F1 (stratified 5-fold CV, 80/20 per fold, mean ± SD): RF F1 99.17%, SVM 98.99%, k-NN 98.75%, RNN 97.53%, ANN 95.83%, CNN 93.16%; inference time per model measured on NanoPi Neo (1000 trials; RF 1.56 ms, SVM 1.33 ms, DL 12.2-15.3 ms); latency breakdown of the embedded pipeline (2.11 ms after the 1 s window is available). CPU load and memory are said to be assessed but no values are reported. Divergences: the text calls the CV metric 'accuracy' and Table 2 lists the F1-scores as 'Accuracy (%)' when comparing with other works; the text says feature extraction is a large fraction of latency, whereas Table 3 shows inference dominates (1.33 of 2.11 ms, ~63%; features 0.37 ms, ~18%); the text says all models run within 2 ms although DL models take 12-15 ms.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (acceleration, IEPE accelerometer).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Electric motor with mechanical load on a test bench (imbalance, misalignment, looseness, bearing faults).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own dataset made public on Kaggle ('Vibration Dataset of CCS/IEPE sensor AS-062'; 30,000 recordings, six classes).

**SPQ14 - Was data transformation applied?**  
Yes: DC offset removal/high-pass filtering, z-score normalization, 1 s sliding windows, FFT and statistical time/frequency features, STFT spectrograms.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Generalization to variable-speed industrial conditions, adaptive/on-device learning, TinyML, federated learning, quantization/pruning, neuromorphic SNNs.

## 337 — Design and Experimental Validation of a Secure, ML-Enabled IIoT Power Supply for the Oil and Gas Industry

**Cite:** `\cite{tran2026design}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H7 microcontroller (480 MHz Cortex-M7, 2 MB Flash, 1 MB SRAM) executing inference; ESP32-WROOM-32 as secure IT gateway; sensing ICs (HLW8032, INA226, SHT31, NTC + AD4114 ADC).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local inference on the MCU (edge-autonomous, offline operation); model trained offline (TensorFlow) and deployed; telemetry sent via TLS/HTTPS to cloud dashboard and via Modbus RTU to SCADA/PLC.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.20 for training; STM32Cube.AI for INT8 deployment; STM32CubeIDE; embedded C; Modbus RTU, HTTPS/TLS 1.2, WebSockets.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Two-stage cascade: deterministic rule-based threshold screening + quantized feedforward neural network (22-32-16-5, softmax) for soft-fault classification; compared with threshold-only and cloud LSTM.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 post-training quantization with representative calibration data; fixed-point arithmetic; compact network (+20 KB flash, +5.3 KB SRAM).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on STM32H7 (DWT cycle counter, 17,406 cycles): 0.036 ms (36 µs) for a QNN forward pass on the MCU, vs 262 ms for the cloud-based LSTM baseline (Google Colab, including network round-trip latency) — 7,277× lower latency; Table V footnote: cloud computation alone ≈0.73 ms, so the compute-only difference is ~20× and most of the gain comes from avoiding the network round trip. Performance trade-off: F1 0.967 vs 0.984 for the cloud LSTM (a 0.017 F1 difference, described by the authors as a 1.7% accuracy cost). Also: 36% improvement in early fault detection over threshold-only monitoring (F1 0.967 vs 0.711); operation during network outages; deterministic execution (<3% jitter); small footprint (+20 KB flash, +5.3 KB SRAM); security without real-time penalty (36.9 µs CRC+SipHash per frame).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Integration with legacy SCADA (Modbus RTU/PROFIBUS), environmental hardening (heat, humidity, EMI), offline autonomy in remote sites, cybersecurity compliance (IEC 62443), determinism coexisting with control and protection.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Class imbalance (stratified sampling, class-weighted loss); limited dataset from controlled stress tests; need for more diverse real-world failure signatures.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.7%), macro F1 (0.966) and weighted F1 (0.967) on the validation set (Table IV), per-class F1, confusion matrix, PR-AUC; comparison with threshold-only and cloud LSTM (F1 0.711 / 0.984); inference latency (cycles/µs, network forward pass on MCU) vs cloud latency including network; timing jitter, flash/SRAM footprint, Modbus RTT/error rate, TLS latency, attack rejection rates. [Possible overlap of experimental evidence with article 68: both report 12,392 windows, 96.7% accuracy, macro F1 0.966, weighted F1 0.967 and 36 µs on STM32H7 — do not count as independent validations until the relationship between the studies is clarified.]

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
AC/DC voltage and current (RMS, ripple), internal temperature and humidity (dew-point margin, load slope).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial AC–DC backbone power supplies for oil and gas instrumentation and control.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary: 12,392 telemetry windows from the prototype under controlled stress and environmental chamber conditions. [Possible overlap of experimental evidence with article 68: both report 12,392 windows, 96.7% accuracy, macro F1 0.966, weighted F1 0.967 and 36 µs on STM32H7 — do not count as independent validations until the relationship between the studies is clarified.]

**SPQ14 - Was data transformation applied?**  
Yes: exponential moving average filtering, windowed statistical features (mean, std, min, max), derived features, z-score normalization.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early soft-fault detection before threshold violations).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Long-term field deployments under vibration/harsh conditions, larger real-world failure datasets, broader PLC/protocol compatibility, advanced cyber-threat models and formal verification for secure edge ML.

## 345 — CryoFormer-KANNet: An End-to-End Cloud--Edge Fault Diagnosis Framework for Semiconductor Cryopumps

**Cite:** `\cite{wang2026cryoformer}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Orange Pi 5 (8-core ARM CPU, 7.7 GB RAM, CPU mode) as edge node; training on workstation with Intel i7-13700H and NVIDIA GPU; piezoelectric accelerometer AC102-1A with JYDAQ-8 IEPE DAQ.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Experimental evaluation: training on a workstation (Intel i7-13700H + NVIDIA GPU, PyTorch 2.4.1) and CPU inference measured on an Orange Pi 5 edge device. Proposed cloud–edge architecture (Algorithm 1): edge performs DAQ, preprocessing and real-time inference; cloud handles storage, historical analytics, offline retraining and redistribution of updated models to edge nodes (retraining cycle described, not evaluated).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.8, PyTorch 2.4.1 (training) and PyTorch 2.8.0 on the edge; GZIP/Parquet in the CEC pipeline.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CryoFormer-KANNet: multiscale 1D-CNN front end + Transformer encoder + Kolmogorov–Arnold Network (KAN) classifier; baselines SVM, RF, CNN, LSTM, GRU, MSCNN, Transformer variants, SFC-LSIGAN; cloud analytics with linear regression, ARIMA, Isolation Forest.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact architecture (0.22 M parameters, 0.89 MB, 4.55 M FLOPs); uploading diagnostic results/key segments instead of raw signals; bandwidth-aware compressed transmission (no quantization/pruning).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Orange Pi 5 (CPU only, PyTorch 2.8.0, batch 1, 100 warm-ups, 10 x 1000 inferences): 4.11 ± 0.31 ms average single-sample inference (forward pass only, excludes file I/O, transmission and cloud processing), 0.22M parameters, 0.89 MB model, 4.55 M FLOPs; lower latency than Transformer variants on the same board (TST 4.75, TSL 7.75, TCN-Transformer 6.30 ms; baseline is other models, not cloud). Calculated: uploading the edge diagnostic output (56 bytes/sample) instead of a raw 4096-point float32 sample (16384 bytes) gives a 292.6x payload ratio / 99.658% bandwidth reduction (payload only, protocol headers excluded). Claimed: reduced transmission delay versus sending high-frequency raw vibration to the cloud; real-time alerts (no cloud latency measured).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Severe multisource noise and variable operating conditions causing nonstationarity; weak/coupled fault signatures; heavy spatiotemporal models vs edge resources; bandwidth of high-frequency data; sensor amplitude uncertainty.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not on-device. Proposed (not evaluated): closed loop of online edge diagnosis with offline cloud retraining and model redistribution.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarcity of cryopump fault data (requires disassembly and long tests, so faults artificially induced); noise; measurement uncertainty (±11.56% amplitude); risk of leakage between adjacent segments handled by chronological split.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.59 ± 0.08%, mean ± SD of 10 runs), recall, precision, F1 (all 99.59 ± 0.08%), specificity (99.95%), Cohen's kappa and MCC (99.54%), confusion matrix (2689/2700 correct), ROC-AUC, t-SNE, parameters, model size, FLOPs, inference latency, robustness under synthetic noise (Gaussian, impulse, harmonic, mixed; SNR −10 to 10 dB), field-recorded background vibration (98.58 ± 0.23%) and GUM-based ±11.56% amplitude uncertainty (99.39 ± 0.08%). Divergence: clean accuracy of the proposed model is 99.59 ± 0.08% in abstract/Table III but 99.59 ± 0.11% in Table VII and Sec. IV-H; CNN clean SD is ±0.97 (Table III), ±1.44 (text) and ±3.44 (Table VII); SFC-LSIGAN clean accuracy is 92.86% (Table III) vs 95.44% (Table VII).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (also current and temperature in the CEC architecture).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Semiconductor G–M cryocooler-based cryopumps (sealing seat, frame bearing, first-stage piston ring, second-stage displacer).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own ECP200(N) cryopump dataset made public on GitHub; generalization tested on public JNU, HUST, PU (Paderborn) and CWRU datasets.

**SPQ14 - Was data transformation applied?**  
Yes: segmentation into 4096-point non-overlapping samples reshaped to 16×256 (no normalization); edge pipeline with Kalman filtering, DTW alignment, wavelet denoising, outlier removal, interpolation, moving average.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault diagnosis including degradation levels).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud–edge collaboration for fleet-level monitoring, KAN-based classifiers, Transformer-based diagnosis of UHV/semiconductor equipment, metrological uncertainty-aware edge diagnosis; future work: fault-mechanism analysis linking vibration signatures to cryopump degradation and a model-driven PdM framework combining mechanism-based degradation models with data-driven learning for health state and RUL estimation.

## 361 — Calibrated Multi-Sensor Models for Early Defect Forecasting in Extrusion 3D Printing

**Cite:** `\cite{badour2026calibrated}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 5 (Cortex-A76) as acquisition and inference host; NVIDIA Jetson Orin NX; STM32H743ZI microcontroller (Cortex-M7) representative of printer mainboards; Intel RealSense L515 camera; thermocouples, DHT22, rotary encoder, load cell.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local edge inference design: models trained offline on a GPU (RTX 3060, PyTorch) and exported to ONNX for edge profiling on Raspberry Pi 5 and Jetson Orin NX, and run with a CMSIS-NN INT8 stack on STM32H743ZI (Measured latency benchmarks; predictive performance evaluated offline on held-out test jobs — no live in-loop deployment reported). Raspberry Pi 5 is the acquisition host; YOLOv8 vision (on Pi 5 or Jetson Orin NX) is used only for labeling; fine-tuning for new printers done offline.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.1, ONNX, CMSIS-NN (INT8 kernels), YOLOv8.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Logistic regression with EWMA features, Temporal Convolutional Network, GRU, lightweight Transformer; temperature scaling calibration; YOLOv8 for defect onset annotation; cost-sensitive thresholding.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Very compact models (7.9k–22.1k parameters); 8-bit integer CMSIS-NN kernels on STM32; causal short windows; choice of TCN for O(W) complexity.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low latency (TCN 1.21 ms on Pi 5, 8.5 ms on STM32H7) within the 200 ms control tick, enabling early warnings (~0.9 s lead time) before visible defects.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Heterogeneous sensors with different rates, noisy ground truth, uncalibrated overconfident networks, embedded compute limits, sensor drift (thermocouple offset, load-cell creep), missing data, distribution shift across printers.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not on-device; few-shot fine-tuning (~10% target data) for cross-printer transfer.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noisy labels (vision-based onset with human verification), class imbalance (~12% positives), leakage risk (job-level splits), missing data and sensor drift, distribution shift between printers/materials.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
ROC-AUC, PR-AUC, F1/precision/recall at threshold, confusion matrix, lead time, expected calibration error (ECE), inference latency and memory on Pi 5/Orin NX/STM32.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Nozzle and bed temperature, ambient humidity, filament feed (encoder), extrusion force (load cell); RGB/depth video for labeling.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
FDM/FFF extrusion 3D printers (Prusa MK3S+, Creality Ender 3 S1 Pro).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary dataset: 42 print jobs on a Prusa MK3S+ (PLA; 28 train/7 val/7 test; ~152,460 ticks) with defects induced by controlled perturbations formed the main benchmark corpus (Tables II–VI); 12 jobs on a Creality Ender 3 S1 Pro (~42,500 ticks) were used exclusively to evaluate cross-printer transfer (Table VII).

**SPQ14 - Was data transformation applied?**  
Yes: clock alignment and resampling to 5 Hz, zero-order hold, Hampel outlier filtering, sanity bounds, z-score normalization, EWMA features, causal sliding windows, horizon-based labeling.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive/preventive (early defect forecasting enabling preventive intervention).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Robustness to sensor dropouts and calibration drift, adaptive per-defect horizons, broader cross-printer/material transfer, calibrated edge models.

## 363 — WhisperNet: An On-Device TinyML Architecture for Real-Time Anomaly Detection in Industrial Machinery

**Cite:** `\cite{shoba2026whispernet}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H743ZI microcontroller (ARM Cortex-M7, 480 MHz, 512 KB SRAM, 2 MB Flash); ARM Cortex-M4/M7 MCUs in general.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on-device inference on the MCU (sensor node); model trained offline (TensorFlow) and deployed; only alerts/scores emitted.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.x, TensorFlow Lite for Microcontrollers, CMSIS-NN (v5.8.0), bare-metal C++ scheduler; Joulescope JS220 for power profiling.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
WhisperNet: hybrid 1D-CNN with depthwise separable convolutions and a squeeze-and-excitation-style temporal attention module (binary normal/anomalous); baselines 1D-CNN, 1D MobileNetV1, SVM.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Post-training INT8 quantization: model size ~168 KB → ~53 KB (a 68.5% reduction, ~3.2×; the paper states 'by ~75%', which does not match these sizes), 1.7× faster inference, 0.8% F1 drop; depthwise separable convolutions (4.5× fewer parameters), CMSIS-NN SIMD kernels, static tensor arena (~35 KB); TinyML.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on the STM32H743ZI Cortex-M7 MCU (DWT cycle counter; Joulescope JS220): 25 ms inference (INT8; 42 ms FP32) and 42 mW average active power during inference (2.5% duty cycle at 1 Hz). Battery life is Estimated/Calculated, with an internal divergence: the paper's own formula (2000 mAh / 6.95 mA) gives ~288 h (~12 days, as also shown in the Fig. 4 panel), but the text converts it to ~1650 days (4.5 years) and the conclusion claims multi-year operation; moreover the 85 mA active current used in the calculation (~280 mW at 3.3 V) is inconsistent with the measured 42 mW. Cloud latency '>500 ms' is cited only as a general reference (introduction/Table 1), without an equivalent comparative test. Claimed: negligible bandwidth, privacy preservation, low cost.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Severe MCU constraints (<500 KB memory, <100 mW, <300 MHz); high sampling rates and complex temporal patterns; deterministic real-time execution; binary-only scope and data-specific training.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise and variable loads in real-world data; need for augmentation (Gaussian noise, time warping); generalization to unseen machines (motor-wise split); temporal leakage avoidance.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1-score (94.2%), precision, recall, confusion matrix, inference latency (ms), flash and peak RAM footprint, active power (mW), duty cycle and estimated battery life.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (triaxial acceleration).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings of motor-driven systems (CWRU) and CNC spindle motors; target assets motors, pumps, gearboxes.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU bearing dataset plus proprietary CNC motor dataset (10 spindle motors, 6 months).

**SPQ14 - Was data transformation applied?**  
Yes: band-pass filtering, min–max normalization to [-1,1], 1 s windowing and resampling to 2048 Hz, data augmentation.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-fault identification, domain adaptation to other machinery, real-time streaming segmentation, energy-harvesting battery-powered TinyML nodes.

## 411 — Connected Electric Truck Powertrain: Non-Invasive Fault Detection using Ultra-Low Power Edge AI Sensor Network

**Cite:** `\cite{kadechkar2025connected}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ISM330DHCX MEMS IMU (accelerometer + gyroscope) with embedded Machine Learning Core, on the STMicroelectronics STWIN SensorTile Wireless Industrial Node (ARM MCU).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
On-sensor (in-sensor) inference at the edge/gateway level; models trained offline (Unico-GUI); decoding of outputs into classes at gateway or cloud; three-layer architecture (local ECU protection, edge gateway, cloud for long-term DSS).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
STM32CubeIDE, STDATALOG PYSDK (Python), Unico-GUI (UCF configuration files).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Decision Trees and an eight-decision-tree Random Forest on the MLC with 12-subclass splitting and LUT output mapping.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Uses the sensor's hardware Machine Learning Core (decision trees limited to 128 nodes/64 leaves; up to 8 DTs combined as a Random Forest), time-domain features only (FFT avoided to stay compatible with on-sensor processing), and 8-bit integer LUT output. Ultra-low power: maximum 1.5 mA in high-performance mode is the sensor datasheet specification (Claimed/datasheet, not measured).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured: on-sensor (ISM330DHCX MLC) real-time classification. Claimed/potential (not measured): minimized power consumption and bandwidth, addressing latency and energy limits of cloud solutions; 30–50% lower repair/maintenance costs cited from literature (planned vs emergency repairs) — downtime and costs were not measured in the experiment.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Invasive/inaccessible ECU sensors; hardware constraints of on-sensor ML; overlapping vibration patterns in transient modes (acceleration/deceleration) causing poor generalization and ambiguous outputs/false positives.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Overlapping signatures across operating modes; limited experimental data requiring additional collection; single-DT models overfit (<50% validation).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Measured (test bench, Experiment 5 validation of a model trained on Experiments 3–4): validation accuracy of the eight-DT Random Forest is 98.74% (single-DT models reached 95–98.42% training accuracy but <50% validation). Also reported: per-class accuracy (Table V: No Load 100%, Low Load 99%, Heavy Load 97%) and a confusion matrix (Fig. 8). Divergences: the Fig. 8 confusion matrix reproduces 98.74% overall (145,825/147,680) but gives per-class recall of 99.9% No Load, 100% Low Load and 96.3% Heavy Load. Table IV contradicts the text's claim of unique tuple-to-integer mapping: identical DT tuples map to different DT8 values (NLD→65 vs LLC/LLD→9; NLC→95 vs NLS/LLA/LLS→0), and HLC (heavy load) maps to 65, which is decoded as No Load. Classes are no load, low load and high load (each split into 4 operating modes, 12 subclasses), used on a bench to emulate normal, warning and failure conditions. No latency or energy metrics were measured.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (3-axis acceleration) and angular rate (gyroscope).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
High-voltage electric traction motor of a connected electric truck powertrain (rotor unbalance).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary test-bench data from five experiments at AIT (RHODAS project).

**SPQ14 - Was data transformation applied?**  
Yes: feature extraction on sensor (peak-to-peak, energy, zero-crossing rate), windowing (52 samples at 104 Hz), conversion to CSV.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (detection at potential-failure point of the DIPF curve, proactive maintenance).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Integrating machine learning cores into ultrasound sensors for earlier detection; temporal smoothing/majority voting; ultra-low-power AI sensor networks for EVs.

## 455 — Design and Implementation of a Flexible Edge Computing Architecture for a Multi-Application Industrial Inspection System

**Cite:** `\cite{chen2025design}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Industrial PC with multiple Intel Neural Compute Sticks (NCS, Myriad VPU) as AI accelerators; high-resolution camera and thermocouples.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local edge inference near the CNC machine (containerized models on separate NCS devices on an industrial PC); results sent via EII Message Bus to backend storage (InfluxDB) and Grafana dashboards (cloud center/user side). Training location/procedure not reported.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Intel Edge Insights for Industrial (EII), Docker containers, PyTorch, EII Message Bus, InfluxDB, Grafana; OPC UA/MQTT/Modbus support.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
U-Net segmentation for tool wear detection; 1D-CNN regressor for thermal (temperature) compensation.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Hardware acceleration with multiple NCS for parallel multi-task inference (3 NCS: 8.4 FPS, 3.8× vs CPU); no compression reported.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed: low-latency real-time inference at the production site, parallel multi-task execution without resource contention, scalability and flexibility versus cloud-centric platforms (e.g., MindSphere) — no latency or cloud comparison measured. Measured: tool-wear model throughput on the edge PC of 8.4 FPS with 3 NCS vs 2.2 FPS CPU-only (3.8x speedup; baseline is CPU-only on the same edge PC, not cloud).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Heterogeneity of devices, protocols (OPC UA, Modbus, MQTT) and data formats complicating integration; limited edge compute resources.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Heterogeneous data (images and time series); small training data handled by U-Net.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Frames per second (CPU vs 1–3 NCS); qualitative inference accuracy and latency; wear quantification.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Images of cutting tools and temperature (thermocouples on ball screw, spindle, bearings).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC machine tools (cutting tools, spindle, ball screw, bearings).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Not specified (own experimental images/data).

**SPQ14 - Was data transformation applied?**  
Not detailed (image preprocessing at edge).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool wear monitoring) and process control (temperature compensation).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Scalable containerized multi-task edge architectures, parallel AI accelerators, intelligent automation and future extensions.

## 552 — Edge Computing-Enabled Predictive Maintenance System with Multi-Protocol RTU Integration for Industry 4.0 Applications

**Cite:** `\cite{kim2025edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Modular RTU with ARM Cortex-M7 MCU (480 MHz, 1 MB Flash, 512 KB RAM), DSP blocks and optional Edge TPU coprocessor; fog-tier regional gateways; cloud servers.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–Fog–Cloud three-tier: RTUs perform real-time preprocessing and AI inference; fog gateways aggregate and do intermediate processing; cloud handles long-term analytics and model training (cloud training, edge inference).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
FreeRTOS, ONNX, TensorFlow Lite; protocols RS-485/Modbus RTU/TCP, OPC UA, MQTT; TLS 1.3, X.509, secure boot; Bayesian optimization for tuning.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Progressive pipeline: Isolation Forest (unsupervised), 1D-CNN, bidirectional LSTM with attention; ensemble anomaly detection.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorFlow Lite quantization (~4× smaller, <2% accuracy loss; CNN 2.4 MB, LSTM 4.1 MB); edge filtering and lossless compression (60%) to reduce data.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured (industrial testbed vs. tested cloud-only setup): response latency reduced 78% (312→67 ms); network traffic −46% (2.4→1.3 GB/day per RTU); throughput 50→150–200 msg/s; peak burst 100→300 msg/s; alerts <100 ms vs 250–350 ms. Measured: continued local operation during a 30-min network outage with no data loss. Claimed: data kept on premises improves privacy/security (not measured); 35–40% lower implementation cost than commercial platforms (Claimed/Calculated; baseline is commercial platforms, not cloud processing).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Heterogeneous legacy protocols; resource-limited RTUs; security; scaling to thousands of machines; operator trust and training.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (federated learning considered as future direction).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Lack of labeled failure data (unsupervised first stage); labels built from technician knowledge, repair records and statistics; outliers (IQR), missing values (interpolation/hold), unit heterogeneity, time synchronization (NTP).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision, recall, F1, ROC curves, inference time (Measured on industrial testbed: Isolation Forest F1 0.847/15 ms; 1D-CNN F1 0.923/23 ms; Bi-LSTM F1 0.971/41 ms; Bi-LSTM+Attention F1 0.974, P 0.974, R 0.977/45 ms); end-to-end response latency, network traffic, throughput; failure prediction rate (83% within 30–90 min), failure-time error (~4.6%), false alarm rate (6.2%), alert categorization accuracy (94%); MTTR, OEE, process error rate; third-party (KOPTI) validation: 99.43% accuracy, ensemble 96.42%, 98.6% communication reliability; ROI and cost savings (Calculated). Divergences: Table III 1D-CNN F1 0.923 is inconsistent with its precision 0.928/recall 0.941 (recalculated F1 ~0.934; text gives 0.912–0.934); Table IV reports $80M annual downtime savings while text/abstract report >$214M ($180M + $26M + $8.5M); 192% first-year ROI conflicts with stated payback of 'just over two years'.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, temperature, pressure, current, acoustic (sound).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC machines, industrial pumps, conveyor belts, assembly robots, turbines and motors.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary industrial testbed data (≥1000 h per machine type).

**SPQ14 - Was data transformation applied?**  
Yes: IQR outlier detection, interpolation/hold-last for missing data, unit standardization, NTP synchronization, sliding-window statistical features, compression.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (failure prediction 30–90 min ahead) and preventive maintenance optimization.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Coordination of multiple edge clusters at scale, federated learning across factories, blockchain device authentication, AI-based intrusion detection, incremental Industry 4.0 adoption.

## 567 — Edge-Enabled Predictive Maintenance with Autoencoders: A Real-Time Approach

**Cite:** `\cite{martins2025edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3B (ARMv8-A) edge device versus cloud container (Google Cloud Run).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local edge inference on Raspberry Pi compared with cloud-hosted inference; models trained offline on a local machine.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, TensorFlow Lite (Python and C++ runtimes, cross-compiled C++ binaries), Google Cloud Run.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Unsupervised autoencoders: MLP-AE, Variational AE, Sparse AE, LSTM-AE (best accuracy, 94.4%), Convolutional AE; percentile and IQR thresholding of reconstruction error.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight autoencoder architectures and conversion to TFLite with C++ runtime on Raspberry Pi 3B; feature reduction by removing correlated variables; quantization/pruning proposed as future work.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured mean latency (Table 4) — VAE: 60 µs with TFLite C++ on Raspberry Pi vs 399.1 ms with PyTorch in a cloud container (Google Cloud Run); LSTM-AE: 2.5 ms vs 400.9 ms. The 'up to ~7,000×' gain is the fastest case and also reflects the change of runtime (PyTorch → TFLite C++), not only edge vs cloud. Claimed: autonomy without network dependence, real-time anomaly detection.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Cloud latency and connectivity reliability; underutilization of edge devices; model updating, performance monitoring and coordination at the edge; lack of validation on real industrial systems.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented (on-device training/adaptation noted as limitation and future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Severe class imbalance (3.2% fault records in the full dataset) and scarce labeled fault data (motivating unsupervised AEs trained only on normal data); ambiguous intervals around failures (excluded via pre/post-failure buffers); redundant correlated variables. Divergence: the test set used for the detailed LSTM-AE report (Table 3) is ~52.5% anomalous (52,642 of 100,197), not 3.2%, so its precision/recall/F1 do not reflect the native imbalance.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, mean inference latency over 100 runs per model and deployment environment (PyTorch cloud, PyTorch RPi, TFLite Python RPi, TFLite C++ RPi).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Air pressure (several points), oil temperature, motor current and digital status signals (compressor, valves, flow).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Air Production Unit (compressor) of Porto Metro trains.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Real-world Porto Metro APU dataset (MetroPT, 1.5 million records at 1 Hz) with annotated failures from prior research.

**SPQ14 - Was data transformation applied?**  
Yes: exclusion of pre/post-failure buffers, z-score standardization, correlation-based feature removal, sequences of 32 time steps.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (real-time anomaly detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Federated learning across edge devices, quantization and pruning, explainable AI, hybrid LSTM/feedforward architectures, on-device training and adaptation.

## 604 — Enhancing Predictive Maintenance in Mining Mobile Machinery Through a Hierarchical Inference Network

**Cite:** `\cite{delafuente2025enhancing}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-WROOM-32 sensor node with Bosch BMI270 IMU, microSD and LiPo battery; Raspberry Pi 4 Model B (8 GB) gateway; cloud servers (DigitalOcean/AWS GPU). A preliminary benchmark (Fig. 7) of data and video analytics compared Raspberry Pi, NVIDIA Jetson Orin and AWS cloud execution times.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Hierarchical adaptive inference (ESN-PdM): inference dynamically switched among on-sensor, on-gateway and on-cloud modes via heuristics based on anomaly history, battery and queue size; models trained centrally and deployed in three sizes; cloud can push updated models.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, TensorFlow Lite, TensorFlow Lite for Microcontrollers with ESP-NN, ESP-IDF, FastAPI, MQTT (Eclipse Mosquitto), Celery, Redis, Zlib, BLE Protocomm provisioning.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM-FCN variant (LSTM + 1D-CNN routes with fully connected layers) in large (cloud), medium (gateway) and tiny (sensor) versions; adaptive inference heuristics.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TFLite conversion; dynamic-range quantization (gateway) and full INT8 quantization (sensor); post-training pruning with polynomial decay (65% and 50% sparsity); gzip compression; sensor model ~170× smaller than cloud model; TinyML.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured (single sensor node in a mining warehouse, sending simulated forklift data with anomaly probability 0.3, ~30 min): average inference latency 3.33 ms in sensor mode vs 148.15 ms gateway vs 641.71 ms cloud. Measured with PPK2 on an ESP32 DevKit: sensor-node energy per cycle 2.00 J (onboard/sensor mode) vs 3.58 J (offboard, gateway or cloud mode) — ~44–45% lower in sensor mode; gateway and cloud energy excluded from the balance. Divergence: abstract says latency reduced 'up to 30%' and energy ~45%; conclusion says edge latency -30% ('under 500 ms'), gateway -15% vs cloud, '50% energy savings' and gateway latency 146.15 ms — inconsistent with the measured values (sensor ~99% and gateway ~77% lower latency than cloud). Estimated (calculated from per-cycle consumption for a 1,400 mAh battery, Table 9): battery autonomy of 65 h if operating exclusively in offboard (external) mode and 104 h exclusively in onboard (local) mode — bounds, not a discharge test of the adaptive mode (the conclusion's claim that dynamic switching 'extended' battery life from 65 to 104 h is not measured). Also (Claimed): privacy (raw data stays local), operation without connectivity; Estimated: lower annual cost (sensor mode ~USD 4 vs cloud ~USD 1,644).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Remote rugged sites with unreliable connectivity; MCU memory limits (~120 KB contiguous); accuracy loss with compression; battery constraints; trade-offs between accuracy, latency and energy; secure node provisioning.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented (adaptation is of inference location, not model learning; models can be updated remotely).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Labels assigned from daily maintenance engineer diagnostic reports (not event-based); non-stationary operating conditions in mining.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy and recall per class (Table 7: cloud 99.38%, gateway 94.06%, sensor 91.40%); divergence: the conclusion reports '94.5% classification accuracy' and F1 0.92–0.94, which do not appear in any results table. Model size/complexity, energy per operation and per cycle (mJ, measured with PPK2), estimated battery-life bounds (65–104 h, calculated), inference latency per mode (measured), cost and ROI (estimated).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration: 3-axis acceleration and 3-axis angular velocity (IMU).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Mining mobile machinery: Toyota 8FG45N forklift.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary forklift condition monitoring dataset (>25,000 labeled sequences over three months).

**SPQ14 - Was data transformation applied?**  
Yes: 10 s windows at 50 Hz, INT8 quantization of inputs, Zlib compression for transmission.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance / condition monitoring (prescriptive maintenance discussed in maturity model).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive hierarchical edge–gateway–cloud inference, TinyML model compression, scalable PdM for remote mining operations, energy-aware battery-powered sensing.

## 641 — FL-Transformer: A Privacy-Preserving Approach for Predictive Maintenance of Distributed Industrial Equipment Using Multi-Sensor Edge Intelligence

**Cite:** `\cite{li2025fl}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B and Intel NUC edge devices; cloud server Intel Xeon E5-2680 v4.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge federated learning: edge devices perform preprocessing, local training (full, incremental fine-tuning, federated updates) and real-time fault detection; cloud performs secure federated aggregation, global model optimization and version management (local + collaborative training).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.8, PyTorch 1.10, CUDA 11.2, WebSocket communication, RSA–AES encryption; FedAvg/FedProx/median aggregation.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight Transformer (channel splitting, two-head attention, 1D convolution branch, GELU fusion); LSTM-based state classifier for adaptive sampling; baselines LSTM, GRU, 1D-CNN, Transformer, TCN.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight architecture (~25k parameters, ~1/5 complexity of standard Transformer); dynamic adaptive sampling (1–5 Hz) to reduce resource consumption; circular buffer.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Raspberry Pi 4B (Table 4, lightweight vs standard Transformer on the same device, not vs cloud): inference latency 49.3 vs 87.2 ms (−43.5%), memory 65.7 vs 158.3 MB (−58.7%), CPU 38.2% vs 65.2% (−41.4%). Note: the abstract/introduction attribute the 58.7% reduction to resource/network bandwidth consumption, while the table supports it as memory. Federated vs centralized (Table 5): accuracy 91.5% vs 91.8%, F1 85.9% vs 86.5% (−0.6%); divergence: the abstract claims a 3.2% accuracy improvement over centralized approaches (introduction: over conventional methods), which is not supported by Table 5. Claimed: privacy preserved (raw data stays local); reduced communication (not measured).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Data privacy and security, constrained edge compute, heterogeneity of devices, bandwidth and latency of cloud-centric fusion, malicious/faulty FL clients, data imbalance across clients.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Incremental fine-tuning with newly acquired data on edge plus periodic federated updates from cloud; model rollback/version control.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Data imbalance (fault proportions 6–15%), heterogeneous sensors and sampling rates across equipment, label-flipping attacks; augmentation with Gaussian noise.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, AUC, inference latency, memory, CPU usage, power; FL vs centralized vs local comparison; robustness of aggregation strategies.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature, vibration, current, voltage, pressure, flow.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotary machinery, pump systems, motors and control valves.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Self-constructed (proprietary) industrial sensor dataset.

**SPQ14 - Was data transformation applied?**  
Yes: z-score normalization, sliding windows (50/10), Gaussian noise augmentation.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault prediction).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Privacy-preserving federated edge learning, lightweight Transformers for industrial time series, robust aggregation against malicious nodes, adaptive sampling.

## 866 — AI-Driven Multimodal Predictive MaintenanceFramework for Industrial Electric Motors

**Cite:** `\cite{senthilkumar2025ai}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 for edge inference; ADXL355 tri-axial MEMS accelerometers, ACS712 current sensors, omnidirectional microphones, 24-bit ADCs.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge inference on Raspberry Pi after offline training (MATLAB); cloud-based analytics pipeline in the architecture.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (training), ONNX/ONNX Runtime for edge deployment; Bayesian optimization (TPE).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Bayesian-optimized Random Forest (best, 93.02%) compared with XGBoost, Gradient Boosting, SVM-RBF, 1D-CNN, ANN/MLP; persistence logic for alarms.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
ONNX conversion reducing model storage to 8.4 MB; classical RF chosen for efficiency.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Raspberry Pi 4: 145 ms mean latency (preprocessing 45, feature extraction 62, inference 28, I/O 10 ms), CPU <68%, ONNX model 8.4 MB. Separate economic projections (not measured): annual savings of US$2.1–4.8 million derived from a calculation assuming 180 h baseline downtime, $50,000/h and the 38% downtime reduction; 65–70% lower implementation cost vs cloud-dependent systems is an estimate in the economic analysis, without detailed field comparison with a cloud system. The 75% latency reduction vs cloud is attributed to literature.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Controlled fault induction not representing natural degradation; electromagnetic interference and temperature effects on sensors; sensor bandwidth limitations; generalization across manufacturers.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (transfer and federated learning as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Laboratory-induced faults vs non-linear natural fault evolution; noise/interference; outliers (Hampel filter); distribution shift (CWRU validation).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (93.02%), precision (92.8%), recall (93.1%), macro-F1 (92.9%), per-class precision/recall/F1, confusion matrix, training time, statistical significance (p < 0.001, bootstrap 95% CI 91.8–94.2%), false alarm reduction with persistence logic (62%), external validation accuracy on CWRU (91.7%), inference latency breakdown on Raspberry Pi 4 (145 ms, Measured), CPU utilization, model size; economic savings/ROI are projected from assumptions. Divergence: the overall row of Table I (92.8% / 93.1% / 92.9%) does not match the per-class values (recalculated macro ≈92.0% precision, 91.8% recall, 91.9% F1; support-weighted ≈92.1% / 91.8% / 91.9%); test support in Table I totals 6,880 samples, whereas 20% of the stated 180,000 feature vectors would be 36,000.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Tri-axial vibration, motor current and acoustic signals.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
AC induction, DC and BLDC motors and alternators (12 configurations).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary 240-hour experimental dataset; external validation with public CWRU bearing dataset.

**SPQ14 - Was data transformation applied?**  
Yes: DC offset removal, 50 Hz notch filtering, anti-aliasing, Hampel outlier filtering, 4096-point windowed FFT, RMS/kurtosis, BPFI/BPFO and THD features.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (vs reactive and preventive).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Natural fault evolution field data, environmental noise rejection, federated and transfer learning, physics-based digital twins for maintenance optimization.

## 692 — An Optimized Edge-AI Approach for Industrial Predictive Maintenance

**Cite:** `\cite{barbadekar2025optimized}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3 microcontroller (dual-core Xtensa LX7) with PZEM-004T energy sensor.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local on-device inference (TinyML on ESP32-S3) with results periodically sent to a cloud server for storage, visualization and remote access (two-layer edge + cloud interface); training offline (location not stated). Divergence: Sec. III.D claims only results are transmitted, while Sec. III.E says the backend stores both raw sensor values and AI outputs.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite for Microcontrollers (TinyML).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight neural network anomaly classifier (safe vs abnormal) on electrical parameters.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Pruning (34.84% fewer parameters) and 8-bit weight quantization (~70% memory reduction).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on ESP32-S3: inference <50 ms per sample; pruned + 8-bit model fits in SRAM. No cloud baseline measured; the only comparison is that prior cloud-based IoT monitoring works (residential/hybrid) reported 90–97% accuracy vs 100% here in controlled lathe tests (different data and tasks). Claimed (not measured): no dependency on continuous connectivity, reduced bandwidth (only results transmitted), data privacy, low cost suitable for SMEs. Divergence: Sec. III.D says only results are transmitted, whereas Sec. III.E says the cloud backend stores both raw sensor values and AI outputs; the Limitations section also acknowledges cloud dependence for storage/visualization.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Microcontroller memory/compute limits for complex/multi-class models; trade-off between model size and accuracy; controlled lab evaluation; cloud dependence for visualization.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented (incremental learning on the edge proposed as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited dataset diversity (laboratory states only); controlled conditions; real-world noise and load variability.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy 100% in a controlled test on lathe machines (412 safe and 393 abnormal samples; precision, recall and F1 = 1.00 for both classes), confusion matrix, inference time, parameter reduction and memory usage. The authors note performance may be lower in real-world conditions.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Electrical/energy parameters: voltage, current, active and reactive power, energy, frequency, power factor.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial lathe machines.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary dataset collected from lathe machines.

**SPQ14 - Was data transformation applied?**  
Not detailed (local preprocessing; timestamp intervals as features).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Industrial-scale testing, Edge-AI accelerators (Coral TPU, Movidius VPU), incremental on-device learning, federated learning, safety-critical connectivity-limited domains.

## 694 — An Interpretable Hybrid Fault Prediction Framework Using XGBoost and a Probabilistic Graphical Model for Predictive Maintenance: A Case Study in Textile Manufacturing

**Cite:** `\cite{velasco2025interpretable}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-based Particle IoT acquisition platform (ADXL345 accelerometer, DHT21 temperature, SCT013 current clamp, PMS5003 particulate sensor); NVIDIA Jetson Nano for edge inference benchmarking; Cisco gateway and Particle.io cloud with InfluxDB.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
IoT data acquisition at edge with transmission to cloud database (SmartFlow PdM platform); models trained offline and benchmarked for edge inference on Jetson Nano; full edge optimization planned as future work.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Particle.io cloud, InfluxDB, MP9 CMMS; XGBoost; Hill Climbing with BIC for Bayesian Network structure learning.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid XGBoost classifier plus structure-learned Bayesian Network (probabilistic graphical model) with consensus-based decision fusion; compared with CNN, VAE+LSTM, GA+RBM+LSTM, Multi-attention+TCN, ABGRU.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Computationally efficient models (compact DAG and tree ensemble) suitable for edge; no explicit compression.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-latency inference on edge (43.1 ms on Jetson Nano) without cloud-based inference; reduced reliance on centralized infrastructure planned.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Trade-off between accuracy and interpretability; incomplete/noisy data; computational requirements; static BN lacking temporal memory; generalization beyond a single machine type.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (adaptability via data-driven structure learning; real-time feedback loops as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Missing/corrupted values from communication losses (imputation), noise, heterogeneity; imprecise time alignment of maintenance-log labels; class imbalance; Encoder faults underrepresented.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Measured on proprietary test set (third month): precision, recall, F1 (emphasis on high-degradation class) — XGBoost P 0.997, R 0.994, F1 0.967; BN P 0.849, R 0.850, F1 0.865 (Table 5); hybrid BN+XGBoost Accuracy 0.89, Precision 0.87, Recall 0.86, F1 0.85, AUC-ROC 0.90 vs CNN/VAE+LSTM/GA+RBM+LSTM/Multi-attention+TCN/ABGRU (Table 6); RMSE per time frame (hybrid 15.41/13.03/12.21, reported average 14.47) and PHM08 Score (no values given); confusion matrices; inference latency on Jetson Nano (hybrid 43.1 ms/sample). Divergences: XGBoost F1 0.967 (Abstract/Table 5) vs 0.943 (Conclusions); Table 5 F1 inconsistent with its P/R (XGBoost implies ~0.995, BN ~0.850); hybrid (Table 6) far below XGBoost alone (Table 5) without explanation; Table 7 average RMSE 14.47 ≠ mean of TF values (~13.55) and baseline 'Average' column contains AUC-like values; RMSE reported on TF1/TF2, which are the training/validation frames.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, temperature, electrical current, particulate matter.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Multi-needle textile quilting machine (bearings, belts, encoders, control modules).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary industrial dataset (~3 months of quilting-machine operation at Grupo Wendy, 1 Hz IoT sensor data) labeled with MP9 CMMS maintenance logs and operator reports; chronological split TF1/TF2/TF3 (~9200/~8400/~9000 records) for training/validation/test. Divergence: Sec. 2.2 reports ~220,000 records collected, whereas Sec. 2.9 reports ~26,600 (Sec. 2.8.2: ~27,000) records. Not publicly available (on request).

**SPQ14 - Was data transformation applied?**  
Yes: synchronization/resampling, imputation, low-pass filtering and smoothing, RMS/kurtosis/spectral entropy, rolling-window statistical features, degradation labeling.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early fault detection and root-cause diagnostics) aligned with ISO 55001 asset management.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Dynamic Bayesian Networks, edge deployment of hybrid models, multi-machine generalization, RUL estimation and digital twins, explainable/trustworthy AI.

## 696 — Predictive Maintenance Edge Artificial Intelligence Application Study Using Recurrent Neural Networks for Early Aging Detection in Peristaltic Pumps

**Cite:** `\cite{Montes_S_nchez_2025}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Four STM32 MCUs: NUCLEO-F401RE (Cortex-M4), 32L4R9IDISCOVERY (Cortex-M4 ultra-low power), STM32F746G-DISCO (Cortex-M7), B-U585I-IOT02A (Cortex-M33 ultra-low power); ST SensorTile.box sensor kit for data acquisition.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on-device inference on MCUs; models trained offline on PC GPU; cloud only discussed as complementary.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.10, TensorFlow 2.9.1, Keras 2.9.0, STM32CubeIDE (deployment and power estimation tools), FP-SNS-DATALOG1 firmware.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Recurrent neural networks: one or two layers of GRU or LSTM (2–64 nodes) with batch normalization, dropout, dense and softmax (939 models trained).

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Selection of simplest architectures and low sampling frequencies via accuracy–complexity method; STM32CubeIDE balanced RAM/inference-time optimization; no quantization used.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on MCUs (deployed via STM32CubeIDE): inference times from 0.39 ms to 1463.91 ms; magnetometer models <4 ms, accelerometer models >16.46 ms; STM32F746G-DISCO (Cortex-M7) fastest for all models; A2 not viable (exceeds 500 ms on all boards and RAM of STM32F401RE). Best overall combination (selected for lowest consumption): M3 model on B-U585I-IOT02A (STM32U585), 1.39 ms inference, 0.9% flash and 0.5% RAM. Estimated (not measured): average current computed with Eq. 6 from inference time and active/idle currents given by the vendor's power simulation tool (STM32CubeIDE) plus sensor consumption: 0.15–0.69 mA for magnetometer models (0.17 mA for M3 on B-U585I-IOT02A), 0.93–26.44 mA for accelerometer models; divergence: abstract gives the consumption range as 0.15–5.30 mA (5.30 mA is the maximum on B-U585I-IOT02A only). No cloud baseline. Claimed: coexistence with control/communication tasks, privacy and reduced traffic.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited MCU RAM (largest model exceeded RAM); RNN training cost; noise from nearby devices in field; different operating conditions (speed, liquid, tube); long-term monitoring.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small dataset from few cassettes; need for varied operating conditions; environmental noise; long-term failure data unavailable.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, sensitivity, specificity, precision, F1 (weighted and macro), confusion matrix, RAM/flash usage, inference time, estimated average current consumption (vendor simulation tool, Eq. 6). Most complex model (A2): 22,767 parameters and 157,912 bytes of RAM.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acceleration (accelerometers), angular rate (gyroscope), magnetic field (magnetometer); audio recorded but not used.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Peristaltic pumps (tube cassettes) of a biomedical device.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own dataset made public (Universidad de Sevilla repository).

**SPQ14 - Was data transformation applied?**  
Yes: unlabeled data removal, frequency downsampling, 0.5 s overlapping windows (no normalization).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (aging detection to replace preventive tube replacement).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Magnetometer-based condition monitoring, ultra-low-power edge AI, field deployment protocols, varied operating conditions, long-term PdM vs preventive comparison.

## 709 — Hybrid Machine Learning and AI Model for Predictive Maintenance in Industrial IoT Environments

**Cite:** `\cite{prakash2025hybrid}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B edge device (stated by the authors as 1.5 GHz ARM Cortex-A53, 4 GB RAM); training workstation (Intel Xeon W-2245, NVIDIA RTX A4000, 64 GB RAM).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge inference on Raspberry Pi with offline training on workstation; edge–cloud deployment with dashboard (edge-only for some domains).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.10, TensorFlow 2.15, XGBoost 2.0; MQTT and OPC-UA gateway.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid Temporal Convolutional Network encoder + Gradient Boosting Decision Module (TCN–GBDM) for fault classification and RUL; baselines RF, LSTM, CNN-BiLSTM, DRL ensemble, GCN-attention.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight architecture designed for edge (no explicit compression).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Raspberry Pi 4 Model B (baseline = other models on the same edge device, not a cloud deployment): average latency 42.7 ms vs 84.9 ms DRL ensemble, 96.2 ms CNN-BiLSTM, 64.1 ms Edge-AI Hybrid [15] (divergence: paper claims 55% lower latency than DRL ensemble, recalculated 49.7%; claims inference time 'halved' vs [15], recalculated −33%); CPU 62.8%, memory 1,394 MB, energy 1.47 Wh (−8.7% vs [15]), uptime 99.92% (Table IV). Accuracy 98.03% vs 96.11% DRL ensemble (paper says 2.2% higher; difference 1.92 pp). Estimated downtime reduction of 212 h for the CNC milling line (Table V; abstract: 212 production hours in 9 months; divergence: Discussion says 'over 200 hours yearly'). Abstract: missed failures reduced from 147 to 84 (divergence: 84 is the false alerts per month in Table V).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise and varying loads degrading temporal models; computational intensity of advanced models; false alerts; unseen operating regimes and sensor drift; longer training time.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Claimed continuous adaptation to streaming data; adaptive retraining and federated fine-tuning proposed as future work.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Class imbalance for rare failure types; noise; sensor drift; unseen operating regimes.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.03%), precision, recall, F1, inference time; RUL MAE, RMSE, RUL score, lead time; CPU, memory, energy, uptime; false alerts per month and estimated downtime reduction (hours).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, temperature, spindle speed, acoustic emission, electrical load/current.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
23 CNC milling machines; cross-domain tests on hydraulic pumps, air compressors and bearing units.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary plant telemetry: 118 sensors per machine (vibration, temperature, acoustic, current) distributed across 23 CNC milling machines, 9 months, 84,320 windows; cross-domain evaluation on hydraulic pump and air compressor datasets.

**SPQ14 - Was data transformation applied?**  
Yes: adaptive median filtering, z-score normalization, 50% overlapping windows, downsampling, STFT and wavelet energy features.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early failure prediction and RUL) supporting preventive scheduling.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Uncertainty quantification, self-calibrating cross-domain architectures, federated adaptive retraining.

## 746 — On-device Fault Classification for industrial environments: leveraging hierarchical CNNs for energy efficiency

**Cite:** `\cite{vashishth2025device}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 (edge device).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on-device inference (embedded AI) with offline training.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Not reported.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hierarchical conditional CNN (C-CNN): Decision Tree and Random Forest first stages, escalating to CNN (on Mel-spectrograms) based on data complexity (ZCR, spectral density, spectral centroid) and confidence thresholds; baseline CNN.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Adaptive/dynamic inference (early-exit style cascade) running lightweight models first and complex CNN only when needed; discusses pruning/quantization as alternatives.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Raspberry Pi 4 over the 384-sample test set, including 0.1 s measurement wait times (Table I; bench power supply, multimeter, current clamp and oscilloscope): C-CNN model 2 consumed 1,032.31 J vs 1,735.55 J for the baseline CNN on the same device (~40.5% less energy) and took 124.3 s vs 221.3 s (~43.8% less total time), with 85.73% vs 88.13% accuracy; model 1: 1,578.66 J (~9.0% less), 188.7 s (~14.7% less), 89.00%. Divergence: the abstract claims 55.95% energy reduction and the conclusion 'up to 54.11%', model 1 '1.69% less energy', and latency reductions of 52.57% / 'at least 18.17%', none matching Table I; the text also labels the 1,032.31 J result as 'model 1'. Baseline is a non-optimized CNN on the same edge device, not a cloud deployment. Claimed: reduced cloud reliance, no transmission overhead, faster response and data security.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Balancing accuracy with limited compute and energy; footprint limits; background industrial noise; dependence on preprocessing and complexity estimation limits transferability; threshold tuning.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Industrial background noise; transferability to new datasets/environments requires tuning.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, average current, total runtime and energy (J) for inference over the 384 test samples including wait times, measured with power supply, multimeter, current clamp and oscilloscope (Table I).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic (audio from microphones).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Compressed air systems (leak detection: vent and tube leaks).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public IDMT-ISA-Compressed-Air dataset.

**SPQ14 - Was data transformation applied?**  
Yes: Mel-spectrograms; complexity features (ZCR, spectral density, spectral centroid).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Diagnosis / predictive maintenance (fault classification).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Reinforcement learning or feedback-based adaptive model grouping, dedicated classifier to predict need for further stages, generalization across datasets.

## 747 — On-Device Anomaly Detection in Conveyor Belt Operations

**Cite:** `\cite{martinezrau2025ondevice}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Low-power MCUs: Raspberry Pi Pico (RP2040) and Arduino Nano 33 BLE Sense Lite (nRF52840 with FPU).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local real-time inference on MCUs; models trained offline on PC; sensor averages sent to central server for logging.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.8, scikit-learn 1.2.2, TensorFlow 2.13, emlearn 0.19.3 (C code), LiteRT, arm-none-eabi-g++, DEEPCRAFT Studio (labeling), SMOTE.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
TinyML classifiers: Decision Tree, Random Forest, Extra Trees, XGBoost, Gaussian Naive Bayes, MLP; threshold-based duty-cycle detection, pattern-matching rules, median filtering.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Post-training 8-bit integer full quantization; low-computational tree models and small MLP; conversion to C code.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Deployed on MCUs (real-time inference on Raspberry Pi Pico and Arduino Nano 33 BLE Sense Lite); energy per inference reported in Table 5. Evidence type divergence: contributions say energy was measured, but Sec. IV-B calls them 'energy consumption calculations' and Table 3 lists datasheet current (52 and 75 µA/MHz); no measurement instrument is described (likely Calculated). Raspberry Pi Pico: 82.7→13.3 µJ (Approach-2) and 40.9→20.6 µJ (Approach-3) from 32-bit float to 8-bit integer, i.e., INT8 quantization reduced energy by 83.9% and 49.6%. Arduino Nano 33 BLE Sense Lite (FPU): 18.8→13.7 µJ and 26.5→24.4 µJ (−27.1% and −7.9%). INT8 also reduced program memory (Approach-2: −46.4% Arduino, −44.4% Pico) with similar RAM and no loss in F1. Low memory use allows coexistence with conveyor control; real-time inference. No cloud baseline.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Recognizing abnormal cycles; generalization across datasets and machine aging/drift; retraining needed for new machines; labeling effort.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Class imbalance (few abnormal cycles), time-consuming expert labeling, machine drift/wear and maintenance changing data distributions, seasonal temperature effects on oil viscosity.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1-score per class and micro-average (sed_eval with temporal tolerance), detection rate, energy per inference (µJ, per board and numeric format; Table 5), program memory and RAM.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Hydraulic high/low pressure and motor speed (encoder).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Hydraulic mining conveyor belt.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary industrial datasets DS1 and DS2 (~170,000 one-minute samples each).

**SPQ14 - Was data transformation applied?**  
Yes: one-minute averaging, differential pressure, moving-average features, SMOTE/SMOTEN balancing, median filtering of labels.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Anomaly detection for predictive maintenance supporting targeted preventive maintenance.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Advanced feature engineering, RNN/transformer models for temporal dependencies, few-shot learning, unsupervised learning on unlabeled data, ultra-low-power 8-bit MCUs.

## 68 — A Secure Industrial IoT Power Supply Architecture with Embedded Machine Learning

**Cite:** `\cite{tran2026secure}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H7 microcontroller (480 MHz; exact part number not reported) for inference and control; ESP32 Wi-Fi gateway for cloud telemetry; Mitsubishi FX5U-32MT/ES PLC for Modbus RTU/SCADA tests; prototype built around a commercial 60 W isolated flyback AC–DC stage with voltage/current sensors, RTD temperature channel and digital humidity sensor.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on-device inference (no cloud dependency) with offline training; cloud used only for telemetry/monitoring dashboard via HTTPS/TLS; Modbus RTU to SCADA.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
STM32Cube.AI (C code generation with fixed-point kernels); Modbus RTU, TLS 1.2/HTTPS, SipHash-2-4, WebSocket dashboard.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Two-stage cascade: rule-based threshold screening plus quantized MLP neural network (two hidden ReLU layers, softmax) over statistical window features.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
8-bit integer quantization of the neural network, fixed-point inference eliminating floating point; model 20 kB Flash, 5.3 kB SRAM.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on STM32H7: QNN inference 17,406 cycles = 36.3 µs at 480 MHz (<3% jitter), 20 kB Flash and 5.3 kB SRAM; deterministic timing and local protective actions without cloud dependency. Claimed (not measured against a cloud alternative): independence from cloud avoids latency, availability risks and data sovereignty concerns. For context, measured cloud telemetry RTT was 153 ± 46 ms (plus 1,188 ms one-time TLS handshake), but no cloud-based inference baseline was evaluated.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Integrating SCADA communication, cybersecurity and ML in constrained controller; harsh environments (temperature, humidity, EMI); need for real-world fault signatures.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (adaptive site-specific learning proposed as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Labeled data obtained by inducing faults in lab; need to expand dataset with diverse real-world fault signatures.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.7%), precision, recall, macro/weighted F1, confusion matrix, inference cycles/latency, Flash/SRAM, Modbus latency, BER, cryptographic overhead, cloud telemetry latency. [Possible overlap of experimental evidence with article 337: both report 12,392 windows, 96.7% accuracy, macro F1 0.966, weighted F1 0.967 and 36 µs on STM32H7 — do not count as independent validations until the relationship between the studies is clarified.]

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Voltage, current (AC RMS and DC), temperature, humidity.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial power supply (AC–DC switched-mode power supply).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary lab dataset (12,392 labeled telemetry windows from induced faults). [Possible overlap of experimental evidence with article 337: both report 12,392 windows, 96.7% accuracy, macro F1 0.966, weighted F1 0.967 and 36 µs on STM32H7 — do not count as independent validations until the relationship between the studies is clarified.]

**SPQ14 - Was data transformation applied?**  
Yes: exponential moving average filtering, statistical window features (mean, std, min, max), load slope, dew-point margin.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (incipient fault/degradation detection) plus protective fault detection.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Extended field trials, adaptive learning for site-specific patterns, formal security verification, secure IIoT devices integrating ML.

## 855 — Investigation of the Capabilities of Artificial Intelligence in Predictive Maintenance of Technical Equipment

**Cite:** `\cite{safiullin2025investigation}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano (4 GB, quad-core Cortex-A78) edge node; STM32H7 acquisition board; MEMS accelerometer, Rogowski current probe, fibre-optic Pt100 sensors; 80-core cloud server for digital twin.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–cloud continuum: self-supervised pre-training in cloud on digital-twin data; real-time inference and local fine-tuning (5 SGD epochs every 6 h) on edge; federated aggregation (FedProx) in cloud; edge continues standalone if connectivity is lost.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
CUDA kernels, Modelica/OpenModelica with FMI 2.0, MQTT, Protocol Buffers, gRPC, balenaOS containers, OPC UA/REST, Optuna, AdamW; ONNX runtime planned.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Contrastive self-supervised learning (InfoNCE) with 1-D depthwise-separable CNN front-end + 4-layer Transformer encoder; FedProx federated learning; differential privacy; baselines 1-D CNN, XGBoost, centralized Transformer.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization with per-channel calibration (18 MB model), depthwise-separable convolutions, 8-bit weight quantization and top-k sparsification of federated updates (6.5 MB/round).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on NVIDIA Jetson Orin Nano: 2.4 ms end-to-end inference latency at 1.18 W, with more than 60% CPU headroom and an 18 MB INT8 model. There is no cloud-inference baseline, so no latency or energy advantage over the cloud is quantified. Reported for the pilot: average energy overhead of 1.4 Wh/day per edge node (the article does not reconcile this with a continuous 1.18 W draw, about 28 Wh/day). Measured communication: 6.5 MB per six-hour federated round. Claimed/by design: raw data stays on-site (privacy/GDPR via federated learning, differential privacy and secure aggregation), reduced bandwidth, and standalone operation when connectivity is lost.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Label scarcity, data/model silos due to privacy, concept drift, edge compute and power constraints, non-IID data, connectivity reliance (5G URLLC), digital twin fidelity limits, integration into PLC hardware.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Yes: periodic local fine-tuning on edge (five local epochs every six hours) with FedProx aggregation; confidence-triggered pseudo-labelling and replay (20% synthetic twin samples) for concept drift. The 60% reduction in catastrophic forgetting vs naïve fine-tuning was obtained in a six-month simulated ageing study; forgetting rate <2.8% vs 7–11% under induced load-profile shifts.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarcity of labeled fault data, rare failures, concept drift (wear, regime changes, retrofits), non-IID data across sites, privacy constraints.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision, recall, F1 (0.92), AUPRC, RUL RMSE and NASA score, forgetting rate (simulated ageing / induced shifts), inference latency (2.4 ms), power draw (1.18 W), communication payload (6.5 MB/round), MTBF (+14%); pilot of 12,000 h had a single true alert, 19 days in advance; downtime cost avoided €32,500 is estimated.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (6-axis accelerometer), phase current, temperature.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor drives (7.5 kW) with bearings.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary testbed data (12,000 h pilot on induction-motor drives) plus synthetic digital twin data. Divergence: abstract, setup and conclusion state five motor-drive rigs, while the deployment text states ten 7.5 kW drives. The pilot contained only one real bearing failure.

**SPQ14 - Was data transformation applied?**  
Yes: Tukey windowing, wavelet denoising, STFT spectrograms, min-max normalization, time-series augmentations.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection and RUL).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Self-supervised and federated learning, digital twins for synthetic data, on-device continual learning, porting to PLCs, ultra-low-bandwidth codecs, multi-fault diagnostics.

## 894 — UAV Inspection System for Natural Gas Pipelines Based on Multimodal Perception and Edge Intelligence: Theory, Practice and Verification

**Cite:** `\cite{chen2025uav}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson AGX Orin (128 TOPS) edge node; DJI Mavic3 Enterprise UAV with Sony IMX586 camera, Hikvision H10 thermal imager, Lainike MA300 laser methane detector; intelligent hangar.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge–end three-tier architecture: UAV terminal acquisition, edge node runs defect and leak detection locally (offline capable), only abnormal data uploaded to cloud digital twin platform for global monitoring and LSTM risk prediction.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT; YOLOv8; digital twin platform (GIS, BIM, SCADA integration); SM4 encryption.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
YOLOv8 with CBAM and SE attention modules (YOLOv8-CBAM-SE) for small defect detection; LSTM risk prediction; convection–diffusion gas leak model solved by finite volume.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight YOLOv8 variant (3.9 M parameters) with TensorRT optimization (128 FPS).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Detector performance (Table II): mAP@0.5 92.3% on the public COCO small-target subset and 95.8% on the self-built dataset; 128 FPS with TensorRT on Jetson AGX Orin. Field pilot results (Jiaxing, reported; Table IV, baseline = traditional manual inspection, not cloud): leakage warning delay 2.1 min vs >15 min; single inspection time 8 h -> 1.5 h; crack recognition 65% -> 95.8%; blind-area ratio 38.7% -> 4.2%. The text also claims edge processing is 'nearly 8x faster' than traditional cloud processing (average 15 min); no cloud configuration was measured in the same setup. Divergences: the edge event is described as 1.2 s identification + 0.9 s push (2.1 s) while the warning delay is given as 2.1 min; 15/2.1 = 7.1x, not ~8x; Table IV's 320% improvement for inspection time does not match 8 h -> 1.5 h (81% reduction, 5.3x faster). Claimed: data transmission -92% (only 5–8% abnormal data uploaded), offline operation >4 h.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Airspace approval, data security (interception risk), extreme weather affecting batteries and motors, small target detection in complex backgrounds.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small and vague defect features masked by complex backgrounds; multi-source data fusion; sensitive critical infrastructure data.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detector: mAP@0.5 (92.3% on public COCO 2017 small-target subset, 95.8% on self-built Jiaxing dataset), recall for 0.1 mm cracks (91.2% vs 67.5% YOLOv8), parameters, FPS; gas-leak model: positioning error (1.5–3.8 m) and time per localization; field (vs traditional inspection, Table IV): leak warning delay (2.1 min vs >15 min), inspection time, crack recognition accuracy, blind-area ratio; system false alarm rate (3.2%), ROI (2.8). Divergences: 92.3% (public-dataset mAP) is called 'crack detection accuracy' in the contributions; 95.8% (self-built mAP) is reused as 'crack recognition accuracy' in the pilot (Table IV) and 'hidden danger recognition rate' in the abstract; Table IV's 320% improvement for inspection time does not match 8 h -> 1.5 h.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Visible light images, thermal infrared, methane gas concentration, wind speed.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Natural gas pipelines.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public COCO 2017 small-target subset plus proprietary Jiaxing pipeline defect dataset (100,000 images).

**SPQ14 - Was data transformation applied?**  
Yes: denoising and image enhancement at edge; spatiotemporal registration of multimodal data.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (inspection and risk prediction; planned maintenance based on corrosion rate trends).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Hydrogen fuel cell UAVs, federated learning for multi-enterprise data sharing, robotic arm automatic repair, digital twin closed-loop.

## 898 — A Containerized Edge AI Predictive Maintenance Infrastructure for Rotating Components Using Continuous Wavelet Transform Images and Transformer UNet Autoencoder for Industry 4.0

**Cite:** `\cite{keshavarz2025containerized}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin NX (Arm Cortex-A78AE CPU, Ampere GPU, 16 GB RAM) as edge node for LITA inference evaluation; cloud cluster for training.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Serverless containerized edge-to-cloud (Kubernetes/KubeEdge): training in the cloud and real-time inference on edge nodes (evaluated: LITA inference on Jetson Orin NX); offline-capable edges; HI construction and insights in cloud. Proposed (described as a future implementation): cloud-side data drift detection triggering retraining and automatic redistribution of models and normalization coefficients to the edges.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Kubernetes, KubeEdge, MQTT/Mosquitto, CRI-O/Containerd, Edge Mesh, MLflow (MLOps CI/CD), SQLite.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LITA: Lightweight IIoT Transformer UNet Autoencoder (unsupervised, trained on healthy CWT images) for health indicator construction; compared with vanilla CNN autoencoder and other HI methods.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight model design (1.4 M parameters, 5.7 MB, ~699 MFLOPs); ablation of Transformer blocks, d_model and MLP size for edge efficiency.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed (no cloud baseline measured): reduced latency and bandwidth, continued operation when the cloud connection is lost, security and scalability of edge processing. Measured on Jetson Orin NX (not compared with cloud): LITA inference ~16.8 ms per image, ~184 MB memory (batch 8), ~699 MFLOPs, runtime ~215 s for the whole test set.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Need for significant processing resources and complexity of scalable AI on edge; deep models need large data and degradation-stage data; overfitting; data drift.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented: data drift detection, cloud retraining and automatic redeployment of updated models/normalization coefficients to edges (CI/CD MLOps with MLflow) are described as a proposed workflow — the 'Data Drift Detection' function 'will be implemented'.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Lack of labeled data and degradation-stage data, limited historical data for new components, data drift, noise (tested with SNR 5–30 dB).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Monotonicity, robustness, trendability of health indicator; MFLOPs, memory usage, inference time, runtime, parameter count.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (accelerometer).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating components – rolling bearings.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public IMS bearing dataset.

**SPQ14 - Was data transformation applied?**  
Yes: filtering and normalization, Continuous Wavelet Transform (complex Morlet) into RGB images, HI smoothing.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (degradation prognosis / health indicator).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Supervised RUL estimation from HI, multi-signal HI (temperature, acoustic, current, thermography), other components, anomaly detection integrated in IIoT architecture, containerized Edge MLOps.

## 899 — A Computational Intelligence Framework for Industry 4.0-based Intelligent Motion Control using AI-Integrated PLCs

**Cite:** `\cite{mayaluri2025computational}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Industrial edge PC (Intel Core i7-9700, 16 GB RAM, Windows 10 IoT, fanless) in control cabinet with Bosch Rexroth XM21 PLC and IndraDyn S servo motors; training on workstation with NVIDIA RTX 4080.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Hybrid: real-time control and inference fully at edge (industrial PC communicating with PLC via OPC UA); cloud MySQL used only for logging and analytics; offline training on workstation.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.11, TensorFlow 2.14, TensorFlow Lite, Scikit-learn 1.3, Pandas, NumPy, CODESYS 3.5/IndraWorks (IEC 61131-3), OPC UA, MySQL, Node-RED.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Feedforward neural network (self-optimizing control), fuzzy logic inference, Random Forest (95%), SVM, Decision Tree for predictive maintenance; RNN and DRL discussed.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorFlow Lite float16 quantization.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Three distinct measured times: (1) median inference on the edge computer ≈6.8 ms (P95 ≈12.4 ms); (2) PLC–edge closed-loop round trip ≈18 ms (including PLC scan cycle and network transport); (3) motion-control response time 200 → 140 ms vs the traditional PLC — the 30% reduction refers to this last pair. Real-time control kept on the edge (cloud only for analytics/logging).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
AI training overhead and periodic retraining, integration with heterogeneous legacy PLCs (protocols, firmware), cybersecurity risks, computational overhead.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (periodic retraining mentioned as requirement).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Need for substantial historical and real-time datasets.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Measured on the XM21 PLC + industrial PC setup over 30 trials: response time (200 vs 140 ms, -30% vs traditional PLC), motion error (5.2% vs 3.1%, -40%), predictive maintenance accuracy (RF 95% vs 70% for traditional PLC; DT 88%, SVM 91%), with SD and 95% CI (CIs for motion error and accuracy are reported in 'ms', a unit error); ROC/AUC (1.00) and confusion matrix (divergence: confusion matrix 138/140 No Fault + 60/60 Fault = 198/200, i.e. 99% accuracy, 100% recall, vs 95% accuracy reported elsewhere); edge inference latency (median 6.8 ms, P95 12.4 ms) and closed-loop latency (~18 ms); t-tests/ANOVA; energy savings (20%) and downtime reduction (40%) given only in a qualitative cost-benefit table (Table 8) without measurement method.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature, vibration, current, motion errors, position, velocity, load, torque, humidity.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Servo motors / PLC-based industrial motion control systems.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary dataset (~25,000 samples from IoT sensors on IndraDyn S servo motors).

**SPQ14 - Was data transformation applied?**  
Not detailed (data preprocessing with Pandas/NumPy).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (vs. reactive).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge AI, deep reinforcement learning for autonomous optimization, blockchain logging, digital twins, cybersecurity.

## 958 — Resource-Efficient Edge AI Solution for Predictive Maintenance

**Cite:** `\cite{artiushenko2024resource}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B (4 GB, ARM) with MCP3008 ADC and DuraAct P876.SP1 piezo surface transducer.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local edge processing and real-time inference with local server/database on the microcomputer (no internet dependency); only results/metadata would go to central server or cloud; offline training.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Not explicitly reported (open-source software, language/ML libraries not named); SSH (PuTTY), VNC (RealVNC), SCP (WinSCP); random grid search for hyperparameters.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
k-NN, SVM, Random Forest, stacked model with logistic regression meta-learner, 1D-CNN.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
No compression; optimized acquisition loop; 1D-CNN chosen for lower computational complexity; feasibility of uncompressed models evaluated.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Raspberry Pi 4 (Table 3): 1D-CNN 94% accuracy, F1 0.82, 156 ms per prediction; stacked model 97%, F1 0.89, 472 ms (close to the 500 ms update interval); k-NN, SVM and RF 88–91% (0.093–0.181 s). Claimed (not measured): reduced latency, independence from internet connectivity, data privacy and security, reduced central server load, bandwidth and energy savings, per-machine tailoring.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited compute and memory on edge devices, ML libraries mostly for x86 not ARM, data loss at high sampling rates, stacked model may lose real-time capability, scaling and versatility across equipment.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Highly imbalanced dataset (91.94% vs 8.06%), manual labeling via microscope wear measurement, high variance of tool life.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy and F1-score on the test set (stacked 0.97/0.89, 1D-CNN 0.94/0.82, SVM and RF 0.91/0.81, k-NN 0.88/0.72), runtime per prediction on the Raspberry Pi vs the 0.5 s update interval (real-time capability), data acquisition loss.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Mechanical deformation / force-related voltage signal (piezo transducer, vibration-like).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC milling machine cutting tools (tool condition monitoring).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own experimental dataset (proprietary).

**SPQ14 - Was data transformation applied?**  
Yes: segmentation into windows, statistical features (mean, RMS, kurtosis, skewness, std, variance, max, min), normalization, one-hot encoding.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool condition monitoring), contrasting with inefficient preventive maintenance.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Testing robustness in various industrial settings, leveraging advances in edge hardware for Edge AI PdM.

## 972 — A Deployable Edge Computing Solution for Machine Condition Monitoring

**Cite:** `\cite{Zhao_2024_I2MTC}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 WROOM 32E microcontroller (dual-core, 520 KB RAM) with MEMS accelerometer on a custom low-cost board (<$30), Li battery.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–cloud: feature extraction and TinyML inference on the edge device; only features, diagnosis results or selected raw data sent to cloud; model training in cloud (cloud training, local inference).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite, FreeRTOS, C++, MQTT 5.0, Python and JavaScript cloud apps.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Feature-based neural network (2 hidden layers of 64 neurons) on 32 or 10 time/frequency-domain features (RMS, kurtosis, crest factor, mean frequency etc.); reputation-based aggregation over 15 windows.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TinyML: feature selection reducing model size by 60% (10 features), FFT-based efficient feature extraction, dual-core FreeRTOS acquisition, hibernation mode for power saving.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on the ESP32 edge device (one-hour hibernation scenario, Table II): wake-up & connection 95.3 mA, 3.5 s, 1100.7 mJ; edge fault diagnosis 75.9 mA, 5.7 s, 1427.7 mJ; deep sleep 0.02 mA, 3590 s, 236.9 mJ (3.3 V). Estimated autonomy of ~27 days for the 500 mAh battery. Divergence: recalculating from Table II (~2765 mJ or ~0.233 mAh per hour) gives ~2,150 h (~89 days), not 27 days. No cloud baseline measured. Claimed: overcomes limited bandwidth and outdated hardware, reduces cloud storage/compute (space complexity O(n) to O(1) per node), low cost (<USD 30 per unit).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited RAM/compute on MCU precluding complex models, continuous high-frequency sampling without data loss, power consumption for battery devices, phase loss fault hard to distinguish.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (federated learning proposed as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Short windows may miss fault signatures; generalization across environments.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy (93.6%, 91.2%, 95.7%, 100% with aggregation), confusion matrices, measured current/voltage/time per task and energy per task (mJ) used to estimate battery life (Table II), signal fidelity vs commercial sensor.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (horizontal and vertical).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (SpectraQuest Machinery Fault Simulator: phase loss, bowed rotor, faulted bearings, unbalanced rotor).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own experimental dataset (proprietary).

**SPQ14 - Was data transformation applied?**  
Yes: windowing (1024 samples, 50% overlap), time- and frequency-domain feature extraction (Welch PSD via FFT), feature selection.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (machine condition monitoring and fault diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Federated learning across edge devices, deployment in real plants, low-cost TinyML devices.

## 973 — A detailed study on algorithms for predictive maintenance in smart manufacturing: Chip form classification using edge machine learning

**Cite:** `\cite{lazzaro2024edgepd}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32 microcontrollers: NUCLEO-H743ZI2 (480 MHz), B-U585I-IOT02A (160 MHz), NUCLEO-F401RE (84 MHz).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local inference on microcontrollers (edge ML); models trained offline on desktop.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB R2021 Classification Learner, Python, TensorFlow (.h5), STM32CubeIDE with X-CUBE-AI.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural networks (MLP, best trade-off); compared with decision trees, discriminant analysis, SVM, KNN, ensembles; Linear Predictive Analysis (Durbin) for features.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
No compression needed (small models); model selection by accuracy–prediction speed–memory (MACC, RAM, Flash) trade-off.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on STM32 boards (Table 10): inference time 0.026–2.101 ms depending on model and board (e.g., 1NN 0.026 ms on NUCLEO-H743ZI2 vs 0.224 ms on NUCLEO-F401RE; 4NN 0.289/0.984/2.101 ms on H743ZI2/U585I/F401RE). Energy per inference calculated with E = V·I·t (Eq. 1) from inference time (Fig. 11): the mid-range B-U585I-IOT02A consumes the least energy (Calculated). The comparison with cloud latency ('tens of milliseconds') is discussed in the text without an equivalent cloud inference benchmark. Claimed: bandwidth reduction, privacy, independence from network connection.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited computational power and storage of edge devices; non-linear relation between speed, power and cost of hardware; long-term model lifecycle (drift, retraining).

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (MLOps automated retraining proposed as future work).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small unbalanced dataset (210 observations); model drift and aging over time; data security during retraining.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy: MATLAB Classification Learner (29 models, 5-fold CV) 95–99%; TensorFlow NNs on desktop (Table 8) 95.24%, 99.40%, 99.40%, 98.20% (divergence: conclusion says 96–98%, abstract 98%; Fig. 10 confusion matrix covers 209 samples with 44 in class 0 vs 210 observations/45 in class 0 in the dataset); training time, prediction speed, MACC, RAM/Flash (Table 9); inference time measured on STM32 boards (Table 10: 0.026–2.101 ms); energy per inference calculated by E = V·I·t at 3.3 V (current not reported; divergence: Fig. 11 values in Joules up to ~0.14 J are inconsistent with sub-ms/ms inference times); energy efficiency (MACC per J).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Cutting forces (three components via piezoelectric dynamometer).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Lathe / turning process (chip form classification).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (non-public) experimental dataset reused from a previous study [44] (D'Addona et al., 2007): 210 observations of three cutting force components measured with a Kistler 9263 dynamometer during longitudinal turning of carbon steel (classes: snarled 45, short 90, short spiral 75).

**SPQ14 - Was data transformation applied?**  
Yes: Linear Predictive Analysis spectral features (4 coefficients per force component).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (vs corrective and preventive/time-based).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
MLOps for automated retraining and performance monitoring, Edge AI for delay-sensitive PdM.

## 981 — An Echo State Network-Based Light Framework for Online Anomaly Detection: An Approach to Using AI at the Edge

**Cite:** `\cite{bonci2024echo}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B (quad-core 1.5 GHz, 1 GB RAM) connected to Seneca S604 smart meter (Modbus TCP/IP).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: training and inference performed locally on the Raspberry Pi (local training); anomaly results sent to cloud dashboard for further processing and reports.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python; CodeCarbon (CO2 measurement); Adam optimizer for LSTM baseline.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Echo State Network (reservoir computing, ridge-regression readout) for next-step prediction with error-standard-deviation anomaly detector; LSTM baseline.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight ESN with one-shot ridge regression training (no backpropagation through time), enabling on-device training.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured (Table 3, ESN vs LSTM baseline, both on the same Raspberry Pi 4; no cloud baseline measured): training time 9.5 s vs 2,100 s; test time 4.47 s vs 7.39 s; lower CO2 emissions estimated with CodeCarbon (training 3.85×10⁻⁵ vs 0.0085 kg CO2; test 8.70×10⁻⁵ vs 0.0086 kg CO2). Divergence: the Discussion states '99.65% fewer computational resources (4.5 s compared to 2100 s)', mixing ESN test time with LSTM training time (training-time reduction from Table 3 is 99.55%). Claimed (not measured): real-time detection and immediate response, reduced data transmission, bandwidth, privacy and latency issues vs cloud-only processing, lower costs and power consumption on low-spec hardware.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Generalization across produced items (aluminum vs steel changes electrical signatures), high input dimensionality, labeling faults aligned with timestamps, machine performance degradation.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Proposed: ESN can be continuously updated at the edge as a replay-based continual learning technique; continuous learning pipeline planned as future work.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Null data when machine off, irrelevant fields, labeling difficulty, need for longer time series, product-dependent variation, system degradation over time.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Effectiveness metrics on the test set (binary classification): accuracy (ESN 85% vs LSTM 80.88%), precision (97.17% vs 96.33%), recall (75.15% vs 67.96%), F1 (86.25% vs 79.83%; divergence: recalculated from the published precision/recall, F1 = 84.75% for ESN and 79.70% for LSTM). Efficiency metrics measured on Raspberry Pi 4: training and test time (TR_Time, TS_Time) and CO2 emissions for training and inference estimated with the CodeCarbon library.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Electrical parameters acquired by the smart meter (88 variables used: voltage, current, active/apparent/reactive power, power factor, THD, current harmonics, frequency); the evaluation focused on the third harmonic of the current.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Automated press machine for metal filter production (hydraulic press, unwinding spindle, motors).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary industrial dataset (SIFIM Srl, 269 time series × 300 steps × 88 features).

**SPQ14 - Was data transformation applied?**  
Yes: data rectification, cleaning, min-max normalization, sequential splitting, labeling.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance via anomaly detection.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Continual learning pipelines at the edge, integration of production planning data, green/low-carbon AI, reservoir computing for embedded AD.

## 1015 — Optimizing Lstm-Based Temperature Prediction Algorithm for Embedded System Deployment

**Cite:** `\cite{dagostino2024optimizing}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B as fog Concentrator; Arduino Nicla Sense ME sensor nodes (Bosch sensors, BLE).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fog computing: local hub (Concentrator) aggregates sensor data and runs LSTM inference in Docker containers; external users via WAN; model pre-trained offline.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.11, TensorFlow 2.15, scikit-learn 1.2.2, NumPy, Pandas, Docker/Docker Compose, Node.js (node-ble), BlueZ; TinyML considered but not used.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM (one LSTM layer of 50 units plus two dense layers) for temperature time-series forecasting.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Selection of appropriate embedded hardware and tuning model weights; TinyML considered for future (no compression applied).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed (no cloud baseline measured): local fog processing on the Concentrator accelerates response times and improves security and privacy via sandboxed Docker containers. Measured on Raspberry Pi 4: prediction time ~200 ms for the original model and 343 ms after retraining with spike patterns (divergence: the article says the refinement 'reduced' prediction time to 343 ms, although 343 ms is higher than ~200 ms); LSTM container CPU 105.4% and 1.01 GB memory.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
LSTM computational demand on limited hardware (high CPU/memory usage), poor prediction of abrupt spikes not represented in training data.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (model retrained offline with spike patterns; transfer learning proposed).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Training data lacking abrupt fluctuations (spikes), NaN/zero values and outliers removal.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
RMSE (model test RMSE 0.1838; climatic-room experiments 0.0419-0.6735 per Table I; sudden-spike case RMSE >2.80 before retraining with spike patterns), prediction time (~200 ms; 343 ms after refinement - divergence: described as a reduction although it is higher), CPU and memory usage and Docker build time on Raspberry Pi 4 (Table II).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature (also humidity and pressure collected).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Capping machines (AROL J0700) in bottling production line.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary AROL J0700 machine data (1,019,663 measurements) plus climatic room experiments.

**SPQ14 - Was data transformation applied?**  
Yes: removal of NaN/zero values and outliers, sliding window of 20 values.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (temperature forecasting to anticipate faults).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
TinyML deployment, testing on real machines with ≥20 nodes, transfer learning, sandboxed third-party algorithms on fog hubs.

## 1144 — Artificial Intelligence of Things based approach for anomaly detection in rotating machines

**Cite:** `\cite{Mian_2023}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B (Cortex-A72, 4 GB RAM) edge device with MPU6050 MEMS accelerometer; relay module for remote ON/OFF control.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
End–edge–cloud: data acquisition, storage, feature extraction and SVM inference at the edge; decisions sent to web-based AIoT platform for remote monitoring and control; training on local machine.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Not reported (custom web development framework for AIoT platform).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SVM (RBF kernel) deployed; compared with Gaussian Naive Bayes, weighted k-NN and RNN.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Choice of computationally light SVM with statistical features over RNN for edge deployment.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured elapsed time from detection to AIoT platform update over Wi-Fi: 0.39 s on average for the gear test rig (GTR); at 19 Hz, 0.65 s for the bearing test rig (BTR) and 0.59 s for the induction motor (IM) — these are per-test-rig values, not a general inference latency. Claimed: reduced transmission burden and delay, protection against cyber threats, operation without internet availability.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Implementing algorithms on edge devices with remote monitoring cost-effectively; misclassification at higher speeds for multi-class problems; low-cost sensor noise.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Not reported.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy per classifier and speed (Tables 3, 6 and 9; SVM: GTR 100%, BTR 91.02–99.33%, IM 93.64–99.92%). Also precision, recall, F1, specificity, MCC, kappa and confusion matrices (Tables 4–5, 7–8, 10–11). Divergence: the IM 29 Hz confusion matrix (Table 10) gives 94.10% accuracy, consistent with Table 11 P/R 0.941, while Table 9 and the Conclusion state 93.64%. Real-time platform tests (Table 12, 27 random tests per machine): GTR all correct; BTR 1 error at 23 Hz; IM 2 errors at 29 Hz. Divergence: the text says 2 BTR errors at 29 Hz, but Table 12 shows 3. Measured average elapsed time to the AIoT platform update over Wi-Fi (Sec. 5.4 text): GTR 0.39 s; at 19 Hz, BTR 0.65 s and IM 0.59 s. No energy or power metric.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gear test rig, bearing test rig and induction motor (rotating machines).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own experimental laboratory datasets (proprietary).

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows (75% overlap), nine statistical features (mean, RMS, min, max, std, kurtosis, skewness, peak-to-peak, energy), normalization to [−1,1].

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly/fault detection with remote control).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Enhanced AIoT designs with more control parameters for remote monitoring and control.

## 1162 — Machine Learning based Real Time Predictive Maintenance at the Edge for Manufacturing Systems: A Practical Example

**Cite:** `\cite{Ringler_2023}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano Developer Kits (edge computing, 10 W max; diagnostic models run without GPU in the reported tests), PCs (one replaying the PHM 2021 dataset in real time; CPU used for comparison), Raspberry Pi 4 (Mosquitto MQTT broker), smartphone/touchscreens for display. CN0549 vibration sensor shown only in the architecture as an optional live acquisition source (Proposed; not used in the reported experiments).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Distributed edge architecture: feature calculation and diagnosis on Jetson Nano edge nodes near sensors (or diagnosis on central CPU), with possibility of local model learning (distributed ML); InfluxDB storage on PC or cloud; MQTT and VPN.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NVIDIA JetPack ML container, CuPy, scikit-learn, PyTorch, MQTT (Mosquitto), InfluxDB, Grafana.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Supervised ML: Neural Networks (best), Decision Trees, Random Forest, KNN, SVM, Gaussian Naive Bayes; feature selection (Relief, mRMR, SPEC, DT, RF).

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Feature selection to reduce dimensionality and computation; parameter optimization for low resources planned.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured: execution time of the neural-network diagnostic model ~65 ms per sliding window on Jetson Nano without GPU (less than window duration, several hundred ms); Decision Trees 80 ms on the same board; NN on a CPU/PC without GPU 40 ms. Claimed: low latency and high bandwidth handling of real-time big data; distributed ML at edge nodes.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Obtaining separate fault data; real-time constraints; overfitting with many features.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Partially: the paper states models can be trained online or offline (70% training) and are tested online in real time on sliding windows (30%); edge devices can learn local ML models. The 65 ms measurement supports diagnosis (inference) time only; the cost of online model updating is not demonstrated.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Difficulty obtaining separate fault data; possible signal nonlinearities.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, error rate, sensitivity, specificity, precision, recall, F1, confusion matrix, execution time per sliding window (diagnosis/inference: NN 65 ms and DT 80 ms on Jetson Nano without GPU; NN 40 ms on CPU).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (two sensors: motor and screw).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial oil-injection screw compressor.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public PHM 2021 Data Challenge dataset.

**SPQ14 - Was data transformation applied?**  
Yes: low-pass filtering, sliding windows (512–2048 samples, overlap), time-domain features (statistics, energy, kurtosis, entropy), normalization, feature selection.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (diagnostics).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-site distributed architectures, parameter optimization for low-resource devices, distributed ML at the edge.

## 1176 — A Self-Powered Predictive Maintenance System Based on Piezoelectric Energy Harvesting and TinyML

**Cite:** `\cite{Chen_2023_ISLPED}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
nRF52832 BLE SoC microcontroller (low-cost MCU) powered by piezoelectric cantilever energy harvester (battery-free) with energy-aware circuit.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on-device inference (TinyML) on battery-free end device; only diagnosis result transmitted via BLE (optionally to cloud); offline training.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
scikit-learn, micromlgen (model conversion), nRF5 SDK.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Decision Tree, Random Forest (best, 99%), SVM, Logistic Regression, KNN.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TinyML with converted lightweight models (RF <100 KB), ultra-small data length (5 points) and low sampling rate (60 Hz), intermittent operation, energy harvesting.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured (lab prototype on vibration platform): battery-free intermittent operation powered only by the piezoelectric harvester (on/off thresholds 3.1 V/2 V, oscilloscope waveforms), correct on-device diagnosis beacons received within 20 m. Claimed (no measurement or cloud comparison): energy savings by transmitting only the diagnosis result instead of raw data, data privacy, independence from servers, no battery replacement; milliwatt-level MCU power is cited from the literature for TinyML in general, not measured here.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Battery replacement cost for many devices, energy supply/demand balance, signal distortion from half-wave rectification and low sampling, common-ground issues.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
No public self-powered sensor dataset; distorted signals; unknown anomalies detected via low confidence threshold.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (RF up to 99% for 4 classes, data length 5, 60 Hz; offline 5-fold cross-validation with default sklearn models, not measured on-device), accuracy vs data length and sampling rate (40/60/80 Hz, 3- and 4-class), model size (RF <100 KB). On-device validation is qualitative only: intermittent operation waveforms and correct BLE beacons received within 20 m. No on-device latency or energy figures.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (piezoelectric self-powered sensor voltage).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Simulated vibrating machine (vibration platform).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own experimental dataset (>2000 s).

**SPQ14 - Was data transformation applied?**  
Yes: normalization, missing value imputation.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition-based).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Self-powered TinyML systems, simultaneous energy harvesting and sensing, ubiquitous AIoT.

## 1214 — Asymmetric HMMs for Online Ball-Bearing Health Assessments

**Cite:** `\cite{puertosantana2022asymmetric}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Aingura CMAI compute module: embedded system with Xilinx ZU3 Zynq UltraScale+ SoC (four Cortex-A53 cores + programmable logic); IMI 607A61 accelerometer.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local edge processing: acquisition, feature extraction, novelty detection, online model update (local training) and RUL prediction run on embedded device near sensors (single Cortex-A53 core).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
C++ (GCC 10.2) with igraph and OpenBLAS libraries; hardware performance counters for profiling.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Online asymmetric hidden Markov models (As-HMM) with Bayesian network emissions, Page sequential test and Chernoff bounds for concept drift/novelty detection, Viterbi-based health index, linear regression for RUL; compared with WPD-HMM, AHMM, APCMD.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Code optimization and profiling (instruction mix, cache misses, arithmetic intensity) to parametrize the algorithm for limited computing power; As-HMM minimizes parameters; data reduction by keeping only fundamental-frequency amplitudes.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on the CMAI embedded node (single Cortex-A53 core of ZU3 SoC), with the data stream simulated by replaying stored CSV data: mean per-step times on FEMTO up to 1.16 ms (novelty detection), 6.03 ms (model update), 2.44 ms (RUL prediction); on the own mechanical setup these were 8.73x, 15.1x and 9.37x higher (more data and hidden states); feature extraction requires ≥1.6 s of acquisition plus 1.5 s processing. Claimed: real-time processing of data streams close to the sensors (edge) without needing run-to-failure data. No comparison with cloud processing; latency, energy and privacy vs. cloud not evaluated.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
No run-to-failure data, natural degradation and concept drift, real-time constraints in embedded electronics, code sensitivity to data structures/memory, low vectorization, operational threshold tuning.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Yes: online As-HMM updates itself as data arrive, adding hidden states when the Page test/Chernoff bounds detect concept drift (novel trends) in the data stream.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarce and expensive run-to-failure data, highly unbalanced data, multiple failure modes, noise, nonstationary degradation and concept drift.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
BIC score evolution, health index behaviour, RUL predictions and uncertainty, execution times per phase, IPC, cache misses (MPKI), instruction densities.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (accelerometer), force, temperature.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Ball bearings (rotating machinery; testbed with Bosch servomotor).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public FEMTO/PRONOSTIA bearing dataset plus proprietary mechanical testbed run-to-failure data.

**SPQ14 - Was data transformation applied?**  
Yes: frequency-domain features (BPFO, BPFI, BSF, FTF fundamental frequencies), RMS smoothing every 50 samples.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (health assessment and RUL).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Online novelty detection without run-to-failure data, adaptive models for concept drift at the edge, code/data-structure optimization for embedded deployment.

## 1216 — Federated Learning for Autoencoder-based Condition Monitoring in the Industrial Internet of Things

**Cite:** `\cite{Becker_2022}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B (ARM Cortex-A72, 4 GB) edge training nodes; GCP e2-medium VMs and AMD EPYC commodity server for comparison.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Federated learning: local training and anomaly detection on on-premise edge devices; cloud aggregation node (FedAvg) distributes global model (local + cloud-coordinated training, no raw data shared).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Multi-arch Docker containers; LSTM autoencoder with Adam (deep learning framework not named); Bayesian optimization for HPO.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM Autoencoder for unsupervised anomaly detection via reconstruction error (MSE) with statistical threshold; FedAvg aggregation; baseline centralized LSTM-AE.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight model working on single-batch windows (window 100) to reduce memory; smaller LSTM layer (128 vs 512) for efficiency; downsampling; cold-start incremental training.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed: data privacy (raw data stays on site; only weight differences shared) and robustness to unreliable/expensive remote connections. Calculated: network usage reduced by up to 99.2% (≈6.3 MB of weights per machine over 25 rounds vs. transmitting all raw training data to the central server of the centralized LSTM-AE baseline of Ahmad et al.), computed from dataset sizes and weight transmissions rather than measured traffic. Measured: memory 2–3 GB per FL worker vs 9–11 GB on average for the centralized baseline; comparable detection performance (avg F1 99.4% on the industry dataset). Raspberry Pi 4B could not hold the full Set1/Set3 datasets, so on-device training relied on the simulated cold-start scenario.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited memory of edge devices (full datasets did not fit on Raspberry Pi), unreliable low-bandwidth networks, privacy constraints, heterogeneous devices/CPU architectures.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Simulated arrival of new measurements in a cold-start scenario: the number of available training windows grows each federated round/epoch (64 more windows each time, e.g., 640 in round 10 and 6,400 in round 100), reproducing continuous data acquisition on Raspberry Pi workers; periodic federated rounds update the global model.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Sparse anomaly data per machine, lack of labels (unsupervised), data privacy restrictions preventing sharing, few anomalies in industrial dataset.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1, precision, recall (avg F1 99.4%), reconstruction error/anomaly score, training time per epoch, memory usage, network usage reduction.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (accelerometer, 3-axis).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and industrial rotating machines.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public NASA IMS bearing dataset plus proprietary industrial rotating machine dataset (5 machines).

**SPQ14 - Was data transformation applied?**  
Yes: resampling of the NASA IMS bearing data from 20,480 Hz to 4,096 Hz (industrial rotating machines were kept at their own acquisition rates, 4,000–4,096 Hz); windowing of batches.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Condition monitoring / predictive maintenance (anomaly detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Federated learning for IIoT condition monitoring, knowledge transfer across sites, alternative weight-averaging algorithms.

## 1219 — Roller Bearing Failures Classification with Low Computational Cost Embedded Machine Learning

**Cite:** `\cite{Bertocco_2022}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32 Cortex-M7 microcontroller (model deployed via TensorFlow Lite; memory and execution time in Table II); PC for offline training. Proposed (not built/tested): standalone sensor node combining the microcontroller with high-performance MEMS accelerometers; the evaluated data come from the CWRU bench's piezo accelerometers.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local inference on microcontroller; training offline on PC.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, Keras, TensorFlow, TensorFlow Lite (C++ library for firmware).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D Convolutional Neural Network (two conv/pool/dropout blocks, softmax) on spectrograms for 4-class bearing fault classification.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorFlow Lite conversion with 8-bit integer quantization (RAM 199.7→58.7 kB, Flash 85.3→46.6 kB, inference 102→22 ms) with negligible accuracy loss; max pooling to limit model size.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on STM32 Cortex-M7 (Table II): INT8 quantization reduced execution time from 102 to 22 ms and RAM from 199.7 to 58.7 kB (Flash 85.3→46.6 kB), with accuracy 71.80% vs 71.73%. Demonstrated advantage is time and memory; energy per inference is not quantified. Claimed: real-time detection on low-power standalone sensor node for distributed IoT monitoring.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited computational power of microcontrollers, on-device training still an open problem, discriminating fault types with similar spectral signatures.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented (online learning on embedded devices described as open research topic).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Similar spectral signatures among fault classes; lab data with artificially induced (EDM) faults; need for different operating conditions and geometries.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (71.80% float, 71.73% INT8), confusion matrices, RAM/Flash occupancy, execution time (102 vs 22 ms); no energy per inference.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (accelerometer).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Roller bearings (electric motor test bench).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU bearing dataset.

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows (500 ms, 100 ms step), spectrograms via 1024-point FFT with −90 dB threshold.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition monitoring/fault classification).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Training with emulated vibration signals, extension to different operating conditions and bearing geometries, on-device learning.

## 1265 — Multi-sensor edge computing architecture for identification of failures short-circuits in wind turbine generators

**Cite:** `\cite{xu2021multi}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3 (Cortex-A53), NVIDIA Jetson TX2 and NVIDIA Jetson AGX Xavier embedded boards; PC Intel i7 for model selection/training.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge computing: feature extraction and classification embedded on edge boards near the wind turbine generator; training offline on PC.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.6, scikit-learn, SciPy, NumPy (pipeline with virtual environments per platform).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
MLP, SVM, kNN, Naive Bayes classifiers with Fourier, Higher-Order Statistics (HOS) and Structural Co-occurrence Matrix (SCM) feature extraction; ANOVA and Tukey HSD for model/sensor selection.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Selection of lightweight feature extractor/classifier combinations and minimal sensor settings via statistical tests (no compression).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on edge boards (Table 8; single-sample feature extraction + prediction): total ~17–59 ms depending on configuration and board (e.g., S-C2 Fourier-MLP: Raspberry Pi 3 59.44 ms, Jetson TX2 51.14 ms, AGX Xavier 34.11 ms; S-V1 HOS-MLP on Xavier 16.88 ms); Xavier ~36% faster than Raspberry Pi for S-C1 Fourier-MLP (30.64 vs 19.54 ms; abstract says 37%). Accuracy is identical across boards. No cloud or server baseline was evaluated; comparison is only among edge platforms. Claimed: local processing useful for remote/offshore farms, reducing downtime and team travel. Divergences: the text attributes the Xavier 25 + 9.11 ms result to HOS-MLP while Table 8 assigns it to S-C2 Fourier-MLP; the text says Jetson was fastest for all configurations, but for S-A the Raspberry Pi (23.71 ms) beats the TX2 (26.67 ms).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Setting up library environments across heterogeneous embedded platforms, sensor cost vs computational cost trade-off, distinguishing incipient high-impedance faults.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Experimental dataset with emulated (incipient) faults whose short-circuit current is electronically limited to the rated current (not fully representative of real faults); unbalanced classes (per-class normalized confusion matrices used); similar signatures among incipient fault classes (HI-1/LI-1 confusion); fault-phase bias when using a single current sensor in prior work; faults do not propagate across vibration axes.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (81.20%), weighted false positive rate and false negative rate, confusion matrices, feature extraction and prediction time per platform, ANOVA/Tukey statistical tests.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Three-phase current, three-axis vibration, axial magnetic flux; plus DC-bus voltage, frequency and RMS current as operating conditions.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Wind turbine squirrel-cage induction generator (inter-turn short-circuits).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Experimental laboratory dataset from a full-scale, full-variable-speed wind turbine generator test bench (from [39]) with emulated inter-turn short-circuits: 1,356 samples (248 Normal, 203 HI-1, 179 HI-2, 183 HI-3, 177 LI-1, 208 LI-2, 158 LI-3); made publicly available by the authors in an online GitHub repository (lapisco/Wind_turbine_failure_prediction).

**SPQ14 - Was data transformation applied?**  
Yes: Fourier harmonic features, HOS (skewness, kurtosis, variance, RMS), SCM features.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (incipient fault detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge computing for wind farm monitoring, multi-sensor architectures for incipient fault detection.

## 1316 — Intelligent Embedded Load Detection at the Edge on Industry 4.0 Powertrains Applications

**Cite:** `\cite{akhtari2019intelligent}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STMicroelectronics STEVAL-BFA001V1B industrial sensor board with STM32F469 ARM Cortex-M4 (180 MHz) MCU and MEMS 3D accelerometer.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local processing (DSP + DNN inference on the MCU at the sensor); training offline on PC.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, Keras, STM32Cube.AI (automatic C library generation).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Deep neural network with 3 convolutional + 3 dense layers (~45k parameters) on FFT spectra for 7-class load classification.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
STM32Cube.AI weight-sharing compression (K-means clustering) of dense layers: Flash reduced from 184.46 to 54.84 KB (factor 3.364); both versions used 21.52 KB RAM and ~35 ms per inference at 180 MHz (12.5 cycles/MACC).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Flash and RAM come from the STM32Cube.AI profiling (Table 2): compression reduced Flash from 184.46 to 54.84 KB (factor 3.364) with the same RAM (21.52 KB) and the same complexity (467,618 MACC). The ~35 ms per inference for both versions (12.5 cycles/MACC) is reported from the STM32Cube.AI validation process with the processor at 180 MHz; the article does not clarify enough to classify this time as an estimate or as an independent on-board measurement. The DNN runs on the STM32F469 at the sensor. Bandwidth motivation: 27.648 GB/day is a calculation for continuous cloud streaming in an illustrative scenario (four bearings, X/Y accelerometers, 20 kHz, 2 bytes/sample), not a measurement. Claimed: lower latency for the sense-actuate loop, real-time capability, scalability.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Sensor coupling to casing (low-pass effect), accuracy loss with compression, robustness to noise and complex loads in real production lines.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Manual labeling of captured data; noise and complicated load situations in real environments.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.06% uncompressed DNN; 97.71% compressed DNN_2 per text, divergence: recalculated from Fig. 7 confusion matrix with 1,000 inferences per class = 97.14%), per-class confusion matrices, MACC (467,618), Flash/RAM (184.46/54.84 KB; 21.52 KB) and inference time (~35 ms both) as reported by STM32Cube.AI, cycles per MACC (12.5), compression factor (3.364), L2 relative error (<0.01).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (MEMS accelerometer).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial powertrain / positioning drive (DC motor, gear set, ball bearing) for packaging industry.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary experimental dataset (~30 MB).

**SPQ14 - Was data transformation applied?**  
Yes: FFT (512-point, Hanning window) spectra.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance / condition monitoring (load detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge AI on low-cost MCUs, robustness to noise and complex load situations in real production environments.

## 1332 — Machine Learning at the Edge: A Few Applicative Cases of Novelty Detection on IIoT Gateways

**Cite:** `\cite{burresi2019machine}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
SECO C23 IIoT gateway (NXP Cortex-A9 CPU) and single board computer gateways.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local processing at the IoT gateway (only summarized state/fault sent onward), in two separate case studies: (1) exhaust hood — SECO C23 gateway (NXP Cortex-A9), NN classifier + autoencoder; training can be performed directly at the edge in less than 30 min, data for training collected offline; (2) water pump (Survivor Box) — LOF (scikit-learn) trained on 2,000 points in ~20 s.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, Keras, scikit-learn, Librosa.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Feedforward neural network (state classifier) + per-state autoencoders for novelty detection with majority voting and score smoothing; Local Outlier Factor for water pump anomaly detection.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight models (2-layer NN, single hidden layer autoencoder, LOF with small training set); low CPU/memory footprint.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed (no cloud comparison measured): edge processing handles high-frequency data (44.1 kHz) whose real-time monitoring on the cloud would be impossible, sending only a summary (state/fault), which reduces network traffic and security issues. Measured feasibility on the gateways: hood ~2.5 predictions/s at 27% CPU, 2% of 4 GB memory, training at the edge <30 min; pump ~50 predictions/s, training ~20 s.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Single novelty detector unable to cover all operating states; LOF instance-based cost growing with dataset size; sensitivity of accelerometers to small oscillations.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Proposed retraining the model at the edge whenever normal operating conditions vary (training is fast with few samples).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Changes in environmental conditions altering normal behavior (drift); limited training data (~1 min per state); need for anomaly injection to validate.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Per experiment (Measured on the gateways). Kitchen hood (SECO C23, Cortex-A9): classification accuracy per frame and anomaly detection rate / false positive rate per speed (Table I): speed 1 99.79% / 99.85% / 1.09%; speed 2 97.21% / 98.79% / 0.56%; speed 3 73.21% / 72.01% / 0.00%; ~2.5 predictions/s, 27% CPU, 2% of 4 GB memory, edge training <30 min. Water pump: confusion matrix (Table II) 1000/1000 normal correctly classified, 1988/2000 anomalies detected (12 missed; recalculated accuracy ≈99.6%, recall 99.4%); LOF training ~20 s on 2,000 points (2% CPU, 0.1% of 2 GB), ~50 predictions/s. Divergences: abstract states no anomalies on normal data for 'our models', but the hood detector has FPR 1.09% (speed 1) and 0.56% (speed 2); Table II is described as 'almost balanced' although it has 1000 normal vs 2000 anomalous samples.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Kitchen hood: vibration signature acquired with a piezoelectric microphone (44.1 kHz, 16-bit). Water pump: 9-dimensional vector from environment temperature/humidity (DHT-11), temperature (DS18B20), accelerometer (MPU-6050), power consumption, water flow (flowmeter) and flooding sensor.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Kitchen hood electric motor/air filter; solar-powered water purification pump.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary experimental datasets.

**SPQ14 - Was data transformation applied?**  
Yes: log-power spectrogram (FFT 512 samples, 25% overlap) and RMS.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance / condition monitoring via anomaly (novelty) detection.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Combination of supervised and unsupervised models at the edge, more complex monitoring systems in different scenarios.

## 1342 — Building predictive maintenance framework for smart environment application systems

**Cite:** `\cite{panfilov2018building}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi (Model A, 700 MHz single-core) with HYT-221 digital temperature/humidity sensor (I2C).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Hybrid edge-cloud demonstrator (HVAC): anomaly detection (Gaussian model, threshold ε) runs on the edge (Apache Edgent on Raspberry Pi); the prototype sends temperature, humidity and the anomaly flag to IBM Watson IoT Platform via MQTT (Mosquitto), where data are visualized and e-mail notifications are generated; Pharos Navigator architecture for big data analytics/ERP integration; model trained on historical data.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Used in the demonstrator: Apache Edgent (Java stream processing on the Raspberry Pi, Raspbian Linux, Python and Java libraries), MQTT via the public Mosquitto broker, IBM Watson IoT Platform with Node-RED (server-side flows, charts, e-mail notification). Proposed for the framework only (not implemented): Pharos Navigator (Golem IMS) as cloud SaaS server, industrial protocols such as OPC UA, MQTT, IoTivity.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Gaussian (multivariate normal) model anomaly detection with threshold ε selected via F1 score.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Not reported (simple Gaussian model suited to edge).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Claimed: real-time analysis on premises; anomaly detection without needing the cloud; enhanced security by not sending sensitive data to the Internet — although in the demonstrator the raw temperature/humidity values are also sent to the cloud, and notifications depend on the cloud. Not quantified.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complexity of integrating shop-floor and enterprise data, interdisciplinary expertise required, combining edge and cloud predictions.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Erroneous and incomplete data requiring cleansing/filtering at the edge; need for labeled cross-validation data to select threshold.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision, recall and F1 described as measures to select the anomaly threshold ε on a labelled cross-validation set; no numerical values reported for the demonstrator (results shown qualitatively, Figs. 7–8).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature and humidity.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
HVAC system (smart building).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary data collected from prototype sensor.

**SPQ14 - Was data transformation applied?**  
Proposed (framework process, not detailed in the demonstrator): cleansing of erroneous/incomplete data and filtering at the edge. Demonstrator: no explicit transformation reported beyond estimating per-attribute mean and variance for the Gaussian anomaly model.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (also discusses reactive, preventive, proactive and reliability-centered maintenance).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More sophisticated analytics at the edge, combining edge and cloud predictions, VR/AR for maintenance, integration with enterprise systems, proactive maintenance with root cause analysis.

## 1357 — ECLAD: An Edge-Cloud Collaborative Agentic Framework for Interpretable Anomaly Detection in Predictive Maintenance

**Cite:** `\cite{sui2026eclad}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B (Cortex-A72, 1 GB) with daqhats DAQ interface; cloud backend.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Hybrid edge-cloud: lightweight LSTM autoencoder screening on edge, only high-scoring windows sent to cloud for verification with larger stacked LSTM and LLM-based interpretability agents.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, TDengine time-series database, REST services, React, D3.js, LLM APIs.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM autoencoder (edge), DeepLog-inspired stacked LSTM next-step prediction (cloud), LLM agents for natural-language reports, self-evolving anomaly classification tree.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact LSTM autoencoder at edge (recall-first screener); communication optimization by selective transmission of candidate windows to the cloud (only 8.37% forwarded, 91.6% data reduction, on a 12-h CATS subset).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
On a 12-h subset of the CATS dataset (Table 1): only 8.37% of windows forwarded to the cloud (91.6% reduction in transmitted data; >90% of data kept local); interval-level recall 100% at the edge with 71.43% precision, 100% after cloud verification. A separate interactive 1-h demonstration showed end-to-end real-time behavior (100% interval recall). Claimed: reduced cloud load, real-time responsiveness.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Edge devices cannot host high-capacity models or LLMs; cloud-centric latency/bandwidth/reliability limits; interpretability of anomalies.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported (self-evolving classification tree expands anomaly taxonomy, but models not retrained online).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Massive multivariate heterogeneous sensor streams; noise requiring threshold and voting filters; lack of labeled anomalies (unsupervised training).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
On a 12-h CATS subset (Table 1): interval-level recall (100%), precision (71.43% edge, 100% cloud), percentage of windows forwarded (8.37%), data volume reduction (91.6%); separate 1-h interactive demonstration reported qualitatively plus interval recall.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Multivariate telemetry from the CATS benchmark: 17 channels (10 sensor readings, 4 control commands, 3 environmental stimuli); specific physical quantities not detailed (temperature/pressure appear only in an illustrative LLM report).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Generic industrial machinery/system (equipment not specified); evaluation uses the CATS benchmark telemetry (17 channels: sensor readings, control commands, environmental stimuli).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CATS (Controlled Anomalies Time Series) dataset.

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows, reconstruction-error scoring, per-channel contribution scores.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection and diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge-cloud collaborative agentic AI, LLM-based interpretable diagnostics for PdM.

## 1411 — RT-AD: Real-Time Anomaly Detection of Time-Series Data Based on Lightweight Periodic Transformers for Industrial Edge Devices

**Cite:** `\cite{lee2026rt}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 and 5; NVIDIA Jetson Nano, Xavier NX, Xavier AGX and AGX Orin.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local inference on industrial edge devices; training offline on GPU (PyTorch/CUDA).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.0, CUDA, ONNX, ONNX Runtime, TensorRT.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight Transformer (RT-AD) with RevIN, patch embedding, low-rank cross-channel deviation attention, TS-Mixer and Periodic Experts (mixture of experts); forecast-based anomaly detection via prediction error.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight architecture (0.5M–1.3M params, low-rank attention), ONNX graph optimization (operator fusion, constant folding), INT8 post-training quantization (2.7–3.7× speedup, 73–76% size reduction, <0.5% accuracy loss).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured INT8 latencies, batch size 1, SMD configuration (Table VI): 41.2 ms on Raspberry Pi 4 and 1.8 ms on Jetson AGX Orin (all platforms <50 ms); 2.9-3.7x speedup over FP32 on the same devices (no cloud baseline). Calculated (not measured): throughput derived from latency (24.3-555.6 samples/s) and power efficiency using device TDP as power (Table VII), best 11.11 samples/J on Jetson AGX Orin. Claimed: suitable for memory/power-constrained edge gateways (INT8 model 1.21-1.35 MB).

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Quadratic attention cost, large model sizes, unexploited periodicity, accuracy trade-off vs heavyweight models, extreme class imbalance.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Sensor drift and scale variations (handled by RevIN), extreme class imbalance (WADI 95:5).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
MSE, MAE, RMSE (forecasting); point-adjust F1, precision, recall, ROC-AUC (e.g., 0.954 on SMD) for anomaly detection; precision/recall/F1 and accuracy (97.66%) in the HVAC fault classification test; measured INT8 latency (batch=1); throughput (derived from latency); power efficiency in samples/J (calculated using device TDP, not measured power); model size.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Multivariate sensor time series (HVAC system sensors, not specified; power transformer data (ETT); server monitoring metrics (SMD, PSM); water treatment (SWaT) and water distribution (WADI) sensors).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
HVAC systems (fan motor, compressor, refrigerant), power transformers, servers, water treatment plant.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public datasets (ETTh1/h2, ETTm1, SMD, PSM, SWaT, WADI) and proprietary real HVAC data.

**SPQ14 - Was data transformation applied?**  
Yes: RevIN instance normalization, patching.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection and fault classification).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
FFT-based expert routing, prototype memory for class imbalance, contrastive learning, federated learning for privacy-preserving edge deployment.

## 1468 — A Multimodal TinyML-Based Predictive Maintenance Architecture for Industrial IoT in the 6G Era

**Cite:** `\cite{garay2026multimodal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Nicla Sense ME (nRF52832 Cortex-M4F + Bosch BHI260AP accelerometer), Arduino Nicla Voice (Syntiant NDP120 neural ASIC), OpenMV Cam H7+ (STM32H743) with FLIR Lepton thermal camera, Arduino Portenta H7 gateway; AWS cloud.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge-first: per-modality TinyML inference ran on the sensor nodes (Nicla Sense ME, Nicla Voice, OpenMV Cam H7+); decision-level fusion at the Portenta H7 gateway is part of the design and was evaluated offline; cloud (AWS IoT Core, SageMaker) for storage, retraining and OTA updates (MLOps loop).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite Micro, CMSIS-NN, Edge Impulse, Arduino Cloud/IDE (Mbed OS), scikit-learn, Python/OpenCV, AWS IoT Core/Lambda/DynamoDB/S3/SageMaker/TwinMaker/Glue/SNS, Grafana, MQTT (Mosquitto).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Fully connected autoencoder (best deployment), One-Class SVM, Isolation Forest (distilled), PCA for vibration anomaly detection; 2D CNN on log-Mel energies (acoustic); lightweight binary CNN (thermography); logistic regression late-fusion meta-learner.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 post-training quantization of the vibration autoencoder (TFLite Micro, CMSIS-NN): measured on Cortex-M4F, 13% faster (293→254 µs), 9% less Flash (6640→6056 B), 8% less stack, bit-identical decisions (no F1 loss); distilled 6-tree (depth 8) Isolation Forest for on-target execution (100-tree model used for F1); frequency-independent time-domain features avoiding FFT; int8-quantized acoustic CNN running in-sensor on the Syntiant NDP120 neural ASIC (1.375 KB parameter memory; estimated 5.55 µJ/inference at 0.9 V); thermographic CNN kept in FP32.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured: in a latency-injection experiment (Python forwarder on a host PC publishing over TLS-MQTT to AWS IoT Core US-East-2, synthetic delays injected on the host; 50 events per profile), the cloud uplink accounted for 79–88% (495–513 ms) of ~563–638 ms end-to-end latency; a 50 ms→0.1 ms access-latency change gives <9% end-to-end gain, motivating local inference; 5G/6G radios were not tested (profiles emulated by injected delay; sub-ms profiles saturated by the ~15.6 ms host timer). Measured on target: INT8 autoencoder 254 µs per inference on the Cortex-M4F (median of 16,605 calls); thermographic CNN ~462 ms per frame on OpenMV Cam H7+. No measured edge-vs-cloud inference comparison. Claimed: only high-level results transmitted (bandwidth, privacy), local fault-to-actuation loop. Estimated from datasheets (not measured): ~14 mW (vibration node) and ~13 mW (acoustic node), but ~0.45–0.59 W (thermographic node) and ~0.43 W plus Wi-Fi bursts (gateway); energy dominated by Cortex-M7 hosts and Wi-Fi radio.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited generalization (single motor, single-session data, overfitting/leakage risk), sensor remounting shifts, energy dominated by host processors and Wi-Fi, low host sampling cadence, 6G not yet tested.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
No on-device weight retraining. Tested: per-installation recalibration of the input scaler and 95th-percentile threshold on a healthy baseline after sensor remount (frozen weights; restores F1 0.975 at window level with a 12 min baseline, 0.852 at event level). Proposed (architecture, not evaluated): cloud MLOps loop in which SageMaker periodically retrains on accumulated data and pushes INT8 TFLite models to the nodes via OTA updates.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Impracticality of obtaining labeled fault data, limited dataset, single-session acquisitions, distribution shift after sensor remounting, unsafe to collect severe-fault data for long.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1, accuracy, precision, recall, AUC (per modality; fusion evaluated offline via bootstrap and on a synchronized 323-event set), MCU inference latency, Flash/stack footprint, energy per inference, end-to-end latency with injected delays (mean, p50/p95/p99), estimated power per node (datasheets).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, acoustic, infrared thermography.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery: laboratory testbed built on a Dowen Pagio AB150P bench grinder (250 W, 2950 rpm electric motor) with a 200 mm balancing disk to induce static unbalance.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary experimental dataset from a laboratory bench-grinder testbed with controlled static unbalance (normal, moderate and severe unbalance); available from the corresponding author on request. Vibration: session 1 129/126/78 and session 2 235/227/8 windows of 6 s; synchronized fusion set of 323 events (148 healthy/175 faulty). Divergences: acoustic dataset is 18:01/19:16/1:07 (≈38 min) with 5-fold CV in Table 2 but 19 min 48 s with a 65%/35% split in Table 5/Sec. 5.2; thermographic dataset is 1430/1055/59 frames with 5-fold CV in Table 2 but 12,455 frames (80/20) in Table 6; severe-unbalance thermographic recording is 0:59 in Table 2 but 43 s in Sec. 6.4.

**SPQ14 - Was data transformation applied?**  
Yes: ten time-domain statistical features over 6 s windows, standardization, log-Mel filterbank energies, image resizing/normalization.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (one-class anomaly detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
6G URLLC integration, multimodal fusion, cross-session/cross-machine validation, transfer learning, state-space models (Mamba), ambient/battery-less IoT, federated and secure TinyML.

## 1480 — Research on the Diagnosis of Abnormal Sound Defects in Automobile Engines Based on Fusion of Multi-Modal Images and Audio

**Cite:** `\cite{xu2026research}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX (on-board edge computing platform); training on Intel i7 + RTX 4090.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local on-board/edge inference on Jetson Xavier NX; offline training on GPU workstation.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.0/1.12, Python 3.8, JetPack 5.1.1, XGBoost.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Physical Prior-Embedded Cross-Modal Attention (PPE-CMA) fusion; channel-pruned ResNet18 for image features; WPD + MFCC audio features; improved lightweight XGBoost classifier; comparisons with CNN-LSTM, MA-Net.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
L1-norm channel pruning of ResNet18 (30% optimal), PCA dimensionality reduction, mutual-information feature selection, L1 regularization and column sampling in XGBoost; future quantization and dedicated chip.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time on-board diagnosis (0.8 ms/sample, below 10 ms requirement); lightweight deployment on resource-constrained vehicle edge devices.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Excessive complexity of multimodal models for on-board devices, environmental noise interference, ECU compatibility, need for hardware optimization and real-vehicle validation.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small-sample industrial data (scarce fault samples; addressed with hybrid augmentation, 200 samples per class subset); environmental noise; limited operating conditions (no extreme speed/temperature/humidity); laboratory bench data only. Divergence: Sec. 4.4 lists 'single experimental object' (1.5T engine only), although Sec. 3.7/Table 4 report cross-engine validation on 2.0T diesel and 1.2T range-extender engines.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Main dataset (1.5T gasoline engine, Table 1): accuracy 98.7%, precision 98.5%, recall 98.4%, F1 98.2%, AUC 0.991, parameters (8.7 M), end-to-end inference time on Jetson Xavier NX (0.8 ms/sample; Measured); accuracy under 50/70/90 dB noise (99.1/97.8/96.5%); pruning ablation (accuracy, parameters, FLOPs); small-sample augmentation metrics (fault-frequency retention, feature consistency). Generalization: divergence between abstract and Table 4, 2.0T diesel 94.8% (abstract) vs 96.8% average (Table 4); SEMFault-2024 95.2% (abstract) vs 97.4% (Table 4). Sustainability indices: fuel efficiency improvement (~5.6%) and CO2 reduction (~1.1 kg/100 km). Divergence: said to come from bench and real-vehicle road tests (Sec. 3.8), but Sec. 4.4 says real-road vehicle tests are lacking; Table 5 prints the rates as 540/590/560% (meaning 5.4/5.9/5.6%). Life-cycle claims (+18% engine life, -22% spare-part waste, -30% unplanned maintenance cost) are Claimed, with no method reported.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic (audio), thermal images, high-speed vibration visualization images, valve images.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Automobile engines (1.5T gasoline, 2.0T diesel, 1.2T range extender): valve, connecting rod bearing, timing chain faults.

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary self-constructed multimodal dataset (engine test bench, Shanghai Institute of Technology): 18,000 samples for the 1.5T gasoline engine plus 6000 each for the 2.0T diesel and 1.2T range-extender engines; small-sample subset of 1200. Divergence: a 2000-sample subset is said to be public on GitHub, but the Data Availability Statement says the data are available on request and the GitHub URL is a placeholder ('github.com/xxx/...'). Public SEMFault-2024 dataset used for cross-domain validation.

**SPQ14 - Was data transformation applied?**  
Yes: DC removal, pre-emphasis, framing/Hamming windowing, spectral subtraction denoising, WPD energy, MFCC, image normalization, Gaussian deblurring, resizing, PCA, hybrid data augmentation.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault diagnosis) and in-plant quality inspection.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Transfer learning across engine types, multi-source fusion with operating/vehicle data, dedicated embedded chips with quantization/pruning, ECU integration, life-cycle monitoring, sustainability.

## 1483 — Multimodal Data-Driven Machine Learning for High-End Equipment Remaining-Useful-Life Prediction: An Industrial Engineering Practice

**Cite:** `\cite{xu2026multimodal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX edge gateway (384-core GPU, 15 W).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local inference on edge gateway with over-the-air model updates; training offline (cloud/server).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT (ONNX Runtime suggested), Bio-BERT, MTConnect, PTP IEEE-1588 (DL framework not specified).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Cross-modal attention CNN-LSTM (1D-CNN for vibration/current, LSTM for temperature/process, Bio-BERT for text logs); LSTM autoencoder imputation; Isolation Forest anomaly removal.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Magnitude-based pruning (92% weights removed) + 8-bit quantization (12.3 MB → 0.9 MB), TensorRT layer fusion of convolution and LSTM cells (2.8x speed-up reported in text). Divergences: text reports only +0.05 RMSE (and 'without accuracy loss'), but Table II gives RMSE 28.4 h (full) vs 28.9 h (pruned edge model), i.e. +0.5 h, MAPE 8.2→8.4%, R² 0.90→0.89; Table II shows the same 0.12 s latency for the full and pruned models, so the 2.8x speed-up baseline is unclear.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured: inference latency 0.12 s on Jetson Xavier NX (TensorRT, pruned + 8-bit model 0.9 MB), compared with the application's 0.5 s requirement (no cloud baseline); edge gateway power 8.3 W (15 W budget). Field deployment (factory audit, observational — causality inferred, not proven): mean downtime per failure 48 h → 12 h, failures 6 → 4/yr, maintenance cost −18%, savings ≈1.2 M CNY/yr (≈170 k USD), payback 7.5 months. Divergences: claimed savings (~170 k USD/yr) exceed the reported pre-deployment loss (120 k USD/yr); abstract says spindle life +15% while Sec. III-I says spindle utilisation +15%. Privacy: federated learning only mentioned as future work.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Edge memory/latency budgets, TensorRT tuning engineering time, sensor failures degrading accuracy, asset-specific modality relevance, uncertainty quantification.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
No on-device online learning. Periodic updating: the Bio-BERT text encoder is fine-tuned every quarter to handle language drift in maintenance logs; models are pushed to the gateway via OTA updates (45 s, ECDSA-signed); transfer to new machine types by fine-tuning on two new run-to-failure trajectories (recovers 90% of accuracy). Future: self-supervised pretraining and human-in-the-loop active learning.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Up to 30% missing data, spike outliers, asynchronous sampling of modalities, sensor drift, rare failure samples, data release restrictions, bias toward one spindle class.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
RMSE (28.4 h full model; 28.9 h for the pruned edge model deployed on Jetson), MAPE (8.2% early RUL, full model; 8.4% pruned), R² (0.90/0.89), noise robustness (RMSE variation 5.8% under 10% Gaussian noise), prognostic horizon, latency (0.12 s on Jetson Xavier NX vs 0.5 s requirement), power (8.3 W), memory (780 MB), OTA time (45 s); economic KPIs from factory audit (downtime per failure 48→12 h, cost savings). Divergence: abstract/conclusion attach RMSE 28.4 h to the pruned, deployed model, while Table II gives 28.9 h for it.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, temperature, current, spindle speed, feed-rate, load, textual maintenance logs.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC machine spindles (transfer to five-axis milling heads and coolant pumps).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary industrial dataset (12 machines, 14 months, 2.1 billion samples; down-sampled data public).

**SPQ14 - Was data transformation applied?**  
Yes: LSTM imputation, Isolation-Forest outlier removal, resampling/anti-aliasing decimation, timestamp alignment, text embeddings.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (RUL prediction).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Physics-informed attention, self-supervised pretraining, federated learning, uncertainty quantification, human-in-the-loop active learning, sustainability metrics.

## 1493 — Effective Classification of Bearing Vibration Signals Using Supervised Machine Learning for Predictive Maintenance: A Lightweight 1D CNN for Embedded Deployment

**Cite:** `\cite{elboughardini2026effective}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Teensy 4.1 (ARM Cortex-M7 at 600 MHz) as main deployment target; portability benchmark also on STM32H743 (Cortex-M7), ESP32-S3 (Xtensa LX7), Raspberry Pi Pico 2 (Cortex-M0+) and Arduino Nano 33 BLE (Cortex-M4).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on-device inference on MCU without cloud connectivity; offline training; proposed three-tier hierarchy (device, gateway, cloud) with confidence-based cloud verification.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow / TensorFlow Lite Micro, CMSIS-NN, CMSIS-DSP, Arduino IDE/Teensyduino, ARM GCC; scikit-learn/XGBoost baselines.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight 1D CNN (4 conv blocks + GAP, <45k params); baselines SVM, KNN(-DTW), XGBoost, Random Forest; Grad-CAM and Integrated Gradients for interpretability.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Quantization-aware training, INT8 weights/activations via TFLM (Measured on Teensy 4.1: 90 kB Flash, 42 kB RAM, 4.7 ms vs FP32 510 kB, 156 kB, 21.3 ms; F1 −0.5 pp), mixed precision (16-bit accumulators) in first layer, operator fusion (BN folding), CMSIS-NN SIMD kernels, global average pooling (<45k parameters). Divergences: memory reduction reported as 50% (Introduction), 4× (Sec. 5.1) and 5.7× flash (Sec. 4.2; RAM reduction 3.7× per Table 6); Sec. 4.2 calls the INT8 step 'post-training quantization' while Sec. 3.6.1 describes QAT.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Teensy 4.1 (Joulescope): 456 µJ/inference INT8 (5.25× less than FP32, 2,394 µJ), 4.7 ms latency, 97 mW; other boards' power estimated from datasheets. Runs without cloud connectivity; real-time (<10% CPU, claimed); suitable for battery/energy-harvesting nodes (battery life estimated 3–4 months). Claimed (no experiment described): the proposed hybrid edge-cloud strategy with confidence-based cloud verification gives a 94% reduction in upstream data transmission compared with cloud-only. Claimed: edge deployment provides ultra-low latency and data privacy without continuous cloud connectivity.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Compound faults, generalization to other bearing types and real industrial environments, concept drift, interpretability of black-box models.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented (future online/continual learning to adapt to concept drift without catastrophic forgetting).

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Label harmonization across datasets, data leakage from overlapping windows, variable speed domain shift, noise, laboratory-only data, concept drift from wear.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Macro F1 (98.6%), accuracy, precision, recall, latency (DWT cycles), Flash/RAM, MOPS, energy per inference measured on Teensy 4.1 (power on other boards estimated from datasheets), robustness under noise/variable speed, statistical tests, leave-one-dataset-out. Cross-platform comparison of F1 and latency (e.g., ESP32-S3 98.3% F1, 8.9 ms; Raspberry Pi Pico 2 97.9% F1, 22.4 ms).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling-element bearings (radial ball bearings).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public bearing datasets: CWRU, MFPT, PRONOSTIA, Huang-Baddour, IMS and Paderborn. The article declares seven datasets but identifies only six.

**SPQ14 - Was data transformation applied?**  
Yes: order-RPM normalization, band-pass filtering, windowing (1024/512), normalization, time-warping/amplitude augmentation, mixup, 47 handcrafted features for baselines.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-label/compound fault detection, transfer learning/domain adaptation, sensor fusion, continual learning, built-in XAI, dynamic precision quantization, cross-machine transfer.

## 1554 — Hybrid Condition Monitoring for IIoT Applications

**Cite:** `\cite{markovic2025hybrid}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-WROOM-32U microcontroller (dual-core Xtensa LX6, 240 MHz, 520 KB SRAM).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local processing on the microcontroller (feature extraction, NN classification, Viterbi decoding); training offline on PC.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch (training), Captum (Gradient SHAP), TensorFlow-based TinyML framework (PyTorch weights copied into an equivalent TensorFlow model), Arduino IDE.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Feedforward neural network (one hidden layer) on FFT features; Gradient SHAP for feature selection; hidden Markov model with Viterbi algorithm for sequential decision-making.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
XAI-based input dimensionality reduction (only 100 or 200 of 5,000 FFT coefficients); Goertzel algorithm to compute only selected frequencies; small one-layer NN; HMM with Viterbi decoding for sequential decisions. The complete code (feature extraction + NN + Viterbi) on the ESP32 used 9% of RAM and 52% of Flash.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on ESP32: the complete pipeline (9% RAM, 52% Flash) ran with no change in performance; with 200 spectral coefficients and Viterbi decoding, accuracy was 99.4% under intense industrial noise (atmo high) and 83.8% in the stress test (Table I). Discussed qualitatively (not measured): predictable latency for real-time fault detection, lower operational costs and enhanced data privacy vs cloud.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Computational and memory constraints of edge devices; compression causing accuracy drops; strong noise and disturbances.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Background noise of varying levels (trained only on noise-free data); short segments; strong unpredictable disturbances (stress test).

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy per noise condition (instant vs Viterbi; e.g., 200 coefficients + Viterbi: 99.4% atmo high, 83.8% stress test), confusion matrices, RAM/Flash usage of the complete code on ESP32 (9%/52%).

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic (sound recordings).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
DC electric motors (good, broken, heavy load states).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public IDMT-ISA-ELECTRIC-ENGINE dataset.

**SPQ14 - Was data transformation applied?**  
Yes: segmentation and one-sided FFT; Goertzel-based selected frequencies.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Condition monitoring as part of predictive maintenance.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Extension to other sensor data, adaptive noise filtering, more complex industrial systems; XAI for model reduction at the edge.

## 1623 — Research on Intelligent Maintenance System for Vertical Cigarette Sorting Cabinets Based on Large Language Models

**Cite:** `\cite{congzhong2025research}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX edge computing node; cloud platform.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge-cloud collaborative: edge performs preprocessing, anomaly detection and XGBoost inference (<10 ms); cloud hosts LSTM training/inference, Weibull estimators, RAG engine (LLaMA-7B) and data lake.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Sentence-BERT, LLaMA-7B with LoRA, Unity3D, WebGL (DL framework not specified).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
AdaBoost feature selection + stacked LSTM (Boosting-LSTM) for equipment health index; XGBoost at edge; Weibull reliability dynamic thresholds; RAG with LLM for repair plans; digital twin.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation of the LLM (32B -> 7B, <3% accuracy loss) plus LoRA fine-tuning of LLaMA-7B; divergence: the conclusion links distillation to millisecond-level edge inference, but the 7B model runs in the cloud layer (the edge runs XGBoost, <10 ms). AdaBoost feature selection (37 -> 15 features); lightweight preprocessing/anomaly detection and XGBoost at the edge (Jetson Xavier NX).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured on Jetson Xavier NX: XGBoost inference with sub-10 ms latency at the edge. Before vs after deployment of the complete system (Table IV, 36 machines): MTBF 312→587 h, OEE 68.2→85.5%, maintenance cost 5.38→1.26 M RMB (−76.6%), unplanned downtime 8.2→2.9%. These gains refer to the whole system, not to the edge in isolation.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Integrating LLMs into industrial edge systems (computational limits, knowledge updating, interpretability and fast response).

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Mentioned as future/long-term support (continuous data accumulation, fine-tuning, online learning), not implemented.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Fragmented multisource data, noise (wavelet denoising), reliance on manual records.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Boosting-LSTM EHI prediction (Table III): MAE 0.07, RMSE 0.11, F1 0.91 vs LSTM 0.18/0.25/0.81 and ARIMA 0.32/0.41/0.72; ANOVA (F = 26.35, p < 0.001); early-warning lead time 3.7 h, false positive rate <4.8%. RAG decision metrics on 100 historical tickets (Table II): plan response time 18 s vs 2.1 h manual (a factor of ~420), recommendation accuracy 91.2% vs 78.5%, user acceptance 86.4% vs 73.8%, execution success 94.7% vs 82.4%; the abstract cites a 60× efficiency gain (plans within 20 s) without showing that it uses the same baseline. XGBoost edge inference latency (<10 ms, Jetson Xavier NX, reported); before/after deployment OEE, MTBF, maintenance cost, unplanned downtime, fault response time (Table IV); digital twin OEE simulation error <5%. Sampling: MEMS accelerometers capable of up to 50 kHz (sensor capacity), while the collected vibration data are declared at 1 kHz.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, infrared thermal imaging, acoustic emission; maintenance logs and operational data.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Vertical cigarette sorting cabinets (tobacco logistics equipment).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary industrial dataset (36 machines, 2.7 TB, 2023).

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows, Symlet5 wavelet denoising, time/frequency/WPD features, AdaBoost feature selection.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance with prescriptive repair plan generation (RAG) and condition-based alerts.

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
LLMs and RAG for maintenance decisions, digital twins, edge-cloud cooperative inference, model distillation, lifecycle intelligent O&M.

## 1819 — Design and Hardware Implementation of an Intelligent Industrial IoT Edge Device for Bearing Monitoring and Fault Diagnosis

**Cite:** `\cite{bengherbia2024design}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Pynq-Z2 FPGA board (Xilinx Zynq-7020 SoC) with Intel Neural Compute Stick 2 (Movidius Myriad X VPU); Digilent Nexys A7 FPGA sensor node with nRF24L01+ transceivers. MFCC IP-core timings compared against an STM32L433CCT6 (ARM Cortex-M4F, 80 MHz) microcontroller.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local preprocessing (FPGA) and inference (NCS2) at the edge base station; results periodically sent to Ubidots IoT cloud platform for visualization/alerts; offline training.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Vivado HLS / Vivado Design Suite, PYNQ (Python), Intel OpenVINO toolkit, Ubidots IoT platform.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
MFCC 2D feature representation + optimized 2-layer CNN for bearing fault classification.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Hardware acceleration of MFCC as FPGA IP-cores (Vivado HLS, AXI-Stream; measured up to 5.45x faster per block and x4.66 for matrix construction vs STM32 Cortex-M4F at 80 MHz); FPGA resource use <25% (slices 23.13%, DSP 19.09%; divergence: Table 5 labels the 23.13% as LUTs while Table 3 lists it as slices); Estimated (Vivado synthesis) on-chip power 1.603 W; optimized lightweight 2-layer CNN accelerated on the Intel NCS2 VPU via OpenVINO; MFCC compression of information into 20x13 matrices.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Measured (Pynq-Z2 FPGA + Intel NCS2) — stages reported separately: full MFCC matrix construction on the FPGA IP-cores 7.105 ms (vs 33.166 ms on STM32 Cortex-M4F, ×4.66; Table 4); MFCC pre-processing in the execution example ~26 ms (Sec. 5.3, Fig. 12) and CNN prediction ~5 ms on the NCS2 (4.95 ms in Table 5, compatible by rounding; vs 13.43 ms for the FPGA ANN of [37]); 26 + 5 ms is consistent with the reported total of <40 ms. Baselines are an STM32 microcontroller and a prior FPGA study, not cloud. Claimed: transforming existing factories into IIoT without costly upgrades, permanent real-time monitoring.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Reliable data collection, integrating Industry 4.0 into pre-existing manufacturing infrastructure, limited embedded resources.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Not reported.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Five-fold cross-validation: average accuracy 99.92% (F1 and recall 99.92%); separately, 100% class probability in an on-device prediction example; confusion matrix, execution time (MFCC 26 ms + prediction 5 ms; 4.95 ms prediction in Table 5), FPGA resource utilization, estimated power.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (rotating machinery).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU bearing dataset.

**SPQ14 - Was data transformation applied?**  
Yes: segmentation, Hamming windowing, FFT, Mel filter bank, dB conversion, DCT (MFCC images).

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection and diagnosis).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
FPGA-based IIoT edge devices with hardware accelerators for real-time PdM.

## 1956 — Predictive Maintenance in Electrical Machines: An Edge Computing Approach

**Cite:** `\cite{delasmorenas2022predictive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Uno was considered for acquisition but its 128-point FFT (2 kB RAM) gave insufficient resolution (3.9 Hz); the tests used the Arduino Mega (8 kB RAM, 512 points, resolutions of 0.97 Hz at 500 Hz and 0.23 Hz at 120 Hz sampling), with SCT013-030 current clamp and signal conditioning (AD623, OP113).

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local edge computing: acquisition, FFT, feature extraction and SVM classification on Arduino; only machine status shared with the rest of the ICPS (no cloud analysis).

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Arduino IDE, ArduinoFFT library.

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Motor Current Signature Analysis with FFT and linear Support Vector Machine (hyperplane defined theoretically, no training).

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Theoretically defined SVM hyperplane avoiding training; limited FFT samples constrained by RAM (128 on Uno, 512 on Mega).

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost solution affordable for SMEs, no need for cloud analysis.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Computing effort for data processing at the edge, limited RAM restricting frequency resolution, difficulty implementing edge in industrial environments.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Not reported.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Qualitative healthy/faulty classification based on spectral sideband amplitudes (theoretically defined SVM hyperplane, H = −10·φ + 3 from φh = 0.2, φf = 0.4); frequency resolution (3.9 Hz Uno vs 0.97/0.23 Hz Mega). The tested lathe motor was classified as healthy (no peaks at fault frequencies); no faulty motor was tested and no accuracy/latency/energy metrics are reported. Limitation of the 120 Hz configuration: its Nyquist limit (60 Hz) prevents directly resolving the eccentricity sidebands above that value (73.667, 121, 168.333 Hz); the 500 Hz configuration also tested (Nyquist 250 Hz) covers all the cited frequencies.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Current (motor current signature).

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor of a lathe; target failure modes the method sought to detect: broken rotor bars and air-gap eccentricity (the tested motor was classified as healthy).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary experimental measurements on laboratory lathe.

**SPQ14 - Was data transformation applied?**  
Yes: windowing and FFT, sideband amplitude extraction.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More complex classifiers, multi-sensor information, prognosis.

## 2000 — Embedded Bearing Fault Detection Platform Design for the Drivetrain System in the Future Industry 4.0 Era

**Cite:** `\cite{chen2021embedded}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx PYNQ-Z2 FPGA (Zynq SoC: PS + PL) with Analog Devices ADcmXL3021 three-axis vibration sensor.

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local processing on embedded FPGA platform (Hilbert transform on PS, random forest classification on PL); offline training.

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PYNQ (Python productivity for Zynq), AXI SPI and AXI DMA (ML library not specified).

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Random Forest classifier with envelope spectrum (Hilbert transform) features; permutation feature importance.

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
FPGA hardware implementation of random forest, DMA for batch data transfer reducing memory-access latency, pre-pruning of decision trees.

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Reported (Table 2, measurement method not described): proposed ADcmXL3021 + PYNQ-Z2 platform 101 mW and 150 g vs 2,632 mW and 1,321 g for the traditional accelerometers + ADLINK USB-2405 DAQ + PC software setup (baseline is a conventional wired DAQ chain, not cloud); higher flexibility and smaller volume. Claimed (not quantified): real-time detection, significant reduction of data-movement latency by DMA, low cost. No latency or cloud comparison measured.

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Expensive/fragile accelerometers affected by temperature, humidity and ground loops; low interpretability of DNNs; real-time requirement.

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not reported.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Not reported.

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy from the normalized confusion matrix (Fig. 6, 630 test samples): per-class recall 0.977 (healthy), 0.883 (outer ring break), 0.970 (outer ring defect), 0.973 (inner ring break), 0.955 (inner ring defect), 0.820 (ball break), 1.000 (cage break); Calculated balanced accuracy ≈ 94.0% (test set is balanced only if the random 25% split is balanced; overall accuracy not reported by the authors); confusion matrix; power consumption and weight (Table 2). No latency metric reported.

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration.

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings in drivetrain systems (mini motor drivetrain).

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary experimental dataset (2,520 samples, 7 bearing conditions).

**SPQ14 - Was data transformation applied?**  
Yes: FFT and Hilbert transform envelope spectrum, feature selection.

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection).

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Explainable and lightweight embedded fault detection for Industry 4.0.

## S00002 — Empirical Mode Decomposition and Neural Networks on FPGA for Fault Diagnosis in Induction Motors

**Cite:** `\cite{camarenamartinez2014empirical}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA (custom SoC design running EMD, ADALINE and the ANN classifier)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: the whole pipeline (EMD, frequency estimation and ANN classification) runs on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB for training; hardware described for FPGA (fixed-point design)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Empirical Mode Decomposition + ADALINE amplitude estimator + feedforward ANN classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
18-bit fixed-point arithmetic and a dedicated parallel hardware structure

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online, real-time diagnosis thanks to FPGA parallelism; no PC needed

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Implementing EMD with full spline-cubic interpolation in hardware; fixed-point rounding errors

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Startup transient is short and non-stationary; only 1024 samples available per test

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy; fixed-point vs floating-point relative error; FPGA resource use and processing time (2.38 ms per IMF at 48 MHz)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current (startup transient)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab test bench with induced faults)

**SPQ14 - Was data transformation applied?**  
Yes: EMD into IMFs and amplitude estimation of frequency components

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis supporting predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Hardware implementation of time-frequency methods for online diagnosis of multiple motor faults

## S00005 — Novel Industrial Wireless Sensor Networks for Machine Condition Monitoring and Fault Diagnosis

**Cite:** `\cite{hou2012novel}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Jennic JN5139 wireless sensor node (32-bit RISC MCU with IEEE 802.15.4 radio)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: features and fault classification run on the sensor node; Dempster–Shafer fusion of results at the coordinator/PC

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
LabVIEW 10.0 (PC side)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural network classifiers on each node plus Dempster–Shafer classifier fusion

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact feature vectors instead of raw data; small neural networks fit to the node

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Cuts transmitted payload by 99% and node energy by 97%, extending node lifetime (106 → 150 h; up to 73 days sending results hourly)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited computation, memory and energy of wireless nodes vs high sampling rates of industrial signals

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy, payload size, node energy consumption and lifetime

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current and vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab test bench)

**SPQ14 - Was data transformation applied?**  
Yes: time/frequency-domain feature extraction on the node

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis / condition monitoring (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
On-sensor intelligence in industrial wireless sensor networks

## S00008 — Condition Monitoring in the Cloud

**Cite:** `\cite{uhlmann2015condition}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 2 nodes with LIS3DH MEMS accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: features and SVM classification on the Raspberry Pi; results and data pooled in the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB for design; Python (NumPy, SciPy, scikit-learn) on the Raspberry Pi

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Support Vector Machine on statistical vibration features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost alternative to expensive commercial monitoring systems; decentralized processing

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High cost and complexity of industrial sensor installation; accuracy drops at higher feed speeds

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (and temperature)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Axis test rig of a CNC centerless grinding machine

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (collected on the test rig)

**SPQ14 - Was data transformation applied?**  
Yes: statistical feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Condition-based / predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-cost wireless sensor networks combined with cloud services

## S00026 — LiReD: A Light-Weight Real-Time Fault Detection System for Edge Computing Using LSTM Recurrent Neural Networks

**Cite:** `\cite{park2018lired}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3 Model B (quad-core 1.2 GHz) with a piezoelectric vibration sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Local inference: the LSTM is trained in the back end and then loaded onto the Raspberry Pi, which collects data, stores it (MongoDB) and detects faults; Node-RED dashboard for monitoring

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras/TensorFlow, Python, MongoDB (PyMongo), Node-RED

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM recurrent neural network (compared with 1-NN+DTW and other models)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Simple preprocessing and few inputs to keep the model light

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Faster analysis and lower network cost than sending data to the cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Handling massive sensor data with limited edge resources

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1 and F2 score; detection speed

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial robot manipulator

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (collected from the robot)

**SPQ14 - Was data transformation applied?**  
Yes: simple preprocessing of the vibration signal

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault detection / predictive maintenance (PHM)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More powerful single-board computers and multi-sensor edge devices

## S00039 — In Situ Motor Fault Diagnosis Using Enhanced Convolutional Neural Network in an Embedded System

**Cite:** `\cite{lu2019situ}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3 Model B (1.2 GHz, 1 GB) plus STM32F407 MCU for acquisition

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: in-situ CNN inference on the Raspberry Pi with results shown on an LCD

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (Python)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Enhanced CNN on 2D images built from the vibration spectrum (B2LS)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Model truncation and smaller input images to cut model size and inference time

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
In-situ diagnosis without a desktop computer; about 2.1 W for the board

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited embedded resources trade off accuracy against execution time

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Robustness to noise tested at several signal-to-noise ratios

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Validation accuracy (100%, >94% after reduction), inference time (<4 s), model size, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Brushless DC motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (BLDC motor test rig with 8 motors)

**SPQ14 - Was data transformation applied?**  
Yes: FFT-based log spectrum converted to grayscale images

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Deep learning on AI chips at the network edge

## S00041 — Fog computing and convolutional neural network enabled prognosis for machining process optimization

**Cite:** `\cite{liang2019fog}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi as fog node next to the CNC machines; cloud server for training

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fog–cloud hybrid: trained CNN runs on the fog layer for detection; training and re-optimization in the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN on fault-detection indexes from power signals, plus a scheduling optimization algorithm

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Signal partitioning, de-noising and indexing before the CNN to lighten fog computation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
70.26% less bandwidth and 47.02% less data-transfer time than a cloud-only system

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High latency and traffic between shop floor and cloud; noisy and long signals hurt CNN accuracy

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
CNN is retrained in the cloud when new reference signals arrive and then redeployed

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise and long signal sequences reduce CNN accuracy and efficiency

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy (98%), epochs to converge, bandwidth and data-transfer time, energy and production efficiency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Machine power

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC machining (tool wear)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (collected in a company's machining shop)

**SPQ14 - Was data transformation applied?**  
Yes: smoothing, partitioning and indexing of power signals

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (prognosis) linked to process re-optimization

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fog computing for industrial AI and joint maintenance/scheduling optimization

## S00043 — Single-Submodule Open-Circuit Fault Diagnosis for a Modular Multi-level Converter Using Artificial Intelligent-based Techniques

**Cite:** `\cite{ke2019single}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA (in the MMC controller, alongside a DSP)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: ANN diagnosis runs on the converter's FPGA controller

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (offline training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Feedforward ANN classifier on submodule capacitor voltages

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA (32-bit floating-point implementation)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Model-free, fast fault detection and localization inside the converter control

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Many switching devices as failure points; need for fast detection with limited sampling rate

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
More experiments needed to improve accuracy and stability

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy and detection/localization time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Submodule capacitor voltages and arm currents

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Modular multilevel converter (MV/HV motor drives)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (SiC MMC prototype)

**SPQ14 - Was data transformation applied?**  
Yes: normalization with logistic sigmoid

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (open-circuit faults)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Higher sampling rates for faster detection; AI in power-electronics controllers

## S00050 — Predictive Maintenance of Induction Motors Using Ultra-Low Power Wireless Sensors and Compressed Recurrent Neural Networks

**Cite:** `\cite{markiewicz2019predictive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NXP MKW41Z512 SoC (ARM Cortex-M0+ at 48 MHz, IEEE 802.15.4 radio) in a wireless sensor node

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: compressed CRNN runs on the sensor node, which sends only one packet with the fault probability. Accuracy was validated on the IMS dataset; the real-motor test confirmed power use and stable operation, but not the network's accuracy

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compressed convolutional recurrent neural network (CRNN)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Pruning and quantization (linear/min-max) plus lower sampling rates

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Much lower energy than sending raw data, with similar accuracy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Very limited MCU memory, compute and energy budget

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Dataset had to be tailored (downsampled) to fit the node's limits

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall; power and energy consumption of the node

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public NASA/IMS bearing dataset; a test on a running induction motor checked power and stability only (accuracy not confirmed)

**SPQ14 - Was data transformation applied?**  
Yes: downsampling to 100–400 Hz

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Processing inside ultra-low-power wireless sensors

## S00077 — Fog-Based Intelligent Machine Malfunction Monitoring System for Industry 4.0

**Cite:** `\cite{v2021fog}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Fog server: industrial controller/micro data center with Intel i5 1.8 GHz

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fog: classification runs on a local fog server in the plant, not in the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Supervised ML classifiers (e.g., SVM, KNN, random forest) on LPC and MFCC features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower delay and better data privacy/security than a centralized cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Detecting malfunctions from sound in noisy industrial environments

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Background noise in industrial sound (tests down to 0 dB SNR)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1 score, ROC; processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic (machine sound)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial valves, pumps, fans and slide rails

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: MIMII

**SPQ14 - Was data transformation applied?**  
Yes: framing and LPC/MFCC features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis / predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fog computing for delay-sensitive IIoT monitoring

## S00081 — Digital Twin-driven online anomaly detection for an automation system based on edge intelligence

**Cite:** `\cite{huang2021digital}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3B+ as edge device

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–cloud: detection runs at the edge; retraining and Digital Twin analytics in the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Gradient Boosting Decision Tree regression inside a Digital Twin for anomaly detection

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Data preprocessing at the edge (instance selection, normalization, feature extraction)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time anomaly detection with less data sent to the cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Dependence on real-time data quality; coordinating edge and cloud

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Model is retrained and redeployed when new labelled data arrive

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Reliance on high-quality real-time data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy and response time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Process variables (temperatures, pressures, flows)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
LiBr absorption chiller

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (prototype chiller)

**SPQ14 - Was data transformation applied?**  
Yes: normalization and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive (anomaly detection for proactive maintenance)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Digital Twin with edge intelligence and dynamic edge/cloud coordination

## S00096 — A Cloud-edge Collaborative Architecture for Data-driven Health Condition Monitoring of Machines

**Cite:** `\cite{shi2021cloud}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Industrial PC (Intel i5 2.3 GHz, 8 GB) as edge node; private cloud of Dell PowerEdge R740 servers

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge collaborative: light model infers at the edge and uncertain cases go to the cloud model

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Kubernetes, Docker, KubeEdge

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Knowledge-distilled MLP/CNN (edge) plus cloud CNN/MLP with a confidence threshold

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation to shrink the edge model

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Balances accuracy against bandwidth; less data sent to the cloud and better privacy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Trade-off between edge model accuracy and data transfer; privacy of training data

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Cloud models need large amounts of machine data, raising privacy concerns

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, bandwidth usage and model size

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (drive and fan end)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows (1024) and multi-sensor health representation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (health condition monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud–edge collaborative training and inference in IIoT

## S00099 — A Novel Online Machine Learning Approach for Real-Time Condition Monitoring of Rotating Machines

**Cite:** `\cite{mostafavi2021novel}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H743ZI2 (Cortex-M7, 480 MHz, 1 MB RAM) with LIS3DSH accelerometer and Zigbee radio

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition, features, training and inference all on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Autoencoder for anomaly detection on time/frequency features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact feature set and small network trained directly on the MCU

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time monitoring and lower data transmission and cost

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Training neural networks on memory-limited MCUs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Autoencoder is trained on-device with the machine's own data (online learning)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision, recall, accuracy and F1 (above 99.9%); power use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Centrifugal pump

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (hydraulic pump test rig)

**SPQ14 - Was data transformation applied?**  
Yes: FFT and time/frequency statistical features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
On-device training on microcontrollers

## S00105 — Real-Time Fault Detection and Condition Monitoring for Industrial Autonomous Transfer Vehicles Utilizing Edge Artificial Intelligence

**Cite:** `\cite{gultekin2022real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson TX2 (256 CUDA cores, 8 GB) on the vehicle

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with middleware: inference on the Jetson; only results go to a FIWARE platform

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
ROS, FIWARE (Orion Context Broker), MongoDB

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LeNet-5 CNN on STFT images with sound and vibration fusion

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Much lower bandwidth by sending only inference results; real-time diagnosis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Bandwidth and cloud load bottlenecks; integrating heterogeneous equipment

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Test accuracy (99.94%), bandwidth, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound and vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial autonomous transfer vehicles (ATV motors)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (collected from the ATV)

**SPQ14 - Was data transformation applied?**  
Yes: STFT spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis / predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Scaling edge AI architectures to fleets of different equipment

## S00126 — An Adaptable and Unsupervised TinyML Anomaly Detection System for Extreme Industrial Environments

**Cite:** `\cite{antonini2023adaptable}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 board with TDK ICM-20948 IMU and temperature sensor (IoT kit)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: model is trained and run on the device; power-line communication for alerts

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Isolation Forest anomaly detection

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight tree model with simple features

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Works without connectivity, lower complexity and cost

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Tight SRAM/flash limits; harsh environments with poor connectivity

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Model is trained locally on the device using data from the target equipment

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy, F1, training/inference time and memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (IMU) and temperature

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Fan bench (target: submersible pumps)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (bench with induced anomalies)

**SPQ14 - Was data transformation applied?**  
Yes: feature extraction from IMU windows

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
TinyML with on-device training for extreme industrial environments

## S00127 — The Edge Application of Machine Learning Techniques for Fault Diagnosis in Electrical Machines

**Cite:** `\cite{delasmorenas2023edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Mega (8 KB RAM) with current sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: features and classification run on the Arduino next to the machine

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (feature extraction and training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Decision Tree, Random Forest and SVM on current spectrum features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Small sample windows (≤512 samples) and few features to fit 8 KB RAM

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost continuous monitoring without cloud or expensive vibration gear

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Memory limits restrict FFT length and extractable features

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Model trained on a public dataset had to transfer to a different machine

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current (MCSA)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (broken rotor bars) on a lathe and a milling machine

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public broken-rotor-bar dataset for training; own lab machines for testing

**SPQ14 - Was data transformation applied?**  
Yes: FFT and sideband features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-sensor classifiers and prognosis at the edge

## S00133 — Edge Solution for Real-Time Motor Fault Diagnosis Based on Efficient Convolutional Neural Network

**Cite:** `\cite{an2023edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F407 MCU (also compared on Raspberry Pi) with ADXL1001 accelerometer and current probes

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: ECNN runs on the MCU and feeds dynamic motor control

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.4.1 (Python), X-CUBE-AI / STM32CubeMX

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Efficient CNN (ECNN) on vibration and three-phase current

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight CNN design and weight-sharing compression

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids upload delays and security risks; real-time diagnosis and control

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Large DL models (27–352 MB) cannot run on MCUs; balancing RAM/ROM and accuracy

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, RAM/ROM use, prediction time (<100 ms), power consumption of the MCU

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and three-phase current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Brushless DC motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (BLDC motor test bench)

**SPQ14 - Was data transformation applied?**  
Yes: windowing and multichannel input arrangement

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis with fault-tolerant control

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Coupling edge diagnosis with real-time motor control

## S00135 — CNN Hardware Accelerator for Real-Time Bearing Fault Diagnosis

**Cite:** `\cite{chung2023cnn}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx FPGA evaluation board (100 MHz)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN accelerator on the FPGA, no cloud upload

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN hardware accelerator

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Quaternary quantization (89% less memory) and down-sampling of the input

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time diagnosis with low-cost hardware close to the machine

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
FPGA resource limits; choosing observation time vs accuracy

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Generated (synthetic) samples did not generalize; only part of test images run on FPGA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, memory reduction, processing time per image

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (electric motor)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: Paderborn University (PU)

**SPQ14 - Was data transformation applied?**  
Yes: down-sampling and signal-to-image conversion

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Embedding diagnosis accelerators inside machine tools

## S00142 — LOPdM: A Low-Power On-Device Predictive Maintenance System Based on Self-Powered Sensing and TinyML

**Cite:** `\cite{chen2023lopdm}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 (240 MHz Tensilica LX6, 512 KB RAM) with a piezoelectric self-powered sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: TinyML inference on the MCU; only alarms sent

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, TensorFlow Lite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Random Forest and DNN (six models compared)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
RF pruning, very short data windows and ultra-low sampling rate

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Milliwatt-level power and about 66.8% energy saving versus IMU-based systems

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Low-power design; memory/compute limits; need for theory on model compression

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (on-device learning suggested)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small data number and very short windows

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy vs data length and dataset size; energy per inference

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (self-powered piezoelectric sensor)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Vibration platform simulating a machine and a prototype field test

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary

**SPQ14 - Was data transformation applied?**  
Yes: FFT and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Self-powered sensing combined with TinyML

## S00147 — A structurally re-parameterized convolution neural network-based method for gearbox fault diagnosis in edge computing scenarios

**Cite:** `\cite{wang2023structurally}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: model trained on a computer and run on the Jetson via Docker

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.11, Python 3.9, Docker

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Structurally re-parameterized CNN (SrepCNN) with MFCC input

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Structural re-parameterization to shrink the inference model

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Faster inference and lower hardware load than cloud-based diagnosis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise in harsh environments; heavy deep models for edge hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noisy signals; need for semi/self-supervised learning when labels are scarce

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy under noise (SNR), parameters, memory, FLOPs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gearboxes

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public gearbox dataset and own test device

**SPQ14 - Was data transformation applied?**  
Yes: MFCC feature matrix

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Generic lightweighting through distillation and pruning

## S00157 — BearingPGA-Net: A Lightweight and Deployable Bearing Fault Diagnosis Network via Decoupled Knowledge Distillation and FPGA Acceleration

**Cite:** `\cite{liao2023bearingpga}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Kintex FPGA

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: vibration goes straight to the FPGA accelerator for real-time diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch (training), Verilog (accelerator)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
BearingPGA-Net: single-layer CNN student trained by decoupled knowledge distillation, with FFT input

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Decoupled knowledge distillation and layer-by-layer fixed-point quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
High speed and low power versus SoC/Virtex/DSP implementations; no server needed

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Small networks generalize poorly and need fine-tuning per machine

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Generalization across machines and noisy conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1/accuracy under noise, parameters, FLOPs, inference time, power consumption, FPGA resources

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus own bearing test rig (online test)

**SPQ14 - Was data transformation applied?**  
Yes: FFT

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lightweight distilled models on low-power FPGAs

## S00162 — An Embedded Machine Learning Fault Detection System for Electric Fan Drive

**Cite:** `\cite{aung2024embedded}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NXP microcontroller board with FXOS8700CQ 3-axis accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN runs on the embedded board for real-time detection

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras/TensorFlow

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Simple 1D CNN (benchmarked against common ML algorithms)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Very simple CNN with automatic features and minimal preprocessing

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low cost, low power, less delay and bandwidth

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Model tied to one specific fan and sensor position

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only normal-operation data plus induced faults for one fan; balanced classes needed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy and loss

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial fan

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (fan test setup)

**SPQ14 - Was data transformation applied?**  
Yes: normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Generalization to other machines and sensor positions

## S00173 — Adaptive Knowledge Distillation-Based Lightweight Intelligent Fault Diagnosis Framework in IoT Edge Computing

**Cite:** `\cite{wang2024adaptive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud training, edge inference: teacher in the cloud, distilled student runs on the Jetson

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.11, Python 3.9, Docker, torchstat

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Adaptive knowledge distillation from a multibranch teacher to a lightweight CNN student

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation (with depthwise/residual lightweight blocks)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Timely diagnosis without cloud delays and data loss

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Balancing diagnostic capacity and efficiency on limited edge hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Transfer learning to adapt the edge model

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Sampling window must match sensor rate and network speed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, memory, inference time on the Jetson

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery (bearings/gears on two test rigs)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (rotating machinery failure simulator and a second rig)

**SPQ14 - Was data transformation applied?**  
Yes: windowing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Richer knowledge representations for distillation

## S00176 — A Novel End-to-End Ensemble UNet Network Based on Edge Computing for Tool Wear Detection

**Cite:** `\cite{chen2024novel}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
UP Squared board with up to three Intel Neural Compute Sticks (model version not specified)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: images segmented on the edge computer beside the machine

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (deployed on Intel Neural Compute Sticks)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Ensemble of UNet segmentation models

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Weight quantization and lightweight ensemble

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids heavy bandwidth and delays of cloud processing

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Data volume, privacy and computation cost on edge devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited and noisy training images

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Segmentation accuracy (Dice), quantized vs float performance, speed

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Images of the cutting tool

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC cutting tools (tool wear)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (tool images)

**SPQ14 - Was data transformation applied?**  
Yes: image preprocessing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool wear monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Ensembles on multiple low-power accelerators

## S00188 — TinyML Anomaly Detection for Industrial Machines with Periodic Duty Cycles

**Cite:** `\cite{martinezrau2024tinyml}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
nRF52840 (Cortex-M4) and RP2040 (dual Cortex-M0+) microcontrollers

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classification and pattern matching run on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
emlearn, micromlgen, scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Decision Tree, Extra Trees, MLP, Naive Bayes, Random Forest, XGBoost with median filter and pattern matching

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Models converted to C; no quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Very fast (<106 µs) and very low energy (<1.16 µJ) per minute of data

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Detecting duty-cycle misuse in real time on small MCUs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Seasonal variation; imbalanced multi-class states

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Macro F1, detected cycles, inference time, energy, flash use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Hydraulic process variables (pressures, temperatures, flows)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Hydraulic conveyor belt in mining

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (4 months of plant data)

**SPQ14 - Was data transformation applied?**  
Yes: 1-min averaging and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive/preventive (abnormal duty-cycle detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Recurrent models on MCUs and automatic preventive actions

## S00218 — MSDF-VAE: A Cloud–Edge Collaborative Method for Fault Diagnosis Based on Transfer Learning

**Cite:** `\cite{li2025msdf}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Edge server with Intel i5, 16 GB RAM and GTX 1060 GPU

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge collaboration: lightweight LAE on the edge selects historical data; transfer learning model trained in the cloud and used at the edge

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.3, Python 3.9

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Variational autoencoder with multiscale convolution and domain fusion (MSDF-VAE) plus lightweight autoencoder (LAE)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight autoencoder at the edge

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
36.9% and 26.8% lower latency than edge-only and cloud-only baselines

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High cloud transmission latency and limited edge resources

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (lack of incremental online updating is noted as a limitation)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few labelled samples; unsuitable historical datasets hurt transfer learning

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.92%), task completion latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings of an electric motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: continuous wavelet transform to time–frequency images

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Incremental learning with online data in cloud–edge frameworks

## S00244 — Decentralized Distributed Sequential Neural Networks Inference on Low-Power Microcontrollers in Wireless Sensor Networks: A Predictive Maintenance Case Study

**Cite:** `\cite{bolat2025decentralized}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Three ESP32-S3 boards (512 KB SRAM) with ADXL345 accelerometers

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local and distributed: the network is split across several MCUs in a wireless sensor network, no cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, Keras, TensorFlow Lite for Microcontrollers

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LeNet CNN partitioned sequentially (DDSNN)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Model partitioning across MCUs instead of compression (keeps 32-bit precision)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Better responsiveness and privacy than cloud inference without losing accuracy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Model too large for one MCU's SRAM; reliance on wireless links between nodes

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99%), per-node computation and transfer latency, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial pump motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (pump vibration testbed)

**SPQ14 - Was data transformation applied?**  
Yes: windowing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Distributed inference over many tiny devices; robustness to poor communication

## S00259 — An edge-deployable TinyML approach enhanced by transfer learning for efficient bearing fault diagnosis

**Cite:** `\cite{gao2025edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3 with self-developed low-power accelerometer module

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with cloud: diagnosis on the relay MCU; results uploaded to an IoT cloud and Windows app

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, Keras, TensorFlow Lite Micro, Arduino IDE

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
ResCNN-LSTM with depthwise separable convolutions

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Quantization with TFLM and transfer learning from a public dataset

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-power diagnosis using idle compute in relay devices; less cloud dependence

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High data and compute demands of ML; limited labelled data

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented as continuous learning. Transfer learning is used only offline, before deployment, to adapt a pre-trained model to the target bearings; no online updates after deployment.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited training data for the target machine

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, recall, F1, training time, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public SEU dataset for pre-training plus proprietary bearing dataset

**SPQ14 - Was data transformation applied?**  
Yes: windowing and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Scaling TinyML systems to large industrial deployments

## S00264 — A Vision-Based Deep Learning Framework for Autonomous Inspection and Damage Assessment of Wind Turbine Blades Using Unmanned Aerial Vehicles

**Cite:** `\cite{jebari2025vision}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson AGX Orin on board a DJI Matrice 300 RTK drone (Zenmuse H20T camera)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local on the UAV: detection and segmentation on board; reports sent to the ground station

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT, Docker

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
YOLOv7 (blade detection/navigation) + DeepLabV3+ (damage segmentation)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorRT optimization and FP16 post-training quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time analysis (42 FPS detection) without continuous cloud link; ~15 W AI load

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Small or thin damage types are hard to segment; power budget of the drone

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Rare damage types required extra public images; class imbalance

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
mAP@0.5, precision, recall, IoU, FPS, power consumption

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
RGB images (thermal available for future use)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Wind turbine blades

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary field-campaign images plus public repositories

**SPQ14 - Was data transformation applied?**  
Yes: image annotation and augmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (inspection and damage assessment)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-modal (thermal) fusion and automated damage severity scoring

## S00270 — Operational State Recognition of a DC Motor Using Edge Artificial Intelligence

**Cite:** `\cite{strantzalis2022operational}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STMicroelectronics SensorTile kit (STM32, 128 KB RAM, 1 MB flash) with digital microphone

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN on the MCU; compared against a cloud implementation

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras, STM32CubeMX / X-CUBE-AI, Edge Impulse (EON)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Two CNN models on MFCC/log-Mel spectrograms

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Post-training quantization and compression with X-CUBE-AI

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Faster state recognition than sending audio to the cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Fitting audio preprocessing and CNN into small RAM; ambient noise

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Background noise environments had to be included in the dataset

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Training/validation accuracy, RMSE, inference time, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
DC motor (states good, broken, heavy load)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary audio dataset (BLDC 42BLF01 motor)

**SPQ14 - Was data transformation applied?**  
Yes: MFCC and log-Mel spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (operational state recognition)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adding vibration/proximity sensors for multiple motors

## S00273 — A Scalable Fog Computing Solution for Industrial Predictive Maintenance and Customization

**Cite:** `\cite{dagostino2024scalable}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi concentrator with Arduino Nicla Sense ME sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fog/edge: sensors send data to the Raspberry Pi, which runs the model locally

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Docker (sandbox for custom models)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM forecasting with anomaly detection

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low power (2–5 W) and real-time local monitoring; flexible for custom models

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited processing of edge nodes; adapting the platform to each customer

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
RMSE, MAE, anomaly detection accuracy (99.81%), memory and CPU use, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature (environmental sensor data)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial equipment in a real plant

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab phase and real-world deployment)

**SPQ14 - Was data transformation applied?**  
Yes: normalization and windowing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Containerized, customizable edge platforms and federated learning

## S00277 — IoT device for detecting abnormal vibrations in motors using TinyML

**Cite:** `\cite{arciniegas2025iot}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Seeed XIAO ESP32S3 with MPU6050 accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with dashboard: inference on the MCU; alerts via MQTT, Node-RED and Telegram

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Edge Impulse, MQTT, Node-RED

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural network on FFT features (compared with Random Forest and SVM)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
8-bit quantization, pruning, Huffman coding and fewer layers

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low latency (25 ms inference, 300 ms end to end) and low power

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Environmental noise, connectivity, scaling to many motors

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented as continuous learning. Transfer learning is used offline to adapt the model before deployment; no online updates on the device.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise in the data; removal of uninformative features

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.5%), precision, recall, F1, latency, power, reliability

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Electric motor bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab and real motor tests)

**SPQ14 - Was data transformation applied?**  
Yes: FFT spectral analysis

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-modal sensors and federated learning

## S00295 — An Edge Intelligent Method for Bearing Fault Diagnosis Based on a Parameter Transplantation Convolutional Neural Network

**Cite:** `\cite{ding2023edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H743 MCU (2 MB flash, 1060 KB SRAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN on the embedded board for real-time monitoring

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (training), PyTorch (learning-rate scheduling)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
S-AlexNet: lightweight CNN via parameter transplantation on grayscale images

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight network and parameter transplantation to the MCU

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less bandwidth and energy than uploading data; real-time status

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Offline PC-based algorithms are hard to port to embedded systems

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise affects recognition; need for own data beyond CWRU

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, inference time (583 ms per sample), memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus proprietary bearing test data

**SPQ14 - Was data transformation applied?**  
Yes: 1D signal to 2D grayscale image

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More efficient models for real-time MCU diagnosis

## S00299 — NN-based Bearing Fault Diagnosis Using Exponential Power Entropy and a Decision Threshold

**Cite:** `\cite{mp2023nn}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx PYNQ-Z2 FPGA board with ADcmXL3021 vibration sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: from sensing to classification display on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Small ANN classifier on entropy-based (EPE) FFT features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Feature-based compact network (98.3% fewer parameters than FaultNet)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time monitoring at lower cost, space and power; no extra acquisition device

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Huge, diverse sensor data; threshold tuning for imbalanced data

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Imbalanced data (PU) and different sampling rates across datasets

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, decision threshold score, power (0.122 mW), computation time, FPGA utilization, parameters

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU and Paderborn plus own laboratory dataset

**SPQ14 - Was data transformation applied?**  
Yes: FFT segmentation and entropy-based feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-power hardware-based condition monitoring

## S00323 — Real-Time Fan Anomaly Detection Using Embedded Machine Learning

**Cite:** `\cite{cong2024real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3 MCU with ADXL345 accelerometer and INA3221 current sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: inference and display on the MCU; MQTT only for data collection

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Edge Impulse

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN and DNN classifiers (compared with classic ML)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
int8 quantization (model ~43 KB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower cost and energy and better security than sending data to the cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Dataset does not cover all fan states in industrial and residential settings

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited coverage of real operating states

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.3%), memory (518 KB flash, 23 KB RAM), processing time (70 ms)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial electric fans (DC fans)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (5 fan models, ~7 h of data)

**SPQ14 - Was data transformation applied?**  
Yes: time/frequency feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
TinyML for low-cost fan monitoring

## S00326 — A One-Dimensional Depthwise Separable Convolutional Neural Network for Bearing Fault Diagnosis Implemented on FPGA

**Cite:** `\cite{liang2024one}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx VC707 FPGA board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN in FPGA hardware for real-time classification

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (training), AMD Vivado 2020.2

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN with depthwise separable convolutions

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolution and DoReFa-Net quantization (~22 KB model)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time health monitoring without sending data to a server

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited edge resources; real conditions differ from datasets

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Real-world scenarios differ from existing datasets

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, memory, power (566 mW at 50 MHz)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: Paderborn University (PU)

**SPQ14 - Was data transformation applied?**  
Yes: down-sampling

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Hardware CNNs that classify raw data with minimal preprocessing

## S00333 — LiteDiagNet: Enhancing noise-resistant fault diagnosis in rotating machinery via IoT-Based cloud-edge collaboration

**Cite:** `\cite{li2025litediagnet}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
HZ-ZYNQ7000 board (dual Cortex-A9 666 MHz, 0.8 TOPS NPU, 1–2 GB DDR3)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge collaboration: diagnosis on edge units; outputs monitored in the cloud via wireless relay

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.1

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LiteDiagNet lightweight CNN with multiscale depthwise convolutions

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise convolutions and compact LiteBlock design

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower bandwidth and storage needs; better data security

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise in signals; model assumes the same fault categories across conditions

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noisy signals and changing working conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, F1, recall, parameters, FLOPs, inference time on the board

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gearbox (rotating machinery)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: XJTU Gearbox

**SPQ14 - Was data transformation applied?**  
Yes: noise injection for robustness tests

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Robust models for varying conditions and new fault types

## S00361 — An On-Device Hybrid Machine Learning Approach for Anomaly Detection in Conveyor Belt Operations

**Cite:** `\cite{martinezrau2025device}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
nRF52840 (Cortex-M4), RP2040 (Cortex-M0+) and Arduino Nano 33 BLE Sense

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: anomaly detection runs on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, XGBoost, scikit-learn, TensorFlow, emlearn, LiteRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid unsupervised + supervised: K-means/Mean-shift/GMM with Extra Trees, RF, NB, MLP

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
8-bit post-training quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Up to 84.5% less energy (4.1 µJ per inference) and less memory

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Need for labelled internal machine modes in previous methods

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarcity of labelled operating-mode data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1 (normal/abnormal cycles), energy, memory use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Hydraulic pressures and motor shaft speed

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Mining hydraulic conveyor belt

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (plant control-system data)

**SPQ14 - Was data transformation applied?**  
Yes: 1-min averaging and 12 engineered features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Recurrent/transformer models for duty cycles on MCUs

## S00368 — Signal Processing Optimization in Resource-Limited IoT for Fault Prediction in Rotating Machinery

**Cite:** `\cite{uselis2025signal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi RP2040 MCU with SCT013 current sensor and MPU-6050 accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: features, PCA and classification run on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
XGBoost, Optuna (hyperparameter search)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
XGBoost on time-domain statistics and PCA components

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Model distillation and size constraint (<200 KB); PCA to shrink inputs

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Diagnosis on ultra-low-cost hardware without cloud computing

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Strict memory, processing and energy limits of low-cost MCUs; no FPU assumptions

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Co-occurring faults complicate diagnosis; feature elimination by correlation alone is risky

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (~94%), macro-F1, model size, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor (misalignment, bearings, voltage unbalance, broken bars)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab induction-motor test bench)

**SPQ14 - Was data transformation applied?**  
Yes: statistical features and PCA

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Distilled tree models for the cheapest MCUs

## S00385 — Evaluating Machine Learning Algorithms for Anomaly Detection in Industrial Engines on Edge Devices

**Cite:** `\cite{araujo2025evaluating}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: unsupervised models run on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python (MQTT-based API); ML library not reported

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Local Outlier Factor, One-Class SVM, Isolation Forest

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight parameter settings for resource limits

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-latency, low-cost autonomous detection without cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
LOF crashed under load; complex models strain CPU and memory

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Each application needs model fine-tuning

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Sensitivity, specificity, inference time, CPU and memory use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature, acceleration, gyroscope and sound

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial engines/motors with induced faults

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (3 industrial engines, 6,000 samples)

**SPQ14 - Was data transformation applied?**  
Yes: FFT and discrete wavelet transform

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cost-effective autonomous monitoring on single-board computers

## S00402 — Toward Chiller Condenser Fouling Factor Prediction using Spiking EdgeAI

**Cite:** `\cite{linaresbarranco2025chiller}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq UltraScale+ on Avnet Ultra96V2 (ReckOn RSNN accelerator)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: RSNN accelerator on the FPGA (AIoT/EdgeAI node)

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Jupyter/PYNQ

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Recurrent spiking neural network (256 recurrent neurons)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Spike encoding of sensor data and on-chip learning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low power (2.1 W, 57% saving vs previous version)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Accelerator limited to 2,250 timesteps per sample

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Accelerator supports on-chip training of the RSNN

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small dataset (1,335 samples) needed spike-distribution techniques

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (>90%), processing time per sample (229 ms), power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Pressures and temperatures

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Chiller condenser (fouling)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (controlled experiments on an R290 chiller)

**SPQ14 - Was data transformation applied?**  
Yes: conversion of sensor readings into spike trains

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Spiking neural networks on low-power FPGAs

## S00440 — Physics informed digital twin approach for real time predictive maintenance of collaborative robotic arms

**Cite:** `\cite{aasa2026physics}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson AGX Orin

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–cloud: agentic edge layer runs the twin and DRL locally, offloading from the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT (FP16)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Physics-informed neural network digital twin plus deep reinforcement learning for RUL and resource allocation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorRT FP16 optimization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Sub-millisecond synchronization (0.92 ms) versus ~120 ms for cloud twins

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Network jitter and electrical noise in plants; fixed robot topology

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Not implemented as continuous learning. A short transfer-learning (offline adaptation) period is needed for each new robot configuration; no online updating after deployment.

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Similarity with physical response (98.2%), latency, fault detection accuracy, RUL error

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Joint torque, encoder, vibration and thermal data

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Collaborative industrial robot arm (UR10e)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (physical UR10e testbed) plus NASA C-MAPSS for generalization

**SPQ14 - Was data transformation applied?**  
Yes: anomaly screening of torque signatures

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (RUL)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Agentic digital twins at the edge for 6G-enabled industry

## S00445 — PIDL-Edge: A Physics-Informed Convolutional Neural Network for Real-Time Bearing Fault Detection in Smart Manufacturing Using the CWRU Dataset

**Cite:** `\cite{arivazhagi2026pidl}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: inference on the Jetson as a deep-edge gateway

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch FX (QAT), TensorRT 8.5

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Physics-informed CNN (PIDL-Edge) with frequency residual loss

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization-aware training and TensorRT

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Sub-10 ms inference (7.4 ms) with physically consistent predictions

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise and load changes; physically inconsistent deep models

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only a laboratory benchmark; poor cross-load generalization

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.7%), F1, noise robustness, latency, memory, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: Hilbert envelope and kinematic band energies

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
RUL regression and federated edge learning

## S00450 — Edge AI for Real-Time Fault Detection in Industrial Electric Motors Using Vibration Sensor Data

**Cite:** `\cite{oleslav2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano and Raspberry Pi 4 with ADXL356 accelerometers and ADS127L01 ADC

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: signal processing and classification on the edge device

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite, PyTorch Mobile, NVIDIA TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN on vibration features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
8-bit quantization (4.8 → 1.2 MB) and 60% pruning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Latency of 5–20 ms and 70–90% less transmitted data than cloud systems

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Cloud delays, network load and data loss; power per node

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.8%), F1, latency (12–18 ms per window), power (3.5–5.2 W)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial electric motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (120 h of motor monitoring at 20 kHz)

**SPQ14 - Was data transformation applied?**  
Yes: FFT and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (early fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Energy-efficient edge AI for sustainable industry

## S00480 — Real-time Anomaly Detection for Downhole Tool Failure Using Edge AI

**Cite:** `\cite{hnatushenko2026real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano (ruggedized, at the rig site)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: all computation on the rig, no cloud dependency

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM autoencoder + LightGBM/gradient boosting classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization and pruning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Inference below 30 ms; no reliance on satellite/cellular links; 65% fewer false alarms

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Remote sites with poor connectivity; strict 50 ms latency budget

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (semi-supervised adaptation planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Very few positive (failure) windows

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision (92%), F1 (0.90), lead time (15–30 s), latency, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Triaxial vibration, torque, weight on bit, rotary speed

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Drilling rigs (downhole tools, drilling motors)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (field data from 12 wells in Kazakhstan)

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-well transfer learning and closed-loop drilling control

## S00496 — AI-Based Fault Prediction for Boiler Feed Pump in Al-sabiya Steam Power Plant in Kuwait Using Logistic Regression and TinyML

**Cite:** `\cite{alhusaini2025ai}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 microcontroller (520 KB RAM, 4 MB flash)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud training, edge inference: model trained in Google Colab and run on the ESP32

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, TensorFlow Lite, Arduino IDE

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Logistic regression (4 classes)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Quantization-aware training and TFLite conversion

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low latency (~12 ms) and low memory for field-level pump control

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited RAM and flash of the ESP32

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (online/federated retraining suggested)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Missing values needed imputation

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (95% on ESP32), precision, recall, F1, latency, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Temperature, pressure, flow, running hours and alerts

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Boiler feed pumps (steam power plant)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (Sabiya Steam Power Plant data)

**SPQ14 - Was data transformation applied?**  
Yes: min-max normalization, imputation and label encoding

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive and federated learning with secure model updates

## S00497 — Edge AI for Fault Diagnosis: Evaluation and Optimization of CNNs on the Jetson Nano Using the MaFaulDa Database

**Cite:** `\cite{carvalho2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: inference on the Jetson with precomputed features

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
ONNX, TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid dual-branch CNN (raw time + spectral descriptors) vs baseline CNN

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Architecture redesign (global average pooling) and FP16/INT8 TensorRT

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Sub-millisecond inference (0.434 ms) and 608 KB footprint

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Parameter explosion with high-dimensional FFT features

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (incremental learning planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (93.45%), F1, latency, throughput, model size

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery (imbalance, misalignment, bearing faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: MaFaulDa

**SPQ14 - Was data transformation applied?**  
Yes: FFT descriptors and z-score normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
End-to-end validation in plants and incremental learning

## S00498 — Edge AI Decision Framework: Quantifying the Sensitivity-Latency Trade-Off in Industrial Bearing Predictive Maintenance

**Cite:** `\cite{reyesmartinez2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 (Xtensa LX6, 240 MHz)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classifiers run on the MCU with stage-aware model switching

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, scikit-learn, micromlgen, Arduino-ESP32 core

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Random Forest, Logistic Regression and SVM selected by degradation stage (Fisher Discriminant Ratio)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Models converted to C; lightweight LR for advanced stages

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Very low latency (LR 184 ns, RF 23.3 µs) inside the sampling window

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Single-precision numeric issues (SVM misclassification on hardware); sensitivity vs latency trade-off

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only one failure mode and small holdouts; weak separability at the incipient stage

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection rate, AUC, false-positive rate, latency (clock cycles)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: NASA IMS (2nd test)

**SPQ14 - Was data transformation applied?**  
Yes: high-pass Butterworth filter, noise gate, kurtosis features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Degradation-stage-aware model selection on MCUs

## S00535 — Real-Time Monitoring System Design for Petroleum Equipment Based on Edge Computing

**Cite:** `\cite{lin2026real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Advantech ARK-1123H industrial gateway (Intel Atom x5-E3940, 4 GB)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Endpoint–edge–cloud: diagnosis at the field gateway; only features and alarms sent to the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite, Docker, Ubuntu 18.04, libmodbus

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight CNN on vibration spectra with PCA

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization (4.2 → 1.1 MB, 3.2× faster)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
6.8 ms inference vs >200 ms cloud round trip; less 4G uplink traffic

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Poor connectivity and latency in oilfields; offline operation

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (federated learning planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Independent post-deployment field samples needed for fair testing

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Fault recognition accuracy (with confidence interval), latency, model size, uplink reduction

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, pressure and other process signals (16 channels at 1 kHz)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Oilfield equipment (drilling pumps, pumping units, compressors)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (oilfield deployment)

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows (2,048 points, 50% overlap), spectra and PCA

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (real-time fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-oilfield deployments with federated learning

## S00544 — Reducing Energy Consumption in an Embedded Classification Pipeline for Fault Diagnosis on a Multicore Microcontroller

**Cite:** `\cite{uselis2026reducing}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi RP2350 MCU (150 MHz; Arm and RISC-V cores)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: whole PCA + XGBoost pipeline on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
PCA projection + XGBoost classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Projection approximation, dual-core workload balancing, input reuse, mixed-precision integer arithmetic

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
242 µs and 12.14 µJ per prediction (97.7% less time, 95.9% less energy than reference)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Workload asymmetry between cores; memory access costs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Macro-F1, inference time, energy per prediction, battery life

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and supply current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
BLDC motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: OpenBLDCData repository

**SPQ14 - Was data transformation applied?**  
Yes: standardization and PCA

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Energy-efficient non-neural inference on multicore MCUs

## S00553 — FPGA-based entropy neural processor for online detection of multiple combined faults on induction motors

**Cite:** `\cite{cabalyepez2012fpga}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA (Xilinx Spartan-3 and Altera Cyclone II)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: entropy features and ANN run on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB Neural Network Toolbox (offline training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Information entropy features + MLP neural network

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Dedicated hardware design

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
1.4–1.6 ms per diagnosis vs 185 ms in software on a PC

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Detecting multiple combined faults online

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy and processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Tri-axial vibration (startup transient)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (multiple combined faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (test bench)

**SPQ14 - Was data transformation applied?**  
Yes: information entropy computation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-cost portable hardware for online multi-fault detection

## S00563 — Smart Sensor for Online Detection of Multiple-Combined Faults in VSD-Fed Induction Motors

**Cite:** `\cite{garciaramirez2012smart}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA-based smart sensor with Hall-effect current sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: FFT, RMS and ANN computed online inside the sensor

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB Neural Network Toolbox (offline training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
FFT + RMS features with ANN classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Dedicated digital hardware design

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Portable online diagnosis with a single current sensor

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Detecting combined faults over a wide VSD frequency range (3–60 Hz)

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current (one phase)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
VSD-fed induction motors (single and combined faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (test bench)

**SPQ14 - Was data transformation applied?**  
Yes: FFT and RMS

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Smart sensors with built-in diagnosis

## S00612 — Deep Learning-Based Bearing Fault Diagnosis Method for Embedded Systems

**Cite:** `\cite{pham2020deep}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN inference on the embedded board

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compact CNN on time–frequency images from AE signals

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Input size reduction (EEMD decomposition) and network pruning with retraining

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Small, cheap, low-power alternative to industrial PCs

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
CNN compute and memory are too high for embedded systems

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, FLOPs, parameters, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic emission

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (compound faults) of an induction motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (bearing testbed)

**SPQ14 - Was data transformation applied?**  
Yes: EEMD and constant-Q/spectrogram images

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Compression-aware CNN design for embedded diagnosis

## S00620 — OutlierNets: Highly Compact Deep Autoencoder Network Architectures for On-Device Acoustic Anomaly Detection

**Cite:** `\cite{abbasi2021outliernets}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ARM Cortex-A72 embedded CPU (also Intel Core i5-7600K)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: autoencoders run on the device

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
OpenVINO (Intel CPU)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
OutlierNets: compact convolutional autoencoders from machine-driven design exploration

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Machine-driven architecture search (as few as 686 parameters, 2.7 KB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low latency on embedded CPUs; deployable in factories

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Deep anomaly models are too heavy for factory devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few public acoustic datasets

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
AUC, parameters, FLOPs, model size, on-device latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial fans, valves, sliders and pumps

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: MIMII

**SPQ14 - Was data transformation applied?**  
Yes: Mel-spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (acoustic anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Design exploration for even lower-power microcontrollers

## S00639 — Tiny-MLOps: a framework for orchestrating ML applications at the far edge of IoT systems

**Cite:** `\cite{antonini2022tiny}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-ROVER-E DevKit V4 (dual-core MCU) running MicroPython

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Far-edge with gateway: model trained and run on the MCU; orchestration via a gateway over power-line communication

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MicroPython, ulab, LibIsolationForest

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Isolation Forest anomaly detection within a Tiny-MLOps loop

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Sub-sampling (500 Hz–2 kHz) and lightweight models

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Much lower cost and energy than Linux single-board computers

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Orchestrating models on non-Linux real-time devices; limited PLC bandwidth

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Models can be retrained and redeployed through the Tiny-MLOps loop

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Deployment, loading and inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings (target: submersible pump)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: NASA IMS bearing dataset

**SPQ14 - Was data transformation applied?**  
Yes: sub-sampling and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
MLOps for tiny devices (deploy, monitor, update)

## S00642 — LM-CNN: A Cloud-Edge Collaborative Method for Adaptive Fault Diagnosis With Label Sampling Space Enlarging

**Cite:** `\cite{ren2022lm}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Edge devices: PCs with Intel i5-8500 CPU and 24 GB RAM; cloud server with Threadripper 3970X and RTX 3090

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge collaboration: global model trained in the cloud, then pruned/distilled for each edge, where diagnosis runs

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Label-split multiple-input CNN (LM-CNN) with multitask adaptive fine-tuning

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Pruning of edge-irrelevant inputs/outputs and knowledge distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Scene-specific, real-time prediction at each edge

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Fault data scarcity and imbalance; heterogeneous equipment and conditions

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Adaptive fine-tuning per edge scene

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Lack and imbalance of fault data; similar faults are easily confused

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy per fault type, location and diameter

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: wavelet denoising and label-coupled data augmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud-manufacturing diagnosis for unknown faults

## S00644 — A TinyML approach to non-repudiable anomaly detection in extreme industrial environments

**Cite:** `\cite{antonini2022tinyml}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Espressif ESP32 DEVKIT V4 (4 MB SPIRAM) with inertial and temperature sensors; ST7540 power-line transceiver

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local retrofitting kit: features, training and inference on the ESP32; results via power-line to a gateway

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MicroPython, ulab

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Unsupervised anomaly detection model trained on the device (TinyML)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Time-domain features on short windows

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower costs and simpler system; works with limited connectivity

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Harsh conditions and scarce resources in extreme industrial environments

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Model is trained on-device with the asset's own data

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection performance, training and inference time, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and temperature

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Fan bench emulating a submersible pump

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (bench data)

**SPQ14 - Was data transformation applied?**  
Yes: time-domain statistical features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Retrofitting legacy assets with TinyML kits

## S00668 — A Self-Powered Sensing System with Embedded TinyML for Anomaly Detection

**Cite:** `\cite{chen2023self}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 MCU with a piezoelectric self-powered sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: TinyML inference on the MCU, only results sent

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, TensorFlow Lite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compressed DNN (three hidden layers), six ML models compared

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorFlow Lite compression; 8-point inputs; ultra-low sampling rate

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Removes most data-transmission power; milliwatt-level operation

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Energy for sensing and transmission in IMU-based systems

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Distortion from very low sampling rates

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (97.6%), power consumption

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (self-powered piezoelectric sensor)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Vibration platform simulating a working machine

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary

**SPQ14 - Was data transformation applied?**  
Yes: FFT and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Self-powered sensors with TinyML

## S00691 — Tiny On-Device Structural Health Monitoring for Wind Turbines Using MEMS Pressure Sensors

**Cite:** `\cite{vondaniken2024tiny}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Wireless sensor node with ARM Cortex-M4F (48 MHz, 80 kB RAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: features and classifier run on the node

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
XGBoost on aerodynamic pressure features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact model (8.6k parameters, 3 kB RAM for features)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids slow wireless uploads; 579 ms and 9 mJ per analysis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited bandwidth in wind farms; memory vs window size trade-off

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (84.1%, 6 damage classes), execution time, energy, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Surface pressure (40 barometers)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Wind turbine blades

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public wind-tunnel dataset

**SPQ14 - Was data transformation applied?**  
Yes: aerodynamic feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (structural health monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Always-on, battery-powered blade monitoring

## S00695 — Lightweight intelligent fault diagnosis method based on a multi-stage pruning distillation interleaving network

**Cite:** `\cite{ren2024lightweight}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano (GPU, ~5 W)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: compressed model runs on the Jetson for real-time diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Depthwise separable CNN compressed by multi-stage pruning and distillation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Constrained gradual pruning + knowledge distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Much lower computation and inference time while keeping high accuracy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Compression usually hurts accuracy; iterative compress–fine-tune cycles are costly

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Robustness to anomalous inputs

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, inference time (vs SVM, BP, KNN)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public Paderborn (PU) plus own bearing test rig

**SPQ14 - Was data transformation applied?**  
Yes: segmentation into 1,200-point samples

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More robust and interpretable compressed models

## S00730 — An Explainable Deep Learning-Based Predictive Maintenance Solution for Air Compressor Condition Monitoring

**Cite:** `\cite{ciobotaru2025explainable}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 and NVIDIA Jetson Nano (compared with a T4 GPU machine)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: models evaluated on the edge devices

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.12, scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hybrid DNN feature extractor + SVM classifier with SHAP explanations

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Feature selection guided by SHAP to drop low-value sensors

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Feasible on low-cost edge devices with explainable outputs

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Small dataset; no real-world noise or disturbances

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only 1,000 observations; little operational variability

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Pressure, temperature, power, vibration and flow

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Air compressor (exhaust valve, bearings, water pump, radiator)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Dataset from a real two-piston air compressor (from prior work)

**SPQ14 - Was data transformation applied?**  
Yes: normalization and feature selection

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Explainable AI for edge predictive maintenance

## S00748 — LightFD: Real-Time Fault Diagnosis with Edge Intelligence for Power Transformers

**Cite:** `\cite{fu2022lightfd}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B with non-contact HYCG-001 sound sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: diagnosis on the Raspberry Pi next to the transformer

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LightFD: lightweight CNN with depthwise separable convolutions on MFCC and spectrogram features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolutions and fast feature extraction

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time response without packet loss or transmission delay

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited edge computing power and costly feature extraction

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
No public dataset of transformer faults

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision (94.64%), recall (95.33%), diagnosis time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound (acoustic)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Power transformers (six fault types)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (on-site recordings)

**SPQ14 - Was data transformation applied?**  
Yes: asymmetric Hamming-cosine window, MFCC and spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fast lightweight acoustic diagnosis at the edge

## S00751 — FFKD-CGhostNet: A Novel Lightweight Network for Fault Diagnosis in Edge Computing Scenarios

**Cite:** `\cite{huang2023ffkd}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
LubanCat2 board (Rockchip RK3568 with NPU)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: diagnosis model runs on the embedded board

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.10, Python 3.10, Ubuntu 22.04

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CGhostNet lightweight CNN distilled from ResNet via fine-grained feature distillation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Ghost modules, depthwise convolution and knowledge distillation (46 kB model)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
High accuracy with low computation on embedded platforms

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complex networks need too many FLOPs and parameters for edge devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (5-fold), inference time on the board, model size, FLOPs

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and gearboxes (machine fault simulator and drivetrain simulator)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (two test benches)

**SPQ14 - Was data transformation applied?**  
Yes: wavelet packet decomposition into time–frequency maps

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fine-grained distillation for embedded diagnosis

## S00757 — Real-Time Anomaly Detection for Industrial Robotic Arms Using Edge Computing

**Cite:** `\cite{kayan2025real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Nicla Sense ME (Cortex-M4, 64 KB RAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with fog: inference on the Nicla; results sent over BLE to a fog node/HMI

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite Micro

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN and LSTM forecasting with residual-threshold anomaly detection

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Quantization, constant folding and pruning of unused operations

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection without cloud; lower latency and better privacy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
64 KB RAM limits model size and float operations

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (online learning considered for future)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy and F1 (~98%), RMSE, inference time, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
IMU (acceleration, gyroscope, magnetometer/quaternions)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial robotic arm

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (26 h of robot data)

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows and quaternion features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive retraining strategies and on-device learning

## S00763 — A Distributed Fault Detection System Based on IWSN for Machine Condition Monitoring

**Cite:** `\cite{neuzil2013distributed}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Wireless sensor node with Atmel ATmega1281 (8-bit, 8 KB RAM) and RF230 ZigBee radio

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Split: training in a central unit; feature extraction and neural classifier run on the nodes (programmed over the air)

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TinyOS, automatic code generation

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
One-class neural network classifier with fusion of node decisions

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Code generated for 8-bit nodes

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids continuous raw data transmission; low power

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Very weak node computing and limited network throughput

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Faulty-state data unavailable (one-class training on healthy state)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification error, response time, power consumption

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machine simulator

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary

**SPQ14 - Was data transformation applied?**  
Yes: feature extraction on the node

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Over-the-air deployment of classifiers to sensor networks

## S00773 — Machine Fault Diagnosis Using IIoT, IWSNs, HHT, and SVM

**Cite:** `\cite{wei2018machine}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Jennic JN5139 wireless sensor node (192 kB ROM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: SVM diagnosis on the node; only results sent to coordinator, gateway and cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (HHT feature extraction)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hilbert–Huang transform features + multiclass SVM

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Only diagnosis results are transmitted instead of raw data

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
HHT not yet feasible on the constrained node

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Diagnosis accuracy (100% for 4 conditions, 92% for 5)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: Hilbert–Huang transform (EMD)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Running full feature extraction on wireless nodes

## S00778 — System Design for Early Fault Diagnosis of Machines using Vibration Features

**Cite:** `\cite{khan2019system}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3 Model B+ (1 GB RAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: real-time KNN classification on the embedded system

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB R2018a

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
K-nearest neighbors

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Compact, low-cost device for early fault diagnosis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
NA

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (91.5%)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Tri-axial vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machine test rig (crack, offset pulley, wear)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (UET mechanical vibration lab)

**SPQ14 - Was data transformation applied?**  
Yes: normalization, windowing, FFT and EMD

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (early detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-cost embedded diagnostic devices for industry

## S00780 — Smart-Sensor for the Automatic Detection of Electromechanical Faults in Induction Motors Based on the Transient Stray Flux Analysis

**Cite:** `\cite{zamudioramirez2020smart}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3 (Cortex-A53, 1.2 GHz) with a triaxial stray-flux sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local smart sensor: processing and diagnosis on the board

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LDA dimensionality reduction + feedforward neural networks

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
LDA reduces 120 features to 3

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online portable diagnosis without a PC; low energy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Current-based methods can give false diagnoses

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy, energy consumption

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stray magnetic flux (axial and radial)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (broken bars and combined faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab motor test bench)

**SPQ14 - Was data transformation applied?**  
Yes: STFT time–frequency maps and statistical band features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-magnitude smart sensors for more faults

## S00790 — Fault diagnosis for industrial rotary machinery based on edge computing and neural networking

**Cite:** `\cite{perminov2020fault}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Kendryte K210 (RISC-V with CNN accelerator, 8 MB SRAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN on the edge device (data streamed by UART for tests)

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN on raw vibration

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time analysis near the machine

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Platform limits (SRAM, supported layers) when porting models

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Validation accuracy (88%), inference time (~212 ms)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: Paderborn University

**SPQ14 - Was data transformation applied?**  
Yes: framing of raw signal

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
CNN analytics on low-cost edge IoT devices

## S00794 — Light-Weight CNN Enabled Edge-Based Framework for Machine Health Diagnosis

**Cite:** `\cite{mukherjee2021light}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi single-board computer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: lightweight CNN runs on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight, non-redundant CNN

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact architecture design to cut size and FLOPs

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids cloud latency, transmission cost and privacy risks

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complex models exceed edge memory and speed

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Generalization across datasets; unlabeled data (IMS)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98–100% offline), inference time, model size, FLOPs

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and IMS

**SPQ14 - Was data transformation applied?**  
Yes: signal segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition-based monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge-compatible unsupervised health classifiers

## S00799 — Automatically Designing Network-Based Deep Transfer Learning Architectures Based on Genetic Algorithm for In-Situ Tool Condition Monitoring

**Cite:** `\cite{liu2021automatically}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Two NVIDIA Jetson Nano boards (with Dell servers for training)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fog/edge: models trained on servers and run on the Jetsons next to the machine tool

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Network-based deep transfer learning with architecture designed by a genetic algorithm (NDTL-GA)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Composite fitness favouring small, fast models for edge devices

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
In-situ, real-time monitoring (inference ≤37 ms)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Few labelled data; manual architecture design and hyperparameter tuning

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Transfer learning from a source domain to new working conditions

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited labelled health-condition data; noise

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1 (hold-out and 6-fold), robustness to noise, inference latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Images of the cutting tool surface (machine vision)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Milling cutters (dry milling)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (milling degradation experiment)

**SPQ14 - Was data transformation applied?**  
Yes: image preprocessing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool condition monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fully automatic architecture search; denoising modules

## S00802 — Smart Sensor for Fault Detection in Induction Motors Based on the Combined Analysis of Stray-Flux and Current Signals: A Flexible, Robust Approach

**Cite:** `\cite{zamudioramirez2021smart}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3 (Cortex-A53) with stray-flux sensor and current clamp

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local smart sensor: processing and FFNN diagnosis on the board

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Feedforward neural network on STFT-based fault indicators

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Single unit that diagnoses online without a PC

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Combining quantities reliably under transient and steady states

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Effectiveness per class (95–100%)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stray flux (axial/radial) and current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (broken bars, misalignment)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab motor bench)

**SPQ14 - Was data transformation applied?**  
Yes: optimized STFT time–frequency maps

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multi-quantity smart sensors

## S00808 — An Embedded System for Stator Short-Circuit Diagnosis in Three-Phase Induction Motors Using Information Theory and Artificial Neural Networks

**Cite:** `\cite{bazan2022embedded}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Texas Instruments DSP TMS320F28379D (dual-core 200 MHz)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition, feature extraction and ANN classification embedded in the DSP

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (offline comparison)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Mutual information features + multilayer perceptron

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Topology selection to fit DSP memory

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost embedded diagnosis matching MATLAB results

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Memory limits of the DSP for larger topologies

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, RMSE vs MATLAB, memory use, processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current (phases A and B)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Three-phase induction motors (stator short circuit)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental bench)

**SPQ14 - Was data transformation applied?**  
Yes: mutual information feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Diagnosis under non-sinusoidal supplies and multiple faults

## S00815 — Unsupervised Anomaly Detection for Electric Drives Based on Variational Auto-Encoder

**Cite:** `\cite{shim2022unsupervised}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Texas Instruments DSP TMS320F28379S

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: VAE anomaly detection runs in real time on the drive's DSP

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras with TensorFlow (training on PC)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Variational autoencoder with reconstruction-error anomaly detection (unsupervised)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection inside the drive; detects untrained failures

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Little abnormal data available; supervised models only detect trained faults

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarcity of abnormal data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
AUROC (0.987), accuracy (92.5%), precision, recall

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor currents and drive signals

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Servo motor drive (SMPMSM with IGBT inverter)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (200 W servo testbed)

**SPQ14 - Was data transformation applied?**  
Yes: low-pass filter and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Unsupervised anomaly detection embedded in electric drives

## S00816 — Fast Fault Diagnosis in Industrial Embedded Systems Based on Compressed Sensing and Deep Kernel Extreme Learning Machines

**Cite:** `\cite{shan2022fast}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq UltraScale+ MPSoC industrial embedded platform

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: compressed sampling and DKELM diagnosis on the embedded platform

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.8, PyTorch 1.7

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compressed sensing + deep kernel extreme learning machine (CS-DKELM)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compressed sensing to shrink data; no back-propagation fine-tuning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Fast diagnosis under 100 ms with less transmission and storage

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Massive monitoring data in resource-constrained embedded systems

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Large data volumes at high sampling rates

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, diagnosis time, reconstruction RMSE

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings and rotating machinery

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus a rotating machinery vibration platform

**SPQ14 - Was data transformation applied?**  
Yes: compressed sensing sampling

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Anomaly detection on multi-source data in industrial embedded platforms

## S00821 — Machine Fault Diagnosis Method Using Lightweight 1-D Separable Convolution and WSNs With Sensor Computing

**Cite:** `\cite{hou2022machine}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NXP/Jennic JN5168/JN5169 wireless sensor node

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: diagnosis on the sensor node; only results sent through the WSN to coordinator and laptop

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (offline training), LabVIEW 2020 (display)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight 1D separable convolution network

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise + pointwise convolutions (478 parameters, ~1.9 kB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less transmitted data and about 15% lower node energy than raw data transmission

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited WSN bandwidth and battery energy

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.3–100%), running time, node energy consumption, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: signal segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
On-sensor deep learning in wireless networks

## S00827 — Noise-Boosted Convolutional Neural Network for Edge-Based Motor Fault Diagnosis With Limited Samples

**Cite:** `\cite{chen2022noise}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson TX1

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: model runs on the Jetson to avoid sending data to the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Noise-boosted CNN (NBCNN) with noise-injection layer

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Small model (<40k parameters, <200 KB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Better data security/privacy; 36.5 ms per frame

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Massive training data and privacy concerns in cloud training

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited training samples and strong class imbalance

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.72%), convergence epochs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Motor bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus own motor test bench

**SPQ14 - Was data transformation applied?**  
Yes: signal-to-grayscale image conversion

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Noise injection to train with few samples

## S00829 — Distributed deep learning enabled prediction on cutting tool wear and remaining useful life

**Cite:** `\cite{li2023distributed}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi edge device (with YHDC SCT013 current sensors and MMA7361 accelerometer)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–cloud: CNN-RF wear assessment at the edge; CNN-LSTM RUL prediction in the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN-RF (edge) and CNN-LSTM (cloud)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight edge model; signal compression into 2D images with encryption

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Fast local wear assessment; less data volume and better security

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Executives distrust pure cloud solutions; secure data exchange

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy of wear classification, RUL error, processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Power/current and vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC cutting tools

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (machining shop data)

**SPQ14 - Was data transformation applied?**  
Yes: elimination of standby periods, segmentation and image conversion

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool wear and RUL)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge–cloud deep learning for tool prognostics

## S00831 — A Tool Condition Monitoring System Based on Low-Cost Sensors and an IoT Platform for Rapid Deployment

**Cite:** `\cite{failing2023tool}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
BeagleBone Black (Cortex-A8, 512 MB) plus Arduino acquisition node

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with IoT platform: model built and run on the BeagleBone; results to a mobile app

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.7, scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Logistic regression

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost, plug-and-play, quick to deploy in SMEs

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Invasive sensors and slow deployment in traditional TCM

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Model can be retrained on the device by adding new training data

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound and current consumption

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC lathe cutting tools

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (machining tests)

**SPQ14 - Was data transformation applied?**  
Yes: min-max normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool condition monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Plug-and-play IoT TCM systems

## S00847 — Online Diagnosis Method for Open-Circuit Fault of NPC Inverter Based on 1D-DSCNN-GMP Lightweight Edge Deployment

**Cite:** `\cite{xie2023online}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: current data sent by USB to the Jetson, which diagnoses online

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D depthwise separable CNN with global max pooling (1D-DSCNN-GMP)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolution, global pooling and TensorRT FP16/INT8

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low cost, low power and short delay; 1.0 ms inference after TensorRT (vs 167.9 ms before)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Laptops cannot be placed in the field; models must be simplified for online use

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98% simulated, 96% HIL/experimental), inference time, parameters, FLOPs

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Three-phase output current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
NPC three-level inverter (open-circuit faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental inverter platform)

**SPQ14 - Was data transformation applied?**  
Yes: preprocessing and simplified label design

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge computing boxes for online power-electronics diagnosis

## S00861 — Implementation of ANN for PMSM Interturn Short-Circuit Detection in the Embedded System

**Cite:** `\cite{kozovsky2023implementation}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Infineon AURIX TC397 microcontroller

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: networks run inside the motor control MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, MATLAB/Simulink 2022b

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
MLP and CNN for inter-turn short-circuit detection

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact networks; no quantization needed (FPU available)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Fast detection inside the control loop instead of seconds-long inference

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Inference time of complex networks limits real use

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy (99.8–100%), inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
dq currents/voltages, second harmonic and speed

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Dual three-phase PMSM

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (dynamometer test bench)

**SPQ14 - Was data transformation applied?**  
Yes: filtering and harmonic extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Neural diagnosis in fail-operational drives

## S00873 — FPGA-Microprocessor Based Sensor for Faults Detection in Induction Motors Using Time-Frequency and Machine Learning Methods

**Cite:** `\cite{osorniorios2024fpga}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx PYNQ-Z2 (FPGA + ARM microprocessor) with infrared thermal sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: features in FPGA IP cores and classification on the ARM processor

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB 2020a, High-Level Synthesis, Python (NumPy)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SVM and k-NN on STFT current features and thermogram statistics

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Hardware IP cores for FFT/STFT and image indicators

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
FFT in 79.6 µs on FPGA vs 385 µs on the processor; online detection

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Infrared sensor limited to 9 fps

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (up to 92.73%), processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Current and infrared thermal images

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (multiple faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (two test benches)

**SPQ14 - Was data transformation applied?**  
Yes: STFT and thermogram mean/standard deviation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More faults and time–frequency ML on FPGA platforms

## S00883 — Fast Online Fault Diagnosis for PMSM Based on Adaptation Model

**Cite:** `\cite{hu2024fast}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Edge computer with quad-core ARM Cortex-A72 at 1.5 GHz (Broadcom), Linux, 8 GB RAM and 5 V supply, with magnetic sensor and MCP3424 ADC

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: model loaded and run online on the edge computer

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Wavelet transform + mask impute (WTMI) deep model with time–frequency domain adaptation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids transmission and cloud processing, cutting response time

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited edge resources; slow and stationary-only online methods

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Domain adaptation with target retraining for new conditions

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Variable working conditions shift data distributions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.01%), inference time per cycle

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Magnetic field signals

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM (inter-turn short circuits)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (online PMSM platform)

**SPQ14 - Was data transformation applied?**  
Yes: wavelet transform

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Faster end-to-end online diagnosis

## S00892 — Real-Time Anomaly Detection Using Hardware-based Unsupervised Spiking Neural Network (TinySNN)

**Cite:** `\cite{mehrabi2024real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Intel Cyclone V FPGA (5CEBA4F17I7)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: unsupervised SNN runs and learns on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
TinySNN: unsupervised spiking neural network (FEAST/ODESA-inspired)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Hardware-optimized SNN with 8-bit spike-rate output

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Energy-efficient real-time anomaly detection at the edge

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Running SNNs efficiently on hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Online unsupervised training adapts to normal operation

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Anomaly detection accuracy, FPGA resource use, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: NASA run-to-failure and Induced Bearing Fault datasets

**SPQ14 - Was data transformation applied?**  
Yes: FFT on 10 ms windows and spike encoding

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Embedding SNNs into distributed IoT anomaly detection

## S00897 — Edge Computing and Fault Diagnosis of Rotating Machinery Based on MobileNet in Wireless Sensor Networks for Mechanical Vibration

**Cite:** `\cite{huang2024edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Wireless vibration sensor node with STM32 microcontroller

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: MobileNet diagnosis on the node; only ~5 bytes of results sent to the monitoring center

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
STM32Cube.AI 7.0

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight MobileNet CNN

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolutions and parameter reduction

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Detection in 135 ms vs ~1000 ms to transmit raw data; much less bandwidth

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High data rates (75 kB/s) strain wireless bandwidth

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, confusion matrix, processing and transmission time, throughput

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery (bearings and gears on a drivetrain simulator)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus drivetrain diagnostics simulator (DDS)

**SPQ14 - Was data transformation applied?**  
Yes: signal segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Interpretable models and integration of all sampled data

## S00901 — FRFconv-TDSNet: Lightweight, Noise-Robust Convolutional Neural Network Leveraging Full-Receptive-Field Convolution and Time-Domain Statistics for Intelligent Machine Fault Diagnosis

**Cite:** `\cite{lee2024frfconv}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: inference on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch Mobile

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
FRFconv-TDSNet: full-receptive-field CNN plus time-domain statistics

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Small-channel depthwise separable convolutions and downsampling blocks

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, noise-robust diagnosis without cloud communication bottleneck

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise robustness on resource-limited devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (on-device training planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noisy environments (tests at −4 to 4 dB SNR)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy with 95% CI, parameters, FLOPs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and gearbox

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU, MFPT and UoC

**SPQ14 - Was data transformation applied?**  
Yes: normalization and time-domain statistics

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Holistic real-time frameworks with on-device training

## S00902 — MKD-SFasterNet: A Lightweight Edge Computing Architecture for Mechanical Fault Diagnosis

**Cite:** `\cite{han2024mkd}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
LubanCat2 (Rockchip RK3568) and Raspberry Pi 4B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: compressed model runs on both boards

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, RKNN-Toolkit2, ONNX Runtime

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
MKD-SFasterNet: slim FasterNet with multilevel knowledge distillation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Channel shuffle, group convolution and multilevel distillation (16.5 kB parameters)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
4 ms inference with compact models on low-cost boards

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Growing model complexity vs limited industrial devices; pruning hurts accuracy

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Variable-speed conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (94–95%), MMACs, parameters, model size, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and gearboxes (SQ test rig and DDS simulator)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (SQ and DDS test rigs)

**SPQ14 - Was data transformation applied?**  
Yes: time–frequency representation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Distilled lightweight architectures for edge diagnosis

## S00920 — Sound-Based Industrial Machine Malfunction Identification System by Deep Learning Approach

**Cite:** `\cite{prasetio2024sound}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 with INMP441 microphone

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN classifies machine sound on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Edge Impulse

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN on Mel-filterbank energy (MFE) features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Fast response on low-cost hardware without manual inspection

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noisy industrial environments

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise in recordings

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy per machine (75–100%), processing time (213 ms)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial fans, valves, pumps and slide rails

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: MIMII

**SPQ14 - Was data transformation applied?**  
Yes: Mel-filterbank energy features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (malfunction detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Denoising autoencoders for noisy conditions

## S00921 — VARADE: a Variational-based AutoRegressive model for Anomaly Detection on the Edge

**Cite:** `\cite{mascolini2024varade}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX and Jetson AGX Orin

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: anomaly detection runs on the Jetson boards connected to the robot

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.11, scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
VARADE: variational autoregressive anomaly detector (vs AE, LSTM, kNN, Isolation Forest, etc.)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Light autoregressive architecture chosen for edge execution

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids cloud latency and bandwidth; best trade-off of accuracy, power and inference frequency

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Deep anomaly models are computationally heavy for edge devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
AUC-ROC (0.84), inference frequency, power, CPU/GPU/RAM use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
IMU signals from 7 joints (acceleration, gyroscope, temperature) and energy meter

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
KUKA industrial robot arm in a pilot production line

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (pilot line data)

**SPQ14 - Was data transformation applied?**  
Yes: windowing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lightweight multivariate anomaly detection on edge GPUs

## S00922 — Edge Computing-Enhanced Cross-Domain Fault Diagnosis Using the Lightweight Spatial Pyramid Network

**Cite:** `\cite{wang2024edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud training, edge deployment: model trained in the cloud, classifier fine-tuned and run at the edge

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight Spatial Pyramid Network (LSPNet) with dilated convolutional pyramid and hierarchical feature fusion

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Grouped pointwise and depthwise dilated separable convolutions

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection close to the data source

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Cross-domain shifts between working conditions and equipment

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Classifier fine-tuning with few-shot samples from target equipment

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few target-domain samples

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy across domains, parameters, FLOPs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gear system and rotating machinery fault simulator

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public UConn Benchmark Gear System plus rotating machinery fault simulator

**SPQ14 - Was data transformation applied?**  
Yes: signal segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cross-domain lightweight diagnosis at the edge

## S00931 — A Deployment Method for Motor Fault Diagnosis Application Based on Edge Intelligence

**Cite:** `\cite{Zhou_2024}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B with MCC118 measurement board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: quantized student model runs on the Raspberry Pi with an HMI

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow Lite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
MSCNN-LSTM with attention (teacher) distilled into a student model

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation + post-training quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower latency and real-time diagnosis compared with centralized systems

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Real-time and accuracy limits in complex industrial settings

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, inference time, memory, CPU use, throughput

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Servo motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (servo motor test setup)

**SPQ14 - Was data transformation applied?**  
Yes: min-max normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Generalizing edge models to more systems

## S00939 — Predictive Maintenance Based on Embedded AI and Wireless Monitoring of Working Environment

**Cite:** `\cite{ma2024predictive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F429 MCU (Cortex-M4, 180 MHz) on Zigbee sensor nodes

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: diagnosis on the MCU; Zigbee IoT network for status and environmental monitoring

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight time-delay neural network (TDNN)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Weight pruning and knowledge distillation (51.65 KB flash, 35.88 KB RAM)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Flexible wireless multi-device monitoring with on-device AI

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited computing power; inflexible wired systems

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (~91%), flash and RAM use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration plus environmental parameters

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Motor bearings and a machine tool test bench

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus machine tool test bench

**SPQ14 - Was data transformation applied?**  
Yes: segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Embedded AI combined with environmental monitoring

## S00948 — SDMC-Net: A Lightweight and Deployable Fault Diagnosis Network Using Self-Distillation and Multiscale-Depth Convolution

**Cite:** `\cite{li2025sdmc}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: model converted to ONNX and run on the Jetson for real-time diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.9 (training), ONNX Runtime

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SDMC-Net with group conv-transposed convolution blocks and self-distillation from last batch

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Group/transposed convolutions and self-distillation (model ~16 kB, 80× smaller than LiConvFormer)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, low-power diagnosis on low-cost edge hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Growing model complexity vs edge limits; generalization of shallow networks

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (~99%), parameters, FLOPs, model size, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Planetary gearbox and bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: XJTU gearbox and Paderborn University

**SPQ14 - Was data transformation applied?**  
Yes: segmentation and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lightweight deployable models with better generalization

## S00950 — Unknown Fault Diagnosis of Motors Based on Incremental Learning and Edge Computing

**Cite:** `\cite{lu2025unknown}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B (edge node); cloud server with i9 and RTX 3060 for training

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge: initial training in the cloud; diagnosis, automatic incremental learning and redeployment at the edge

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Convolutional encoder with training guide-separation module + feature similarity matching

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact encoder with far fewer parameters than alternatives

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time unknown-fault diagnosis (~2.09 ms) with automatic retraining near the data

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Storage limits at edge nodes; catastrophic forgetting

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Automatic incremental learning at the edge (edge joint training) to add new fault classes

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Unknown faults lack labelled samples

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Average accuracy over the data stream, inference time, parameters

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
BLDC motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (BLDC motor test rig)

**SPQ14 - Was data transformation applied?**  
Yes: segmentation (512-point samples)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis including unknown faults

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Incremental learning for full-lifecycle monitoring

## S00953 — Application of Edge Computing Based on MultiScale Convolutional Neural Networks in Gear Fault Diagnosis

**Cite:** `\cite{chen2024application}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Orange Pi AI Pro (Huawei Ascend AI processor)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: lightweight model converted and run on the edge node for online diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Ascend model converter (.om)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multi-scale CNN with multi-knowledge distillation (MSCNN-MKD)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation (18.54k parameters, 41.54M FLOPs)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online diagnosis with 1.07 ms inference

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Deploying deep models in real industrial environments

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.76%), parameters, FLOPs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gears (parallel shaft gear train, 7 fault types)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (gear test bench)

**SPQ14 - Was data transformation applied?**  
Yes: min-max normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Distilled models on AI development boards

## S00958 — A Lightweight Fault Diagnosis with Domain Adaptation for Defected Bearings

**Cite:** `\cite{jiao2025lightweight}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ARM Cortex-M4 MCU (168 MHz, 1 MB flash, 192 KB SRAM) on a custom acquisition board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition and diagnosis on the embedded platform

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.3, Python

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
S-transform + MobileNet with knowledge distillation and domain adaptation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation (32.1k → 8.7k parameters)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less communication; inference time down to 9.72 ms

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Dependence on signal quality; limited validation in extreme conditions

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Domain adaptation for varying operating conditions

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Labelling cost; sensor placement errors

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary test platform plus public Paderborn University

**SPQ14 - Was data transformation applied?**  
Yes: S-transform time–frequency matrices

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Active learning and multi-sensor fusion

## S00959 — Streamlined Bearing Fault Detection Using Artificial Intelligence in Permanent Magnet Synchronous Motors

**Cite:** `\cite{delasmorenas2025streamlined}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–fog–cloud: diagnosis at the edge; retraining in the fog; digital twin in the cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, scikit-learn, XGBoost, LightGBM, CatBoost, TensorFlow

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LightGBM (best among several ML models)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Minimal features from envelope spectrum harmonics

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Non-intrusive, low-cost detection (23 ms inference, 51 ms total)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Fundamental supply frequency masks fault harmonics; MCU memory too small for some models

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Fog layer retrains the model with fleet data

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Speed and load variations

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, F1, preprocessing and inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: Paderborn University

**SPQ14 - Was data transformation applied?**  
Yes: FFT and Hilbert envelope analysis

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Hierarchical edge–fog–cloud with digital twins

## S00964 — Edge vs. Cloud: Empirical Insights into Data-Driven Condition Monitoring

**Cite:** `\cite{walani2025edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3B (edge) compared with AWS EC2 (cloud)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge vs cloud comparison: models trained and run on both platforms

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB R2023b (features), Python 3.11, Docker; ML library not reported

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SVM, k-NN and Decision Trees

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Feature engineering reduces data from ~8 MB to ~10 KB

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Edge gives real-time processing and less network load; cloud has more resources but higher cost and latency

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Edge limited to lightweight models; energy not evaluated

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1, training and inference time, CPU and memory use, cost, scalability

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current (PSD); voltages and vibration available

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (broken rotor bars)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public (IEEE DataPort motor dataset)

**SPQ14 - Was data transformation applied?**  
Yes: power spectral density features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Total cost of ownership studies of edge vs cloud

## S00968 — Hybrid Approach for Machine Anomaly Detection Across Diverse Operating Conditions: Combining Self-Supervised Learning With Vibration Statistics

**Cite:** `\cite{lee2025hybrid}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: anomaly detection runs on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Self-supervised auxiliary classifier (rotating-speed pretext task) combined with vibration statistics

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA (no extra optimization; max 6.77 ms)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time anomaly detection within measurement windows

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Scarce labelled faults and varying operating conditions

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Scarcity of labelled faulty data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, recall, FPR, precision, F1, AUC, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (plus rotating speed)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: UOS, HUST and XJTU-SY

**SPQ14 - Was data transformation applied?**  
Yes: statistical features and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Unsupervised on-device fault detection under constrained hardware

## S00970 — Black-box domain adaptation for cross-domain on-device machinery fault diagnosis via hierarchical debiased self-supervised learning

**Cite:** `\cite{zhu2025black}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge black-box adaptation: source model in the cloud (API only); lightweight target model trained and run on the edge device

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hierarchical debiased self-supervised learning (HDSSL) with debiased distillation and prototypical self-training

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight target network trained on-device

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Privacy (no source data transfer), lower memory, no cloud latency

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noisy, class-imbalanced API predictions; domain shift

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
On-device training on unlabeled target data

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
No labels in the target domain; class imbalance

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy and macro-F1

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU and Paderborn plus a practical dataset

**SPQ14 - Was data transformation applied?**  
Yes: segmentation and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Online cross-domain on-device diagnosis

## S00991 — An Adaptive Quantization Method for Edge Computing-Based Fault Diagnosis

**Cite:** `\cite{bao2025adaptive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx PYNQ-Z2 FPGA board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: quantized model deployed on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN quantized with adaptive quantization intervals and knowledge distillation (AQIKD)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Low-bit quantization-aware training with progressive soft-label distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less storage and compute; uses fixed-point FPGA units

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Floating-point redundancy in DNNs on edge hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy at different bit-widths, resource use, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and magnetic leakage signals

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors and PMSMs

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (motor test benches)

**SPQ14 - Was data transformation applied?**  
Yes: normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Binary (extreme) quantization of diagnosis models

## S01002 — Embedded Bearing Fault Diagnosis Based on SP-WDCNN

**Cite:** `\cite{zhu2025embedded}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H743 MCU (Cortex-M7)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: model runs on the embedded system

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras, TensorFlow Lite (dynamic-range quantization), X-CUBE-AI / STM32CubeMX

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SP-WDCNN lightweight CNN on raw vibration

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolution, batch norm and dynamic-range 8-bit quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Inference time cut by 84%, flash by 93%

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Large, noise-sensitive models hard to run in real time

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, flash, inference time (8.9 ms)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lightweight noise-robust models for MCUs

## S01008 — Multimodal Cloud-Edge Collaborative Optimization with Bidirectional Knowledge Flow

**Cite:** `\cite{luo2025multimodal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX (edge); cloud servers for the large model

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Heterogeneous cloud–edge: large CLIP-ViT model in the cloud, lightweight MobileViT model at the edge with two-way knowledge flow

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Cloud: CLIP-ViT-L/14 + dilated convolutions + Transformer-GRU; edge: MobileViT with temporal module

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation with visual-anchor feature alignment

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time edge analysis while sharing knowledge with the cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited edge resources and cross-modal feature gaps

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Bidirectional cloud–edge optimization keeps models co-evolving

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Multimodal data alignment; edge data scarcity

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (92.7%), F1, AUC

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Images, oil chromatography (DGA) and partial discharge data

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Power transformers (10 substations)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (15,000 multimodal samples)

**SPQ14 - Was data transformation applied?**  
Yes: multimodal feature alignment

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (defect detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud–edge co-evolving multimodal models for smart grids

## S01025 — Intelligent automated fault detection framework for single phase motors using real time monitoring and machine learning

**Cite:** `\cite{shukla2025intelligent}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 with ADS1115 ADCs, ADXL335 accelerometer, SCT-013 current, DS18B20 temperature and voltage sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: real-time ML inference on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python on Raspberry Pi (Thonny IDE); ML library not reported

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Random Forest (best), plus Logistic Regression, SVM, KNN, Naive Bayes

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Affordable real-time diagnosis with multiple sensors

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Sensor read latency; dependence on accurate sensor readings

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small dataset (2,250 samples)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.5%), precision, recall, F1, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, current, voltage and temperature

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Single-phase induction motor (bearing, winding, capacitor, undervoltage faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (320 W motor experiments)

**SPQ14 - Was data transformation applied?**  
Yes: feature extraction from sensor readings

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lower latency and more fault types

## S01027 — A Deep Learning Approach Enhanced by Discrete Wavelet Transform for Precise Fault Classification in Rotating Machinery Systems

**Cite:** `\cite{jumaa2025deep}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq UltraScale+ MPSoC (ZU5EV, Puzhi AI 4EV kit)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: inference on the FPGA; results passed to the ARM core for logging/display

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Vitis AI, Vitis/Vivado 2023.1, PYNQ

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Attention CNN-LSTM with involution layers and DWT denoising

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
8-bit fixed-point quantization with Vitis AI (2.1 MB model)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
12.6 ms latency and under 4.3 W

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise and compound faults

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (adaptive retraining proposed)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only CWRU benchmark used

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.21%), precision, recall, F1, AUC, latency, power, FPGA resources

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (single and compound faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: discrete wavelet transform denoising

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Online learning to handle drift in field systems

## S01029 — Physics-Informed Intelligent Motor Fault Detection

**Cite:** `\cite{li2025physics}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Nano 33 BLE Sense (Cortex-M4F 64 MHz, 256 kB RAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classifiers run on the board

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Extreme Learning Machine, MLP and other classifiers on physics-informed features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Physics-informed feature selection to cut dimensionality

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Instant response at the edge instead of a central server

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Low storage and compute; interpretability

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, memory use, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Current, torque and rotational speed

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Brushless servomotor (ECI 63.40)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (test bench)

**SPQ14 - Was data transformation applied?**  
Yes: DFT and sideband-based feature selection

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Physics-informed TinyML for interpretable diagnosis

## S01035 — Leveraging Lightweight AI for Anomaly Detection in Mechanical Power Transmission At The Edge

**Cite:** `\cite{ayadi2025leveraging}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Nano 33 BLE Sense (Cortex-M4F) with built-in LSM9DS1 IMU

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: TinyML model runs on the Arduino

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural network classifier on time- and frequency-domain features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection with minimal resources

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Separability of similar faults; limited dataset

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small in-house dataset (753 samples); 73.19% accuracy on unseen data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, F1, precision, recall, AUC

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (acceleration, angular rate, orientation)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
DC motor power transmission (loose, misaligned, noisy states)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab setup)

**SPQ14 - Was data transformation applied?**  
Yes: 1 s windows and time/frequency features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More scenarios and adding electrical signals

## S01036 — MobiKanViT: Feature-Enhanced Lightweight CNN in Mobile Edge Computing for Real-Time Bearing Fault Diagnosis

**Cite:** `\cite{huang2025mobikanvit}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Three Android smartphones (mobile edge devices)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud training, mobile edge inference: model trained on a PC and run on the phones

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.11

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
MobiKanViT: MobileViT with efficient multiscale attention and KAN convolutions

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depth scaling (γ) and FP16/INT8 post-training quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Removes cloud delays; low-cost on-site diagnosis (33 ms on phone)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Large deep models and reliance on special hardware like FPGAs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, inference time, peak memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (converted to grayscale images)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and SEU (DDS)

**SPQ14 - Was data transformation applied?**  
Yes: normalization to grayscale images

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Using smartphones as portable diagnosis devices

## S01051 — Explainable gradient boosting model for on-device mechanical anomaly detection trained and validated using data from a petrochemical process simulation facility

**Cite:** `\cite{ji2026explainable}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H743ZIT6 MCU with AC965 accelerometer and custom conditioning circuit

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: model deployed on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
STM32CubeIDE, X-CUBE-AI 10.0, TensorFlow 2.14, SHAP

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Gradient boosting model (compared with 1D and 2D CNNs) with SHAP explanations

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
SHAP-guided feature selection (27 → 14 features)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Very small RAM (2.04 KiB) and fastest inference (18 ms) with explainability

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Need for trustworthy, explainable AI in petrochemical plants

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, inference time, parameters, flash and RAM

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Petrochemical process equipment (simulation facility with pumps, heat exchangers, distillation)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (petrochemical pilot facility)

**SPQ14 - Was data transformation applied?**  
Yes: time/frequency features and FFT

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Explainable on-device AI for process industries

## S01066 — A Low-Resource Hardware Design for Bearing Fault Detection Using Support Vector Machines

**Cite:** `\cite{timmer2026low}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq-7020 FPGA (ZedBoard); also 65-nm ASIC synthesis

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: SVM accelerator in hardware

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
VHDL, Vivado

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Support Vector Machine (1-vs-1) on time-domain features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Minimal feature subset, quantization and integrated normalization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
6× fewer LUTs and 8× fewer flip-flops than prior designs; µW-level ASIC power

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Over-parameterized neural accelerators demand too much hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.9–98.4%), LUTs, flip-flops, power, area

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: time-domain feature extraction and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Resource-conscious accelerators using classical ML

## S01067 — An Efficient Fault Diagnosis Framework for Rotating Machinery Combining Progressive Knowledge Distillation and FPGA-Based Acceleration

**Cite:** `\cite{zhu2026efficient}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx ZYNQ-7045 FPGA

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN accelerator on the FPGA for online diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Vitis HLS

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight CNN trained by progressive knowledge distillation (1.32k parameters)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Progressive distillation, quantization, Winograd convolution, ping-pong buffers

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low power and low latency for real-time monitoring

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Retraining and redeployment needed for new machine types

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (online learning on FPGA planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise masking impact signals

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, F1, parameters, latency, resource use, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public HUST plus own bearing dataset

**SPQ14 - Was data transformation applied?**  
Yes: normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive low-power models with online learning on FPGAs

## S01083 — SEGMN: A Lightweight Model for Bearing Fault Diagnosis on IoT Edge Device

**Cite:** `\cite{li2026segmn}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
CanMV K230 board (RISC-V CPU + 6 TOPS NPU) with built-in microphone

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: bare-metal inference on the K230

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, ONNX

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SEGMN: MobileNetV2 with SE attention on STFT images

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Channel adaptation, simplified inverted residuals and uint8 post-training quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost, low-latency diagnosis robust to noise

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise and limited edge resources

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Most models are only validated in software on public data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy under noise, memory, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (CWRU) and sound (on-site microphone)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus on-site test bench

**SPQ14 - Was data transformation applied?**  
Yes: STFT grayscale images

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multimodal fusion and extreme-condition adaptability

## S01101 — Self‐Powered Bearing Sensing and Real‐Time Fault Diagnosis Enabled by Non‐Invasive Triboelectric Sensors and Edge AI Acceleration

**Cite:** `\cite{zhu2026selfpowered}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx ZYNQ-7045 SoC FPGA with a self-powered triboelectric bearing sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition and 1D-ViT inference on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Vivado HLS 2023.1 (C++), Vivado Block Design

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D Vision Transformer (1D-ViT)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Post-training quantization; tiled matrix-multiply engine with on-chip memory

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
0.108 ms diagnosis latency and lower power than CPU/GPU

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Space and power limits of conventional sensor networks

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Variable speed and load conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98% online), latency, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Triboelectric signals (self-powered sensing)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (6208)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (bearing test bench)

**SPQ14 - Was data transformation applied?**  
Yes: time–frequency analysis of triboelectric signals

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis and condition monitoring (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Self-powered sensors combined with edge AI accelerators

## S01102 — Wireless Predictive Maintenance for BLDC Fans using STM32

**Cite:** `\cite{dsa2025wireless}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F411RE MCU with GY-521 (MPU6050) accelerometer; ESP32 for wireless link

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: anomaly detection on the STM32; results sent wirelessly via ESP32

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NanoEdge AI Studio

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
NanoEdge AI anomaly detection model

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection without internet dependency; low cost for SMEs

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
BLE latency; no on-device training or adaptation to drift

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy and latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
BLDC fans (industrial setting)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (fan tests)

**SPQ14 - Was data transformation applied?**  
Yes: FFT/feature extraction by NanoEdge AI

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Wireless, energy-efficient edge predictive maintenance

## S01103 — FedAKD: A Lightweight Federated Adaptive Knowledge Distillation Method for Fault Diagnosis

**Cite:** `\cite{han2026fedakd}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
LubanCat2 (Rockchip RK3568) and Raspberry Pi as federated clients

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Federated learning evaluated by simulation on a PC (i5 + GTX 1660 Super); the trained model was then deployed for inference on a LubanCat2 (RK3568 NPU) and a Raspberry Pi 4B

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.10 (Python 3.7), RKNN toolkit, ONNX Runtime

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Federated adaptive knowledge distillation (FedAKD) with SFasterNet student

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Local adaptive distillation with dynamic loss weighting (29.56 KB parameters)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Privacy plus much lower compute and communication than ResNet-based FL

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High computing and communication overhead of federated learning on edge devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Federated rounds update local models (in simulation)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Device resource imbalance; non-IID data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, MMACs, communication cost

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings/gears (SQ and DDS rigs) and a 2-MW wind turbine gearbox

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary test rigs plus real wind-turbine data

**SPQ14 - Was data transformation applied?**  
Yes: Gaussian noise and wavelet packet decomposition images

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Robust FL under bandwidth changes and asynchronous updates

## S01114 — Array-Multiplexed CNN Hardware Accelerator for End-Side Fault Diagnosis in Resource-Constrained Wireless Sensor Networks

**Cite:** `\cite{tan2026array}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA-based end node of a vibration wireless sensor network

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN accelerator on the WSN node

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 2.5 (training), Verilog

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compact CNN (8.34k parameters) with operator-sharing PE arrays

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Operator-sharing PE arrays and memory-mapping controller

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
About 10× faster than an STM32H750 at similar power

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited logic resources and power on WSN nodes

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.61%), parameters, FLOPs, inference time, power, resources

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Drivetrain gearbox (planetary and parallel)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (DDS gearbox dataset)

**SPQ14 - Was data transformation applied?**  
Yes: 1,024-point segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
End-side deep learning accelerators for WSNs

## S01117 — Edge-Oriented Bearing Fault Diagnosis via Triple-Lightweight Network With Adaptive Pruning

**Cite:** `\cite{zhan2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: pruned model runs on the Jetson with TensorRT

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, TensorRT 8.5, JetPack

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
APTL-net: triple-lightweight CNN with frequency-domain multiscale convolution and adaptive pruning

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Adaptive structured pruning with group sparse regularization; TensorRT

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids latency and security issues of raw data transmission

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Iterative pruning is slow and costly; scale-varying fault features

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.54%), FLOPs, parameters, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Motor bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus physical platform with real sensors

**SPQ14 - Was data transformation applied?**  
Yes: frequency-domain decomposition

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multisensor and variable-speed long-term field trials

## S01124 — Adaptive Quantization for Lightweight Fault Diagnosis With FPGA-Accelerated Edge Inference

**Cite:** `\cite{bao2026adaptive}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx PYNQ-Z2 FPGA board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: quantized CNN accelerated on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN quantized with AQEMM (adaptive quantization with trainable basis vectors)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Low-bit (4-bit) non-uniform quantization; line and window buffers

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Inference from 40 ms (ARM) to 6.7 ms on FPGA with few resources

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Uniform quantization loses accuracy; STE gradient bias

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Non-stationary, noisy motor signals

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy vs bit-width, latency, LUT/BRAM/DSP use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and stray magnetic flux

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors and PMSMs

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (motor test benches)

**SPQ14 - Was data transformation applied?**  
Yes: signal-to-image conversion

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Binary quantization and wider equipment types

## S01129 — Embedded LSTM-autoencoder for FFT-guided BLDC motor fault detection

**Cite:** `\cite{matoscarvalho2026embedded}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H563 MCU (AI co-processor on a dual-MCU motor control board)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: anomaly detection on the board's secondary MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, X-CUBE-AI

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LSTM autoencoder (reconstruction-error anomaly detection)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
FFT-guided down-sampling (20 kHz → 625 Hz) and weight compression

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Sub-second detection (~0.042 s) on the production board

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Only on-board electrical signals available; X-CUBE-AI operator limits

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Imbalanced data (few abnormal motors)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.67%), latency, memory footprint

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Three-phase motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
BLDC motors (factory end-of-line testing)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (industrial production line data)

**SPQ14 - Was data transformation applied?**  
Yes: FFT analysis, steady-state segmentation, down-sampling

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault detection (board designed for predictive maintenance and EoL testing)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More motor types and lighter architectures

## S01132 — A Novel Lightweight Distributional Knowledge Harmonization Framework for Acoustic Emission-Based Marine Pipeline Leak Pattern Recognition

**Cite:** `\cite{lu2026novel}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H7B3 MCU (Cortex-M7, 280 MHz, 1.4 MB SRAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud training, MCU inference on site

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python/PyTorch (training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Distilled lightweight CNN student (DKH distillation framework)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation (0.33% of teacher parameters); INT8 optional

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
2.54 ms per-sample recognition without stable connectivity

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Unstable offshore links and limited bandwidth for high-rate AE

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (incremental learning planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Leak signals with very similar spectra

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, macro-F1, parameters, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic emission

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Offshore oil and gas pipelines (leakage)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab and South China Sea platform) plus public water-network dataset

**SPQ14 - Was data transformation applied?**  
Yes: segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (structural health monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Test-time adaptation and cloud–edge incremental updates

## S01142 — Deployment-Aware Comparison of Classical Machine Learning and 1D CNN for Bearing Fault Diagnosis on Embedded Hardware

**Cite:** `\cite{pryma2026deployment}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: models run on the Jetson (CPU and GPU/TensorRT)

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Linear SVM, XGBoost and 1D CNN

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorRT FP16 and INT8 quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
INT8 CNN latency 0.26 ms (24× faster than CPU)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Balancing accuracy against latency and memory

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only CWRU benchmark; lacks real variability

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, latency, throughput, peak memory, GPU load, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: feature extraction for classical models

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Online adaptation and broader deployment criteria

## S01149 — A Lightweight Graph Knowledge Distillation Framework for Real-Time Equipment Health Prediction on Edge Devices

**Cite:** `\cite{fei2026lightweight}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud teacher, edge student: compact model runs on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LiteGKD: graph Transformer teacher distilled into a GraphSAGE student

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Relation-preserving graph knowledge distillation (0.41M parameters, 1.62 MB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
7.8 ms latency within edge memory and time budgets

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High-capacity graph models too costly for embedded gateways

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Graph topology often partially unknown

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
RMSE, score, parameters, size, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration features and sensor channels

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings (and turbofan engines)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: IEEE PHM 2012 and NASA C-MAPSS

**SPQ14 - Was data transformation applied?**  
Yes: windowed correlation graphs and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (RUL)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Self-supervised topology discovery and continual distillation

## S01150 — Real Time ANN-Based Fault Detection in PLC Controlled Coupled-Tank Level Systems

**Cite:** `\cite{wkoodtalang2026real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Siemens S7-1200 PLC with SM1234 analog I/O module

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: ANN runs inside the PLC alongside PI level control

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python and TensorFlow (offline training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Small ANN (two hidden layers of 4 neurons) predicting tank level; fault via prediction-error threshold

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Very compact network to fit PLC memory and scan cycle

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Deterministic fault detection inside the controller without extra edge hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
PLC memory and scan-cycle limits

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Model trained only on normal operating data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Prediction R² (0.987), detection behaviour in real time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Tank levels, reference and pump control signal

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Coupled-tank liquid-level process (Quanser)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (real coupled-tank system)

**SPQ14 - Was data transformation applied?**  
Yes: input normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault detection (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
AI running directly inside industrial PLCs

## S01151 — Low-Cost Embedded System for Acoustic Fault Detection

**Cite:** `\cite{savu2026low}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi Pico (RP2040, 133 MHz, 264 kB SRAM) with low-power microphone and OLED display

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: preprocessing and classification on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, Librosa, TensorFlow/Keras, scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
XGBoost (selected) plus RF, Isolation Forest and autoencoder-encoded features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact features; optional autoencoder compression

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
No cloud dependency; lower latency and better privacy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Trade-off between accuracy, compute and energy on tiny MCUs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Domain shift between recordings (as in MIMII DUE)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, AUC, F1, latency, memory, energy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial fans

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public MIMII (fan) plus own recordings

**SPQ14 - Was data transformation applied?**  
Yes: noise reduction, normalization, MFCC and spectral features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
End-to-end acoustic models on embedded devices

## S01152 — Edge-Server Collaborative System for Real-Time and In-Depth Damage Detection of Wind Turbine Blades using Acoustic Signals

**Cite:** `\cite{zhu2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 5 running the first-stage screening model (computational cost measured on it); custom recording device with MEMS microphone arrays on the tower; server for the second-stage detection

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–server: edge screens audio in real time; suspicious segments sent to the server for detailed detection

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight attention CNN (edge) + DINO/EAT time–frequency sound event detection (server)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Small ACNN models (real-time factor well below 1)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less storage and network load than streaming continuous audio

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Transformer models too heavy for edge devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Domain shift between microphones and recording sites

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
AUC, AP50, memory and real-time factor

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound (acoustic)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Wind turbine blades (cracks and holes)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (in-domain and out-of-domain recordings)

**SPQ14 - Was data transformation applied?**  
Yes: beamforming (MVDR) and spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (damage detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Severity estimation from detected sound events

## S01164 — A CPU–NPU Heterogeneous Edge Fault Diagnosis Framework for Industrial Sensor Data

**Cite:** `\cite{xu2026cpunpu}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Rockchip RK3588 edge device (CPU + NPU)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CPU handles data and buffering; NPU runs the models

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
ONNX, RKNN Runtime, SQLite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN, RNN and TCN fault classifiers

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
FP16 on NPU and INT8 post-training quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids cloud communication overhead and privacy issues

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Model conversion and consistency checks for NPU deployment; data access dominates latency

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, macro-F1, prediction consistency, latency, throughput, speedup

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and MFPT

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows and micro-batching

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Heterogeneous CPU–NPU edge pipelines

## S01165 — Robust Online Identification of Multimode Current Sensor Faults in PMSM Drives Based on Lightweight Noise-Enhanced 2DCNN

**Cite:** `\cite{zhou2026robust}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX (TensorRT; with dSPACE MicroLabBox controlling the drive)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: identification runs on the Jetson connected by serial link to the drive controller

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Noise-enhanced 2D CNN (NE-2DCNN) on fused electromechanical feature maps

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorRT layer fusion and quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online identification with end-to-end latency under 10 ms

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise and aging of current sensors

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Low SNR conditions require noise-aware labels

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Identification accuracy across SNR, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Phase currents and other electromechanical signals

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM drive (current sensor faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental PMSM platform)

**SPQ14 - Was data transformation applied?**  
Yes: Gaussian noise injection and multichannel feature maps

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (sensor faults)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Noise-robust fast diagnosis in motor drives

## S01169 — Design Space Exploration of Convolutional Neural Network Accelerators for Predictive Maintenance

**Cite:** `\cite{rokohl2026design}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq-7020 FPGA (FINN), Google Coral Edge TPU and NVIDIA GPU; CGRA simulated

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: CNN inference on each accelerator

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
FINN, ONNX, TensorFlow Lite, Edge TPU compiler, TensorRT, Keras

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN variants for milling fault classification

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 post-training quantization (TPU/FPGA), FP16 (GPU)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-latency on-premise inference instead of cloud

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
TPU 8 MB memory limit; FINN single-channel bottleneck

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Air-cut segments had to be removed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, latency, Pareto efficiency score

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound and vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Milling machine

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary dataset from prior milling study (Suawa et al.)

**SPQ14 - Was data transformation applied?**  
Yes: segmentation and energy-based air-cut removal

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault classification)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Comparing accelerator architectures, including CGRAs

## S01173 — VARADE++: An Edge-Friendly Framework for Real-Time Anomaly Detection in Production Plants

**Cite:** `\cite{mascolini2026varade}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 5 and NVIDIA Jetson boards

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: anomaly detection runs on the devices near the robots

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python 3.10, PyTorch 2.0.1

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
VARADE++: variational autoregressive model with attentionless transformer

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Light autoregressive backbone with small context window

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Avoids GB/s data streams to the cloud; low latency

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Trade-off between accuracy, speed and computation

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Flaws in popular public anomaly datasets

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy, model size, memory, energy, inference speed

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Robot joint and process sensor streams

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial robots in a pilot production line

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (released publicly with the paper)

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge-optimized anomaly detection for smart robotics

## S01174 — An energy-efficient spiking neural network accelerator on FPGA for real-time health monitoring of rotating machinery

**Cite:** `\cite{zhu2026energy}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq-7020 FPGA

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: SNN accelerator on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Verilog, Vivado 2023.2, PyTorch (training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Spiking neural network trained with STDP + BPTT hybrid learning

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
4–12-bit weight quantization; event-driven computation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
175 mW power and low latency versus CPU/GPU

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited on-chip resources of FPGAs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Data quality issues; varying conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, F1, power, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public JNU plus own BUCEA bearing dataset

**SPQ14 - Was data transformation applied?**  
Yes: spike encoding

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (health monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Signal recovery and data quality assessment

## S01176 — Edge Deployment of Cross-Sensor Bearing Fault Diagnosis: Accuracy–Cost Trade-Offs in Signal Representation

**Cite:** `\cite{knap2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano (JetPack 6.1, CUDA 12.6, TensorRT 10.4); training on a workstation (Intel i9-11900K, RTX 3080)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: ONNX/TensorRT pipeline on the Jetson

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, ONNX, TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN on raw signals, FFT-frontend model and STFT + 2D CNN

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
FP16 and INT8 precision modes

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Sub-millisecond inference for raw models

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Spectral operators not supported by TensorRT; cross-sensor domain shift

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Domain shift between drive-end and fan-end sensors

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Balanced accuracy, macro-F1, preprocessing and inference time, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: FFT and STFT log-spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Integrating spectral transforms into edge inference pipelines

## S01177 — Assembly-Accelerated Sub-Byte Inference on Edge AI Device: GA Feature Selection with Integer Precision Sweep for Agricultural Machinery Diagnostics

**Cite:** `\cite{sewioo2026assembly}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3 (Xtensa LX7)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classification on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
ONNX

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Genetic-algorithm-evolved MLP on 28 diagnostic features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT1/2/4/8 quantization with assembly SIMD kernels

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
32 µs inference (INT8) at low cost versus €5–20k monitoring points

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
No hardware bit-count instruction limits sub-INT4 gains

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
New, unpublished dataset

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (93.1%), latency, flash and SRAM

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (5 channels)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Agricultural machinery (rotary hay tedder)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (P12 dataset)

**SPQ14 - Was data transformation applied?**  
Yes: normalization and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Quantization-aware training and energy measurement

## S01189 — KD-MsGNet: A Port Gantry Crane Fault Diagnosis Network Based on Improved Domain Discrepancy-Guided Contrastive Learning and Label-Free Distillation

**Cite:** `\cite{yang2026kd}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 5, NVIDIA Jetson Nano, Orange Pi 5 (NPU) and Orange Pi Zero 3

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: distilled student model runs on the boards for online diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Teacher: MsBiGRU with domain-discrepancy weighted contrastive learning; student: KD-MsGNet

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Label-free multi-objective knowledge distillation (127.78k parameters, 0.54 MB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time inference (12–38 ms) on low-cost boards

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Domain shift across conditions, class imbalance and weak edge compute

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Label-free distillation adapts to unlabeled new conditions

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Healthy samples dominate; new conditions arrive without labels

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, size, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Three-phase stator current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Port gantry crane drive motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Real experimental datasets (UFES and USP motor platforms)

**SPQ14 - Was data transformation applied?**  
Yes: segmentation and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Validation on real port data and uncertainty-aware distillation

## S01211 — Proposal and Implementation of an Industrial Equipment Anomaly Detection Method on Edge Devices Using Gradient Boosting Decision Trees

**Cite:** `\cite{fukuda2026proposal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Adafruit Metro M4 (Cortex-M4F), ESP32-WROOM-32 and M5StampC3 (ESP32-C3)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classification on each microcontroller

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
LightGBM, ESP-IDF/FreeRTOS

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Gradient boosting decision trees (LightGBM) on FFT features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Down-sampling (e.g., 500 Hz) and lightweight tree model

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Maintenance support for SMEs without server infrastructure

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Strict MCU memory, program size and inference time limits

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only benchmark data; real equipment data still needed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, memory, program size, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU (down-sampled)

**SPQ14 - Was data transformation applied?**  
Yes: Hann window, FFT log-amplitude spectrum

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Full sensing-to-inference pipelines on low-cost MCUs

## S01216 — REAL-TIME FAULT CLASSIFICATION OF THREE-PHASE INDUCTION MOTOR USING MULTI-SENSOR MONITORING AND MACHINE LEARNING

**Cite:** `\cite{shukla2026real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B with ADS1115 ADCs, SCT013 current, ADXL335 vibration, DS18B20 temperature and ZMPT101B voltage sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: Random Forest classification on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python on Raspberry Pi (Thonny IDE); ML library not reported

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Random Forest (also ANN, k-NN and others)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low cost and real time (50 ms detection, ~2.76 W)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Tested on a single motor make

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Naturally imbalanced dataset

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, ROC-AUC, detection time, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Current, vibration, temperature and voltage

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Three-phase induction motor (3 HP)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (Crompton Greaves motor, 10 conditions)

**SPQ14 - Was data transformation applied?**  
Yes: feature extraction from sensor signals

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Testing across different motor makes

## S01217 — FPGA-Based Quantized 1D-CNN for Real-Time Mechanical Unbalance Classification in Rotating Machinery

**Cite:** `\cite{silvajuarez2026fpga}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Digilent Nexys A7-100T (Xilinx Artix-7 FPGA) with ADXL345 accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition and quantized CNN inference on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Speed-conditioned 1D CNN

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization and memory-aware design

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Deterministic latency (~102 ms) at low cost

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Speed-dependent normalization; small dataset

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only 192 records; leakage-aware validation needed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, macro-F1, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Tri-axial vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating disc test bench (mechanical unbalance)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (192 physical records)

**SPQ14 - Was data transformation applied?**  
Yes: normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (unbalance classification)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Single embedded pipeline with power evaluation

## S01218 — EWC-Enhanced Incremental LightGBM Real-Time Fault Early Warning Framework for Industrial Edge Streaming Data

**Cite:** `\cite{zheng2026ewc}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Edge device with 4-core ARM CPU and 2 GB RAM (no GPU)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: incremental training and inference at the edge

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
LightGBM

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Incremental LightGBM with Elastic Weight Consolidation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Updates only leaf parameters in sliding windows (no global retraining)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
35 ms latency with stable accuracy under drift

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Distribution drift and catastrophic forgetting on limited edge hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Sliding-window incremental learning with EWC to keep old knowledge

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Non-stationary streaming data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1, accuracy, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and gearboxes

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and PHM datasets

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows and feature engineering

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (fault early warning)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive EWC and multi-modal fusion

## S01220 — Physical-Knowledge-Embedding Autoencoder for Equipment Interpretable End–Edge Collaborative Compressed Sensing

**Cite:** `\cite{wu2026physical}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano (end node, encoder) and NVIDIA Jetson Orin NX (edge node, decoder and state identification), linked by Wi-Fi

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
End–edge collaboration: encoder compresses signals on the end device; decoder reconstructs and identifies state at the edge

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Physical-knowledge-embedding autoencoder (PKEAE) with spectral feature kernels and state-specific decoder

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Undercomplete autoencoder compression of the signal

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less wireless bandwidth; compression in 44.8 ms and recognition in 12.7 ms

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High-rate vibration overloads wireless links; packet loss distorts signals

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (lightweight fine-tuning for speed changes planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise and blurred features at low speed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.59%), denoising–reconstruction ratio, GPU memory, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery gearbox/bearings (CQU test bench)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (CQU test bench)

**SPQ14 - Was data transformation applied?**  
Yes: time- and frequency-domain feature fusion

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
End–edge fine-tuning under changing speeds

## S01221 — Secure Edge-AI Sensing on an FPGA SoC: Lightweight ASCON Authentication of Model Updates and Interface-Bound Inference for Bearing-Fault Detection

**Cite:** `\cite{smaali2026secure}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3, ARM Cortex-A53 and a custom accelerator on Xilinx Zynq UltraScale+ (Kria KV260)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: same classifier runs on the sensing node; secure model updates verified in hardware

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
VHDL, Python, Arduino, PYNQ

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Small fixed-point (Q4.12) MLP on 11 features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Q4.12 fixed-point quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Inference in 0.36 µs of fabric time (3.59 µs with native C driver)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Host software stack dominates latency; secure field updates

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Models must be retrained and securely updated with the node's own data

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Leakage between overlapping windows inflates CWRU accuracies

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.37%), latency, update cost, bit-exactness

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and Paderborn

**SPQ14 - Was data transformation applied?**  
Yes: time-domain and envelope features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Secure, authenticated model updates on sensing nodes

## S01223 — DirectHF-DA integrates a lightweight network and multi-resolution STFT-RGB for edge-deployable cross-domain bearing fault diagnosis

**Cite:** `\cite{li2026directhf}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano Super

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: model runs locally on the Jetson without cloud

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Not reported (FP32 inference, no TensorRT)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
DirectHF-Net with domain adaptation on multi-resolution STFT-RGB input

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolutions and residual refinement (1.62M parameters)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time inference (16.5 ms) without cloud dependence

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Domain shift and heavy deep models on edge devices

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Domain adaptation to new operating conditions

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Distribution shifts across working conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.70%), parameters, FLOPs, size, latency, FPS

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and HUST

**SPQ14 - Was data transformation applied?**  
Yes: multi-resolution STFT spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Compound faults and variable-speed field validation

## S01225 — TinyML-Enabled Real-Time Condition Monitoring and Multi-Stage Latency Analysis Over LoRaWAN

**Cite:** `\cite{brigadoi2026tinyml}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Nano 33 BLE Sense (Cortex-M4F) with Grove Wio-E5 LoRaWAN module

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge-to-cloud: anomaly detection on the MCU; scores sent via LoRaWAN

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Edge Impulse

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Unsupervised K-Means (k = 1) anomaly scoring

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Simple mean/RMS window features

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
8.4 ms execution; low bandwidth and adaptive transmission (60 s → 9 s on fault)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Bandwidth, network jitter and LoRaWAN duty-cycle limits

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Anomaly score separation, execution time, end-to-end delay

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, sound and temperature

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial cooling fan (120 mm testbed)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (controlled testbed)

**SPQ14 - Was data transformation applied?**  
Yes: normalization, mean and RMS features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Robustness to RF interference and external vibration

## S01231 — IoT-Driven Predictive Maintenance System for Industrial Equipment

**Cite:** `\cite{aziz2026iot}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 with MPU6050, INA219 and DS18B20 sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: ANN inference on the ESP32

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow/Keras (Google Colab), TensorFlow Lite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compact ANN (6-12-6-3, under 1,000 parameters)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TFLite conversion (32 KB tensor arena) and six statistical features

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
No cloud latency, cost or connectivity dependence

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Low-cost sensors less sensitive than industrial ones

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (on-device drift detection and retraining planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Lab-scale data only

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (97.27%), macro-F1, ROC-AUC, robustness tests

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, current, power and temperature

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Motor-driven conveyor prototype

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (3,300 samples)

**SPQ14 - Was data transformation applied?**  
Yes: high-pass filtering and sliding-window statistics

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
On-device drift detection and retraining

## S01242 — Resource-Aware Compact Anomaly Detection for Bearing Condition Monitoring: A Family-Level Pareto Study With Lightweight TCN Forecasting

**Cite:** `\cite{andrianov2026resource}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H755 (Cortex-M7 at 400 MHz) on a NUCLEO-H755ZI-Q board, deployed with ST Edge AI Core and timed with the cycle counter; x86 CPU (Intel Core i7-12700H) for the main sweep

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: compact anomaly detectors run on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, ST Edge AI Core

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
PCA, MLP, CNN, TCN, GRU and Transformer (TCN reconstruction best)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Post-training INT8 quantization; lightweight TCN forecasting head

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Compact models (<1 MiB) with millisecond latency

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Joint trade-off of detection quality, memory and latency; PTQ can lower ROC-AUC

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Feature engineering choices and condition shifts

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
ROC-AUC, model size, latency (162–646 ms on MCU)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor current (2 phases) and vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: Paderborn University (and CWRU)

**SPQ14 - Was data transformation applied?**  
Yes: wavelet denoising and 27 time/spectral/wavelet features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Quantization-aware training and leave-one-condition-out evaluation

## S01247 — Induction motor fault diagnosis using industrial wireless sensor networks and Dempster-Shafer classifier fusion

**Cite:** `\cite{hou2011induction}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Jennic JN5139 wireless sensor nodes

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Partially local: neural network diagnosis on nodes; Dempster–Shafer fusion on the coordinator

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
LabVIEW 10.0

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural network classifiers with Dempster–Shafer fusion

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less transmitted data and node energy (22.3 mJ vs 33.7 mJ)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Resource limits of wireless nodes vs industrial requirements

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Diagnosis accuracy, energy consumption, payload

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor (loose feet, mass imbalance)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab motor)

**SPQ14 - Was data transformation applied?**  
Yes: on-node feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Industrial wireless sensor networks with on-sensor AI

## S01290 — ADEPOS: A Novel Approximate Computing Framework for Anomaly Detection Systems and its Implementation in 65-nm CMOS

**Cite:** `\cite{bose2019adepos}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Custom 65-nm ASIC neural chip with MSP430 microcontroller

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: anomaly detection on the sensor node

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Online sequential/OPIUM extreme learning machines as one-class classifiers (ADEPOS)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Approximate computing: low precision and small network until anomalies appear; dynamic voltage and network scaling

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Large energy savings at the sensor node

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Battery limits and lack of failure data

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Online learning (OSELM/OPIUM) on the node

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Insufficient failure data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection accuracy, energy consumption, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: NASA IMS bearing dataset

**SPQ14 - Was data transformation applied?**  
Yes: time/frequency statistical features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive approximate computing for ultra-low-power sensors

## S01301 — Edge-Computing-Enabled Unmanned Module Defect Detection and Diagnosis System for Large-Scale Photovoltaic Plants

**Cite:** `\cite{li2020edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
DJI Manifold onboard computer (NVIDIA Tegra) on a UAV

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with database: detection on the drone; only unknown defects offloaded to update the database

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 1.2, Python 2.7

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Pretrained DCNN with transfer learning plus deep embedded restricted clustering

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Model size reduced (403,670 → 4,435 kB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection (~53 ms) on board

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
New, unlabeled defects with few samples

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Database update and retraining with newly found defects

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few samples of new defects (augmentation used)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (≥95%), mAP (98.4%), detection time, model size

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Images

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Photovoltaic modules

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (PV plant images)

**SPQ14 - Was data transformation applied?**  
Yes: image augmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (defect detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Automatic inspection with UAVs and edge computing

## S01311 — A tool wear monitoring and prediction system based on multiscale deep learning models and fog computing

**Cite:** `\cite{qiao2020tool}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Fog node: industrial computer with Intel Celeron CPU

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fog with offloading: models run on fog nodes near the machine; cloud for storage and retraining

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
LabVIEW, Python

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multiscale CNN-LSTM (MCLSTM) for wear monitoring and BiLSTM for wear prediction

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Task offloading strategy to minimize latency

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low response latency with high accuracy versus local or cloud systems

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Local devices are too weak and cloud is too slow

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Models are retrained when new samples are stored

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Monitoring and prediction accuracy, response time, network latency (6.91 ms per sample)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and spindle motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC milling cutting tools

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (machining experiments)

**SPQ14 - Was data transformation applied?**  
NA (end-to-end deep models)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool wear monitoring and prediction)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fog computing for intelligent manufacturing

## S01316 — MBNN: A Multi-Branch Neural Network Capable of Utilizing Industrial Sample Unbalance for Fast Inference

**Cite:** `\cite{wang2020mbnn}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano and Raspberry Pi 3B+

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: multi-branch network runs on edge devices (suited to cloud–edge)

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multi-Branch Neural Network (MBNN) with branches of different complexity

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Early-exit design: simple branches handle easy normal samples

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Faster inference and lower energy for real-time diagnosis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complex models cause high delay and energy

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Category imbalance in number and difficulty

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy and inference time per category

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Motor bearings and two-stage gearbox

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus a gearbox dataset

**SPQ14 - Was data transformation applied?**  
Yes: sliding-window sampling (2,000 points)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Parallel GPU computing for multi-branch networks

## S01337 — Machine learning and multiresolution decomposition for embedded applications to detect short-circuit in induction motors

**Cite:** `\cite{guerreirocarvalhocunha2021machine}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F407 MCU (168 MHz, 1 MB flash, 192 KB RAM)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: signal processing, DWT features and SVM on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SVM (also OPF, MLP and KNN compared)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Efficient feature sets for MCU limits

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Embedded short-circuit detection with 100% true-negative rate

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Signal acquisition and preprocessing for common MCU ADCs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.59% for 7 classes), execution time, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motors (stator short circuits)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary test bench (made publicly available)

**SPQ14 - Was data transformation applied?**  
Yes: discrete wavelet transform multiresolution features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Embedded detection of incipient electrical faults

## S01341 — A FPGA Deployment System Based on Convolutional Neural Network for Rolling Bearing Diagnosis

**Cite:** `\cite{tan2021fpga}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA SoC (ARM + programmable logic)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN on the FPGA; results to a serial window

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Convolutional neural network

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, low-power prediction compared with CPU/GPU

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Factories rarely plan for deploying diagnosis algorithms

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, confusion matrix, prediction time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: signal-to-image formatting

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Applying FPGA deployment to real machine-tool data

## S01356 — A Fast and Energy-Saving Neural Network Inference Method for Fault Diagnosis of Industrial Equipment Based on Edge-End Collaboration

**Cite:** `\cite{wang2021fast}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 (end device) and x86 edge server (Xeon Silver 4214)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge–end collaborative: simple branches run on the end device; hard samples uploaded to the edge server

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multi-branch neural network (MBNN) split across devices

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Distributing branches by complexity

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Faster inference and less edge network traffic

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Intermediate data amplification in split DNNs

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, inference time, network traffic

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and gearboxes

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public bearing and gearbox datasets

**SPQ14 - Was data transformation applied?**  
Yes: sliding-window sampling

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Distributed inference across edge and end devices

## S01387 — On-Device Intelligence for Malfunction Detection of Water Pump Equipment in Agricultural Premises: Feasibility and Experimentation

**Cite:** `\cite{loukatos2023device}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Arduino Nano 33 BLE Sense with LoRa radio

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: neural network runs on the MCU; alerts sent by radio

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Edge Impulse, Python

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural network classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization via Edge Impulse

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
In-situ alerts with low power and less network traffic

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Memory limits restrict sampling rate and duration

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
More training variants needed to improve accuracy

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (~93%)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and sound

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Agricultural water pumps

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (pump recordings)

**SPQ14 - Was data transformation applied?**  
Yes: windowing (2 s) and spectral features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (malfunction detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-cost on-device intelligence for field equipment

## S01388 — Fault Detection in Rotating Machinery Based on Sound Signal Using Edge Machine Learning

**Cite:** `\cite{shubita2023fault}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F407VG MCU (Cortex-M4 with DSP) and MP45DT02 MEMS microphone

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with IoT: features and classification on the MCU; results sent over IoT link

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (development)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Fine decision tree (best of several ML models)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Features computed on the device to match training

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, low-latency diagnosis on a cheap smart sensor

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Mismatch between MATLAB and embedded feature extraction

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small dataset (5-fold CV)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.1%)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound (acoustic emission, 1–5 kHz)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating parts of a power drill (bearing, fan, gear)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary

**SPQ14 - Was data transformation applied?**  
Yes: time- and frequency-domain features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Acoustic edge ML for rotating machines

## S01390 — A physics-informed feature weighting method for bearing fault diagnostics

**Cite:** `\cite{lu2023physics}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Commercial wireless sensor node with Microchip ATSAMG55 MCU (512 KB program, 176 KB data memory)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with server: diagnosis on the node; features and results sent to a server

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Physics-informed CNN (PICNN) with envelope-order-spectrum feature weighting

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact model (17,388 parameters, ~70 KB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less bandwidth and power than sending raw data

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Distribution differences between lab training and field data

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Training data are clean lab data while field data are noisy and vary in speed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, memory use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (including agricultural machine)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary ISU-MSF and agricultural machine datasets plus public CWRU

**SPQ14 - Was data transformation applied?**  
Yes: envelope order spectrum

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Efficient diagnostics in realistic industrial settings

## S01392 — Iterative-AMC: a novel model compression and structure optimization method in mechanical system safety monitoring

**Cite:** `\cite{ji2023iterative}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
TUL PYNQ-Z2 board (Xilinx ZYNQ-7020)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: compressed CNN deployed on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, Vitis HLS 2022.1, Vivado 2022.1

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN compressed by iterative automatic machine compression (reinforcement-learning pruning)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Automatic kernel pruning with fine-tuning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Embedded diagnosis (27.96 ms per calculation)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Large redundant networks are hard to deploy on embedded platforms

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, compression ratio, calculation time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus own test bench

**SPQ14 - Was data transformation applied?**  
Yes: segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Layer-dimension pruning

## S01395 — Boosted Convolutional Neural Network Algorithm for the Classification of the Bearing Fault form 1-D Raw Sensor Data

**Cite:** `\cite{knap2023boosted}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classification on the Raspberry Pi in real time

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Modified neural direct classifier on raw accelerometer data (vs MobileNet-v2 spectrogram model and MLP)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
No time–frequency conversion; raw vector input

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time inference (89 ms vs 153 ms for image model)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Image-based methods need costly preprocessing

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Transfer learning used for the image baseline

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Training/validation accuracy and loss, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Wind turbine bearings (bearing shaft test rig)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (test rig data)

**SPQ14 - Was data transformation applied?**  
No (raw signal input)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Less intrusive predictive maintenance for wind turbines

## S01398 — Network lightweight method based on knowledge distillation is applied to RV reducer fault diagnosis

**Cite:** `\cite{he2023network}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ADLINK embedded platform (Intel Atom x7)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: lightweight student model runs on the embedded platform

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, Python 3.8

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Knowledge distillation from improved MobileNet-V3 teacher to simplified CNN student

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation (16.11 MB → 0.07 MB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, portable diagnosis on low-power hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Growing model size vs limited embedded resources

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameter memory, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
RV reducer of industrial robots

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (RV reducer test bench)

**SPQ14 - Was data transformation applied?**  
Yes: STFT spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Lightweight diagnosis for industrial robot components

## S01407 — EdgeCog: A Real-Time Bearing Fault Diagnosis System Based on Lightweight Edge Computing

**Cite:** `\cite{fu2023edgecog}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F407VET6 MCU (Cortex-M4, 192 kB RAM, 512 kB ROM) on the EdgeCog board with LoRa

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN runs on the microcontroller

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.2/2.9, Python 3.6

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN with time–frequency attention module (TFAM1DCNN)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Energy-entropy-based distillation and quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time inference with very low memory and power

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
MCU cannot update weights remotely; fewer resources than Pi/Jetson

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (97.2%), model size, inference time, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Own experimental platform plus public CWRU and Ottawa datasets

**SPQ14 - Was data transformation applied?**  
Yes: envelope spectrum

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Interpretable lightweight models on MCUs

## S01418 — Compressed Channel-Based Edge Computing for Online Motor Fault Diagnosis With Privacy Protection

**Cite:** `\cite{lu2023compressed}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Several STM32F407 MCUs (one per signal channel plus one for fusion)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Distributed edge: model split across MCUs; compressed features sent to a fusion MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras 2.6, X-CUBE-AI

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Compressed channel attention neural network (CCANN) with stacked autoencoders

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Feature compression and model splitting across nodes

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less inference time, communication load and privacy risk

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Single-processor edge nodes need large resources

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise robustness tested

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, inference time, compression rate, communication load

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and three-phase current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
BLDC motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (BLDCM test rig)

**SPQ14 - Was data transformation applied?**  
No (raw signals with batch normalization)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Distributed compressed inference on MCUs

## S01422 — Hardware-Resource-Constrained Neural Architecture Search for Edge-Side Fault Diagnosis of Wind-Turbine Gearboxes

**Cite:** `\cite{wu2023hardware}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: automatically designed models run on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.9.1

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Hardware-resource-constrained neural architecture search (HRC-NAS) with Q-learning

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Resource-aware NAS plus knowledge distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
3.6–8.7 ms latency, 3–6× faster than MobileNet-v2/ShuffleNet

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Manual lightweight design ignores hardware capacity

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Limited samples and mixed faults not addressed

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Wind turbine gearboxes

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
DDS testbed plus measured wind-farm gearbox data

**SPQ14 - Was data transformation applied?**  
Yes: order spectrum

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Faster, more efficient NAS for edge diagnosis

## S01430 — A Multiplier-Free Convolution Neural Network Hardware Accelerator for Real-Time Bearing Condition Detection of CNC Machinery

**Cite:** `\cite{liang2023multiplier}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Virtex-7 FPGA (VC707 board)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: multiplier-free CNN accelerator on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow (training), MATLAB, Vivado

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight CNN (8.69k parameters)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Incremental network quantization (power-of-two weights, shifts instead of multiplies) and fixed-point; 63.49% memory saving

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection at 48k samples/s with 342 mW

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Memory access and multipliers drive power and area

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (95.12%), memory, power, throughput, resources

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (CNC machines)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-power ASIC-ready accelerators

## S01431 — Hardware Accelerators for a Convolutional Neural Network in Condition Monitoring of CNC Machines

**Cite:** `\cite{hoyer2023hardware}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Digilent NexysVideo FPGA (Artix-7) with RISC-V microcontroller (AIRISC) and CNN coprocessor; ADXL1002 sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: CNN accelerator next to the RISC-V core

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
QKeras, keras2c, High-Level Synthesis

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN regression of tool wear on STFT spectra

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Pruning and 16-bit fixed-point quantization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Inference runtime cut by over 99% vs software; real-time wear tracking

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Hardware resource use (57.4% LUTs)

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Training data limited to specific conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
RMSE (4.27 µm), runtime, LUT use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
CNC milling tools (tool wear)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (CNC machine measurements)

**SPQ14 - Was data transformation applied?**  
Yes: STFT spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool wear)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Hardware accelerators for predictive maintenance on RISC-V

## S01434 — One-Dimensional Binary Convolutional Neural Network Accelerator Design for Bearing Fault Diagnosis

**Cite:** `\cite{syu2023one}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx PYNQ-Z1 FPGA

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: binary CNN accelerator on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.10, Vitis HLS, Vivado

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D binary convolutional neural network trained with knowledge distillation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Binarization (no batch norm), XNOR-bitcount, 0% DSP use

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low power and fast inference vs GPUs/TPUs

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Batch norm breaks pure binary hardware advantages

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Industrial noise and disturbances

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, latency, resource use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU

**SPQ14 - Was data transformation applied?**  
Yes: segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Extreme quantization for low-end hardware

## S01443 — Signal processing collaborated with deep learning: An interpretable FIRNet for industrial intelligent diagnosis

**Cite:** `\cite{rui2024signal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32F429 MCU with AD7606 ADC (edge intelligent diagnosis system)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: pruned model diagnoses gears online on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.11

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
FIRNet: interpretable CNN with learnable FIR filter layer (Hn-FIRNet)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Model pruning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online diagnosis with interpretable, robust filters

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Poor interpretability and robustness of deep models

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, robustness to noise

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gears (two-stage gearbox) and bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Self-made gearbox testbed plus public SEU and other datasets

**SPQ14 - Was data transformation applied?**  
Yes: FIR filtering layer (multiscale mode features)

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Combining signal processing with deep learning

## S01461 — Low-Cost Microcontroller-Based System for Condition Monitoring of Permanent-Magnet Synchronous Motor Stator Windings

**Cite:** `\cite{pietrzak2024low}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STMicroelectronics NUCLEO-H7A3ZI-Q (Cortex-M7, 280 MHz) with LEM LESR 6-NP current transducers

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition, FFT and KNN on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
STM32CubeIDE (C)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
K-nearest neighbors on FFT current features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost system without industrial PCs or software licenses

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Expensive conventional diagnostic setups

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small balanced dataset

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Diagnosis accuracy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator phase currents

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM (stator winding inter-turn faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (Lenze PMSM test bench)

**SPQ14 - Was data transformation applied?**  
Yes: FFT

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More ML methods on low-cost MCU systems

## S01488 — Online Data-Driven Diagnosis for Common Electrical and Sensor Faults in Dual Three-Phase PMSM Drives

**Cite:** `\cite{kong2025online}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Texas Instruments DSP TMS320F28335

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: classifier runs online in the drive's DSP

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Classifier with 24 decision functions and a one-vote veto rule

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Dimensionality reduction to half-cycle current averages

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low complexity that fits mainstream industrial microcontrollers

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Robust inputs; avoiding misdiagnosis among 24 fault modes

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, diagnosis time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Phase currents

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Dual three-phase PMSM drive (open-phase, open-switch, sensor faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental drive)

**SPQ14 - Was data transformation applied?**  
Yes: half-cycle average features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More fault and motor types

## S01505 — Real time wire rope detection method based on Rockchip RK3588

**Cite:** `\cite{qian2025real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Rockchip RK3588 (6 TOPS NPU)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: detection on the RK3588 AI terminal

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, ONNX, RKNN toolkit, Docker

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Mini-YOLO (YOLOv8 with MobileNetV3, coordinate attention and Inner-IoU loss)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight backbone, quantization and thread pooling on the NPU

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection (18.5 ms per image) without costly GPU servers

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Server-based computation is costly; locating defects in real time

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision, recall, mAP@0.5, FLOPs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Images (and electromagnetic signals in related tests)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Mine hoist wire ropes

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (2,832 annotated images)

**SPQ14 - Was data transformation applied?**  
Yes: image annotation and augmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (defect detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
NPU-based real-time inspection systems

## S01522 — A Lightweight Transformer With Strong Robustness Application in Portable Bearing Fault Diagnosis

**Cite:** `\cite{fang2023lightweight}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Android smartphone (portable device; phone microphone for acquisition)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: model runs in a mobile app

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, ONNX, TensorFlow Lite, Android Studio

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
X-self-attention CNN (XACNN), a lightweight Transformer-style network

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Optimized self-attention (0.136M FLOPs, 7.66k parameters) and adjusted FFT preprocessing

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost, robust diagnosis on everyday devices

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise robustness and cost limits of Transformer models

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Environmental noise in field recordings

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Precision (99.999% with AVFFT vs 89.357% raw), FLOPs, parameters

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Sound/acoustic emission (phone microphone)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (bearing test rig)

**SPQ14 - Was data transformation applied?**  
Yes: FFT-based preprocessing (AVFFT) and rotation-cycle segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Turning Transformers into practical industrial tools

## S01524 — Online Open-Circuit Fault Diagnosis for ANPC Inverters Using Edge-Based Lightweight Two-Dimensional CNN

**Cite:** `\cite{yao2024online}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX (with dSPACE MicroLabBox controlling the inverter)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: Jetson receives signals by serial link and returns the diagnosis online

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
2D CNN on current/voltage feature maps with automatic hyperparameter tuning

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorRT compression and optimization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online diagnosis with faster response than offline methods

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
FPGA logic limits; most CNN diagnosis is offline

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, generalization, diagnosis time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Currents and voltages

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Three-level ANPC inverter (open-circuit faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental inverter)

**SPQ14 - Was data transformation applied?**  
Yes: feature maps from sensor signals

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
GPU-based edge diagnosis for power electronics

## S01531 — Efficient Bearing Fault Diagnosis for Edge Computing Using Grayscale Spectrograms and Hybrid Neural Model Compression

**Cite:** `\cite{nguyen2025efficient}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: compressed model runs on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (spectrograms), PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight CNN on STFT images of AE signals

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation, layer fusion and quantization-aware training

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Faster inference and smaller memory with little accuracy loss

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Heavy data processing and compute for embedded systems

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Many methods validated only on controlled datasets

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, model size, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic emission (250 kHz)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings (variable speed)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (AE testbed)

**SPQ14 - Was data transformation applied?**  
Yes: STFT spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Deployment on ultra-constrained microcontrollers

## S01533 — A Novel Portable Edge-Intelligent System for Cross-Individual Fault Diagnosis

**Cite:** `\cite{luo2026novel}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Portable diagnostic instrument with Rockchip RK3588 SoC

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: acquisition, inference and updates on the portable instrument; data sent over Ethernet if needed

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow 2.6

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Refined trigonometric activation representation Transformer (RTART) with multiscale region pruning

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Multiscale region pruning

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower transmission cost and real-time on-site diagnosis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Lack of systematic deployment schemes; individual device differences

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Portable algorithm updates on the instrument

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Benchmarks ignore differences between device individuals and compound faults

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, diagnosis time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery on production lines

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public datasets plus real production-line data

**SPQ14 - Was data transformation applied?**  
Yes: anti-aliasing Chebyshev filtering and buffering

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Multiple models and lightweight LLMs on portable instruments

## S01534 — TinyLSN: A Lightweight Network for Real-Time Marine Pipeline Leakage Detection in IoT Systems

**Cite:** `\cite{lu2026tinylsn}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H7B3I-DK microcontroller board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: leak localization on the MCU; only results transmitted

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, ONNX, STM32Cube.AI

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
TinyLSN with inverted residual blocks and multiscale dilated perception

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise convolutions and compact design (61.45k parameters)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection (3.4 ms) with small flash (267 KiB)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Large networks don't fit edge nodes; similar signals from adjacent valves

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (continuous learning planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Platform noise and adjacent-valve similarity

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (97.1–97.45%), precision, recall, F1, false-positive rate, latency, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic emission

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Offshore oil and gas pipelines (valve leaks)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Self-collected testbed with real platform noise plus public dataset

**SPQ14 - Was data transformation applied?**  
Yes: segmentation and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (structural health monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud–edge closed-loop model updates

## S01535 — LTFANet: A Lightweight Time–Frequency Attention Network for Multi-Fault Diagnosis of Motor Bearings on an Edge Platform

**Cite:** `\cite{chen2026ltfanet}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: diagnosis runs locally on the Jetson

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
LTFANet: lightweight time–frequency attention network with multiscale depthwise separable convolutions

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation, structured pruning and TensorRT FP16

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Latency down to 0.52–0.64 ms; no cloud latency, bandwidth or privacy issues

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
High compute and memory of conventional deep models

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Inconsistent severity labels across datasets

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, macro-F1, parameters, size, peak memory, latency, throughput

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public: CWRU and Paderborn

**SPQ14 - Was data transformation applied?**  
Yes: segmentation, normalization and spectral branch input

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Extending to RUL estimation and maintenance decisions

## S01536 — Real‐time condition monitoring on VSD‐fed induction motors through statistical analysis and synchronous speed observation

**Cite:** `\cite{cabalyepez2014realtime}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA-based standalone system-on-chip

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: statistical analysis, speed estimation and ANN on the SoC

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB Neural Network Toolbox (offline training)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Statistical features + synchronous speed observation + ANN classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Dedicated hardware design

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time classification much faster than PC software (vs 689 ms)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
VSD-fed motors complicate fault signatures

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy and processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Stator current and voltages

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
VSD-fed induction motors

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (WEG motor test bench)

**SPQ14 - Was data transformation applied?**  
Yes: statistical analysis of current signals

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Online multi-fault monitoring for VSD-fed motors

## S01542 — Fractal Dimension-Based Approach for Detection of Multiple Combined Faults on Induction Motors

**Cite:** `\cite{amezquitasanchez2016fractal}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
FPGA (Xilinx Spartan-3E XC3S1600E at 48 MHz) with a MEMS triaxial accelerometer (LIS3L02AS4) and a 12-bit ADC (ADS7841)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: fractal dimension and ANN classification run on the FPGA; training done offline in MATLAB and weights loaded into the hardware

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB Neural Network Toolbox for training; custom FPGA processing cores developed by the authors (no commercial IP cores)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Katz fractal dimension of 3-axis vibration as features + feed-forward neural network (3-50-20-4, log-sigmoid, Levenberg-Marquardt)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Hardware-friendly design: Mitchell base-2 logarithm, fixed sample size (4096 = 2^12) and parallel custom cores

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online, real-time and low-cost diagnosis (1.39 ms per diagnosis) without a PC or expert interpretation

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Detecting multiple combined faults whose signatures overlap; keeping the hardware simple and low-cost

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few real trials (20 per condition); training set enlarged with synthetic values drawn from the mean and standard deviation of real fractal dimension values

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification effectiveness per condition (95–100%); FPGA resource use (26.6% LUTs) and processing time (67,036 cycles, 1.39 ms)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (3-axis startup transient)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor (1 hp WEG) under mechanical load

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (lab test bench with induced broken rotor bar, outer-race bearing defect, unbalance and their combinations)

**SPQ14 - Was data transformation applied?**  
Yes: Katz fractal dimension computed for each vibration axis

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault detection and diagnosis supporting predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Reconfigurable FPGA cores reusable in other industrial applications; extending to other faults and operating conditions

## S01546 — Motor fault detection using Quaternion Signal Analysis on FPGA

**Cite:** `\cite{contrerashernandez2019motor}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Terasic DE2-115 board (Intel/Altera Cyclone IV FPGA)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: QSA features and decision tree on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB (comparison)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Quaternion signal analysis features + decision tree classifier

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Very small sample window (200 samples) and fixed-point design

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online analysis with µs-level latency and low resource use

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complex quaternion operations in hardware

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few test runs for bearing faults

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, latency, resource use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Tri-axial vibration and current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor (bearing fault, unbalanced pulley)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (WEG motor test bench)

**SPQ14 - Was data transformation applied?**  
Yes: quaternion rotation and statistical features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Portable FPGA systems with on-board training

## S01550 — Efficient Fault Diagnosis of Rolling Bearings Using Neural Network Architecture Search and Sharing Weights

**Cite:** `\cite{pham2021efficient}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 3B, Raspberry Pi 4 and NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: models deployed on embedded boards for continuous monitoring

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN found by efficient architecture search (channel distribution search) on CQT images

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Searching for fewer blocks and channels to cut latency

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low latency, energy savings and cheap equipment

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Balancing accuracy and latency at variable speeds

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (99.82%), inference latency, establishment time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Acoustic emission (250 kHz)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (AE bearing testbed)

**SPQ14 - Was data transformation applied?**  
Yes: Constant-Q transform spectrograms

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (monitoring and diagnosis)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Efficient NAS for embedded diagnosis

## S01555 — An Improved MobileNet Network with Wavelet Energy and Global Average Pooling for Rotating Machinery Fault Diagnosis

**Cite:** `\cite{zhu2022improved}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B (BCM2711 quad-core 1.5 GHz, 1 GB)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: lightweight model deployed on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch 1.7, Python 3.7

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D MobileNet with wavelet convolution and global average pooling

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolution and simplified structure

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
On-site diagnosis on low-resource embedded hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complex models normally need high-power servers

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Transfer learning cited as related approach

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Interpretability still lacking

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (>99%), parameters, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings and gearbox

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus QPZZ-II gearbox test bench

**SPQ14 - Was data transformation applied?**  
Yes: wavelet convolution layer

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More efficient and interpretable lightweight models

## S01589 — IoT-Based Adaptive Multiplication-Convolution Sparse Denoising for Equipment Edge Condition Evaluation

**Cite:** `\cite{wu2024iot}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
End node (MCU at 84 MHz with AD7606 ADC, MEMS accelerometer and Zigbee) plus AlxBoard edge board

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
End–edge: denoising and data reduction on the end node; reconstruction and evaluation on the edge board

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Adaptive multiplication-convolution sparse denoising network (AMCSD) with condition evaluation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Sparse filtering and transmission of only fault-related frequency components

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Less data transmitted and better signal quality at the edge

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noise and multiscale components; rigid models vs time-varying data

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Adaptive filters adjust to time-varying features

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise interference in end-side signals

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, denoising quality, data reduction, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public XJTU-SY plus own test bench

**SPQ14 - Was data transformation applied?**  
Yes: FFT, sparse denoising and data reduction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition evaluation)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive edge models for time-varying data

## S01592 — Voltage Injection-Based Fault Diagnosis for Power Devices with Multi-Module Neural Networks

**Cite:** `\cite{kim2024voltage}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32G431RBT6 DSP controlling a 600 V IGBT inverter

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: diagnosis runs in the inverter's controller before operation

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multi-module neural network (six modules) using injected voltage vectors

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Very small model (~4.4–4.7 kB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Fast diagnosis (168.84 µs) before the system starts

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Detecting single and compound open-circuit faults

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (100%), computation time, model size

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
DC-link current during voltage injection

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Inverter power switches (IGBT)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental inverter)

**SPQ14 - Was data transformation applied?**  
Yes: peak current extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (pre-drive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Embedded diagnosis in motor drive controllers

## S01610 — From Cloud to Edge: Black-Box Domain Adaptation for On-Device Machinery Fault Diagnosis via Noise-Robust Self-Supervised Learning

**Cite:** `\cite{zhu2024cloud}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B and NVIDIA Jetson Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud API + edge adaptation: source model in the cloud; target model adapted and run on the device

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Noise-robust self-supervised learning with refined distillation and certain-aware self-training

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lightweight backbones (e.g., ResNet-8)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
No raw data or model sharing, so better privacy and less delay

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noisy API predictions and domain shift

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
On-device adaptation with unlabeled target data

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
No labels in target domain

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, parameters, FLOPs, model size, latency, on-device training time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Gearbox

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Real gearbox dataset

**SPQ14 - Was data transformation applied?**  
Yes: FFT amplitude and z-score normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Black-box domain adaptation for on-device diagnosis

## S01623 — Fault Diagnosis for Electric Drives Using Averagely Pooled and Downsampled Data Fusion on Embedded Systems

**Cite:** `\cite{shim2024fault}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Texas Instruments DSP TMS320F28379S (motor controller)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: diagnosis inside the drive's DSP alongside motor control

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Neural network on fused, average-pooled controller data

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Average-pooling downsampling of raw data

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time diagnosis in 43.1 µs within the control period, no extra sensors

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
DSP memory and computation limits

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Model can be retrained to add new fault targets

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Large raw data volumes

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, F1, compression ratio, computation time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Phase currents and controller signals

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Electric drive (current sensor and power switch faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental drive)

**SPQ14 - Was data transformation applied?**  
Yes: average-pooling downsampling and data fusion

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Sensorless diagnosis embedded in motor controllers

## S01636 — A Fault Diagnosis Method for Variable Condition Equipment Based on Knowledge Transfer and Improved Residual Neural Networks

**Cite:** `\cite{xiao2025fault}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: lightweight student network runs on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Knowledge distillation from improved ResNet50 teacher to depthwise separable CNN student (DSCNN)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Knowledge distillation and depthwise separable convolutions

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time diagnosis on resource-limited hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
ResNet complexity too high for embedded platforms

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Transfer learning ideas for variable conditions

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Variable working conditions

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (96.14% after distillation), parameters, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Bearings and RV reducer gears

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (two test rigs)

**SPQ14 - Was data transformation applied?**  
Yes: STFT time–frequency maps

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Using intermediate-layer knowledge in distillation

## S01637 — Unsupervised Anomaly Detection of Reciprocating Compressors using Auto-Encoder

**Cite:** `\cite{kim2024unsupervised}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32G431RBT6 DSP (compressor drive controller)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: anomaly detection runs in the compressor drive DSP

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Autoencoder anomaly detection trained on normal data

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Tiny model (421 parameters each side, 6.91 kB total)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Detection without extra sensors in 51.68 µs

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Faulty data are hard to obtain

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Only normal data available for training

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Detection performance, computation time, memory

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Torque harmonics estimated from drive signals

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Reciprocating compressors in refrigerators

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (compressor system)

**SPQ14 - Was data transformation applied?**  
Yes: heterodyning to extract torque harmonics

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Sensorless anomaly detection in drives

## S01643 — PMSM fault detection using unsupervised learning methods based on conditional convolution autoencoder

**Cite:** `\cite{kozovsky2024pmsm}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Infineon AURIX TC397 microcontroller

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: autoencoder runs on the drive MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Conditional convolutional autoencoder (vs classic convolutional autoencoder)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Network sized for the MCU

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Detection inside the powertrain controller (~282 µs per inference)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Conditional convolution not natively supported by TensorFlow

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Fault sensitivity, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor voltages and currents

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM (inter-turn short circuit)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (15 min of motor data at 10 kHz)

**SPQ14 - Was data transformation applied?**  
Yes: random data segments

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fail-operational powertrain monitoring

## S01645 — Detection of Short-Circuit Faults in Induction Motor Winding Turns Using a Neural Network and Its Implementation in FPGA

**Cite:** `\cite{garciarodriguez2025detection}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx FPGA board (PYNQ-Z2 with processor; Spartan-3A implementation) with SCT013 current sensor

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: features and neural network on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB R2021b, VHDL

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multilayer perceptron on time-domain statistical descriptors

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Fixed-point arithmetic and polynomial sigmoid approximation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Classification in 45.94 µs; portable, non-invasive in-situ system

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Many methods are simulation-only or invasive

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Classification accuracy, processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Motor current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor (stator inter-turn short circuit)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (1 hp motor test bench)

**SPQ14 - Was data transformation applied?**  
Yes: time-domain statistical features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Low-cost portable FPGA diagnosis systems

## S01646 — Development of a resource-efficient real-time vibration-based tool condition monitoring system using PVDF accelerometers

**Cite:** `\cite{kodric2025development}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 with Digilent MCC 172 DAQ card and PVDF accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local standalone system: processing, training and inference on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
K-means (machining phase segmentation) + ridge regression (tool wear estimation)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Simple, resource-efficient models; data compression in the software architecture

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
On-site, low-cost TCM that can be retrained instantly on local hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Gap between costly multi-sensor and inaccurate ultra-low-cost TCM

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Models can be retrained locally when machining parameters or machines change

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise requires smoothing (moving average)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Tool wear estimation error, processing time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (PVDF accelerometer)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Industrial lathe cutting tools

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (industrial lathe case study)

**SPQ14 - Was data transformation applied?**  
Yes: segmentation, feature extraction and smoothing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (tool wear estimation)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive tool-replacement thresholds

## S01650 — Research on Fault Diagnosis Method for Rotating Machinery Based on Edge Computing

**Cite:** `\cite{chen2025research}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin NX edge node (Carmel ARMv8.2 CPU)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local edge node: acquisition, preprocessing, features and diagnosis; compared with cloud servers

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keras 2.3.1

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Dual-channel CNN with decision-level fusion (vibration and temperature)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
NA

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Lower latency and data transmission than cloud diagnosis

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Cloud uploads need large bandwidth and storage

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Different magnitudes and distributions of vibration and temperature data

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, latency, data volume

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration and temperature

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery (motor bearings)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public bearing data plus own temperature data

**SPQ14 - Was data transformation applied?**  
Yes: normalization and sliding-window augmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Noise thresholds for practical deployment

## S01654 — Real-Time Diagnosis of Multiple Open-Circuit Faults in ANPC Inverters Based on Lightweight Deployment of Edge 2D-CNN

**Cite:** `\cite{ma2025real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX (TensorRT); a Virtex FPGA is compared only by datasheet specifications

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: CNN on the Jetson receives drive data by serial link

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
PyTorch, Optuna, ONNX, TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight 2D CNN with multisource information fusion

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
TensorRT lightweight optimization

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Fast detection of multiple open-circuit faults at low hardware cost

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
FPGA/DSP logic resources are limited

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, latency, memory, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Currents, NP voltage and rotor speed

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM drive with 3L-ANPC inverter

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental drive)

**SPQ14 - Was data transformation applied?**  
Yes: feature maps from multiple signals

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Edge GPU diagnosis for power converters

## S01657 — An interpretable machine learning method for fault diagnosis of oil-immersed transformers based on edge inference

**Cite:** `\cite{hu2025interpretable}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano (via RS485-to-USB from the oil chromatography system)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: model runs on the board receiving monitoring data

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
XGBoost/gradient boosting with SHAP interpretation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Rough-set feature selection to reduce inference time

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Secure, efficient diagnosis without sending data out; interpretable results

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Black-box models and data transmission security

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few fault samples (60 vs 121 normal)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, kappa, precision, recall, F1, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Dissolved gases in oil (DGA)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Oil-immersed power transformers

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (substation monitoring history)

**SPQ14 - Was data transformation applied?**  
Yes: gas ratio features and feature selection

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Interpretable edge diagnosis for grid equipment

## S01682 — Sample-level direct collaborative knowledge distillation for noise-robust and lightweight online wear state recognition of axial piston pump

**Cite:** `\cite{wang2025sample}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
STM32H743 MCU edge node with eddy current sensors

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: student model recognizes wear online on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Keil uVision (deployment)

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Student CNN trained by sample-level direct collaborative distillation from clean and adversarially trained teachers

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Multi-teacher knowledge distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Online recognition in ~0.21 s (5.2 ms preprocessing + inference)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Limited hardware and heavy noise interference

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Noise in field signals

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy under noise, parameters, FLOPs, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Eddy current displacement (4 channels)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Axial piston pump friction pairs (wear)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (pump test rig)

**SPQ14 - Was data transformation applied?**  
Yes: 2,048-point segmentation and adversarial augmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (wear state recognition)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Noise-robust lightweight diagnosis for hydraulics

## S01711 — Real-Time Diagnosis of Stator Winding Faults in PMSM Based on Residual CNN With Channel Attention Mechanism

**Cite:** `\cite{lv2026real}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Rockchip RK3588 SoC

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: current data sent in real time to the RK3588 for online diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB/Simulink (data generation), PyTorch, RKNN conversion

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SE-ResCNN (residual CNN with squeeze-and-excitation attention)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Model conversion and migration for the RK3588 NPU

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time multi-fault diagnosis without losing accuracy

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Most methods are offline and single-fault

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Training data partly simulated; experimental data for validation

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Three-phase stator current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
PMSM stator windings (inter-turn short, resistance, open-circuit faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Simulated data plus experimental PMSM platform data

**SPQ14 - Was data transformation applied?**  
Yes: preprocessing and partitioning

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Online multi-fault diagnosis on edge SoCs

## S01714 — Design of Transformer Fault Diagnosis Model Based on Multimodal Sensor Fusion and Edge Computing

**Cite:** `\cite{kuang2025design}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Xavier NX (6-core ARM, 384 CUDA cores)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: distilled model runs at the substation; results sent to SCADA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Multimodal Vision Transformer with cross-modal attention (teacher–student)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Depthwise separable convolutions, progressive patch merging, knowledge distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
23.4 ms latency at 8 W (42 inferences/s)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Non-linear, non-stationary fault signatures across modalities

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Depends on carefully calibrated sensors

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
F1 (97.6%), precision per fault, latency, power

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, acoustic emission, dissolved gases and partial discharge

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Power transformers (112 units)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (TransFusion-58T dataset)

**SPQ14 - Was data transformation applied?**  
Yes: unified time–frequency representation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Robustness to sensor drift and missing modalities

## S01723 — Edge computing based condition monitoring of abrasive waterjet focusing nozzle wear using machine learning

**Cite:** `\cite{kothandaramaiah2026edge}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B (BCM2711, quad-core Cortex-A72 at 1.8 GHz, 8 GB RAM) with MCC 172 DAQ HAT and Kistler 8702B IEPE accelerometer

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge with cloud: features and classification on the board; status uploaded to a cloud database

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
scikit-learn

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
SVM (best), k-NN and logistic regression with PCA

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
PCA dimensionality reduction

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time wear prediction with lower latency than cloud monitoring

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Complex, time-varying nozzle wear

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small dataset (63 samples)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (91%), precision, recall, F1, ROC-AUC, latency (473.5 ms)

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (50 kHz)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Abrasive water jet machining focusing nozzle

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (0–60 h wear progression)

**SPQ14 - Was data transformation applied?**  
Yes: standardization and feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (wear prediction)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Broader datasets and multi-sensor monitoring

## S01737 — Extended Gramian Angular Field: An Efficient Method for Encoding Time Series as Images and Its Application in Power Converter Open Circuit Fault Diagnosis

**Cite:** `\cite{zhou2026extended}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Speedgoat real-time target controller

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: trained CNN embedded in the real-time controller for online diagnosis

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
MATLAB R2022a

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Lightweight CNN on extended Gramian angular field (EGAF) images

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Lossless time-series compression (FPAA) before image encoding

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Model-free online diagnosis using existing controller signals

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Slightly longer diagnosis time; information loss in other image methods

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (98.54%), diagnosis time, robustness

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Phase currents (Clarke-transformed)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Two-level three-phase voltage-source inverter driving a 2.2 kW induction motor

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental testbed)

**SPQ14 - Was data transformation applied?**  
Yes: Clarke transform, compression and EGAF image encoding

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Other converter topologies and fault types

## S01746 — LDEMF: A Lightweight Diffusion-Enhanced Multidomain Fusion Framework for Edge-Side Fault Diagnosis Within Distributed Device Clusters

**Cite:** `\cite{wu2026ldemf}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Nano (128-core Maxwell GPU, quad-core Cortex-A57, 4 GB)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge: heavy training and data synthesis in the cloud; compressed model runs on the edge node

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Diffusion-based data balancing + multidomain feature fusion network with cross-attention (LDEMF)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Structured channel pruning, knowledge distillation and post-training quantization (FP16/INT8)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time inference with small models; less communication overhead

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Class imbalance and limited edge resources

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Severe class imbalance from scarce fault data (addressed by diffusion synthesis)

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, model size, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rolling bearings and industrial robot RV reducers

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public CWRU plus self-built industrial robot testbed

**SPQ14 - Was data transformation applied?**  
Yes: time, frequency and time–frequency representations

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Dynamic operating conditions and multimodal fusion

## S01747 — Anomaly Detection Methods for Power Equipment Based on Lightweight Deep Learning and Edge Computing

**Cite:** `\cite{lin2026anomaly}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4B and NVIDIA Jetson

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud–edge: inference on local terminals with periodic cloud model updates

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
NA

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
FED-RepNet: re-parameterized time–frequency dual-stream network with distillation

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Structural re-parameterization (training-heavy, inference-light) and knowledge distillation

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, private monitoring with low bandwidth

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Strict FLOPs and memory ceilings of ARM/FPGA gateways

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
Cloud–edge updates handle concept drift

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Background noise and 50 Hz dominance in grid signals

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, precision, recall, F1, FLOPs, MACs, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration, electrical signals and images

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Power equipment (bearings, insulators)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public PRONOSTIA plus power-grid datasets

**SPQ14 - Was data transformation applied?**  
Yes: time–frequency dual-stream processing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (anomaly detection)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Cloud–edge lifecycle for drifting data

## S01751 — Multilevel Inverter Fault Diagnosis Using Differentiable Architecture Search for Edge Deployment

**Cite:** `\cite{hu2026multilevel}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
NVIDIA Jetson Orin Nano

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: searched model exported via ONNX and accelerated with TensorRT on the Jetson

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
ONNX, TensorRT

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
CNN designed by differentiable architecture search (DARTS)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Searched compact architecture (0.24M parameters) and TensorRT acceleration

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-latency diagnosis on a flexible edge platform

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Highly similar open-circuit fault modes; manual network design

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Possible temporal dependence between samples

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (mean ± SD, 95% CI), parameters, latency

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Output voltage

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Cascaded H-bridge multilevel inverter

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (experimental inverter)

**SPQ14 - Was data transformation applied?**  
Yes: cycle-level segmentation

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
NAS for edge diagnosis in power electronics

## S01754 — Predicting leakage and operating conditions in axial piston pumps using vibration-based machine learning

**Cite:** `\cite{knoll2026predicting}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32-S3 microcontroller (<10 €)

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local virtual sensor: prediction on the MCU

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
scikit-learn 1.5

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
XGBoost and MLP regression (cascaded prediction of operating conditions and leakage)

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Feature selection and compact MLP (997 kB code)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low-cost, secure edge monitoring (33.6 ms per sample)

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Generalization to unknown faults

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (federated learning suggested)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Small datasets; poor generalization to unseen faults

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
R², inference time, flash use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration (tri-axial)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Axial piston pumps (leakage)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Proprietary (pump test rig with artificial faults)

**SPQ14 - Was data transformation applied?**  
Yes: frequency-band feature extraction

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance (condition monitoring)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Parallel dual-core processing and anomaly detection

## S01768 — Multi-Fault Diagnosis Using Lightweight Machine Learning Techniques for Rotordynamics Analysis in Multi-Domain

**Cite:** `\cite{jorge2026multi}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 5

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Edge: samples sent via MQTT to the Raspberry Pi, which runs the whole pipeline locally

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Python, MQTT; ML library not reported

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Decision Tree, Random Forest, kNN, MLP and SVM on multi-domain features

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact classical models (2.2–102.2 kB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Low CPU and memory use on low-cost hardware

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Noisy, non-stationary signals; fault data are scarce

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (continual learning suggested)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Few fault measurements; simulated data used to add diversity

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy, model size, CPU and RAM use, inference time

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Vibration

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Rotating machinery (multi-fault rotor test bench)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public COMFAULDA (IEEE DataPort) plus ROSS-simulated signals

**SPQ14 - Was data transformation applied?**  
Yes: time, frequency (FFT, PSD, Welch, order) and time–frequency (STFT, wavelet, spectrogram/HOG) features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Combining simulated and real data for lightweight diagnosis

## S01773 — Benchmark-Guided Artificial Intelligence Deployment for Real-Time Edge Detection of Stator Inter-Turn Short Circuit Faults in Electric Motors

**Cite:** `\cite{hadjirahim2026benchmark}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Raspberry Pi 4 Model B

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: models trained and run on the Raspberry Pi

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
scikit-learn, TensorFlow, Keras

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
20 models benchmarked; CatBoost and XGBoost best

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Compact tree ensembles (29–56 kB)

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Inference as low as 1.21 ms with low energy; privacy and less bandwidth

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Edge-critical factors (latency, memory) often ignored

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (federated/reinforcement learning suggested)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Validation limited to lab data with controlled faults; results still need confirming in diverse industrial conditions, other motor types and noisy environments

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (~97%), F1, inference time, memory, model size, energy

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Three-phase stator current

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Induction motor (stator inter-turn short circuit)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public ITSC dataset (Baldor 0.75 hp motor)

**SPQ14 - Was data transformation applied?**  
Yes: sliding windows and 90 time/frequency features

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Adaptive edge learning for motor monitoring

## S01782 — An Efficient Approach for Synchronous Motor Fault Diagnosis Using Attentional Spatio-Temporal Deep Neural Network

**Cite:** `\cite{chillab2026efficient}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
Xilinx Zynq-7020 FPGA

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Fully local: streaming inference on the FPGA

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
Vivado Design Suite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
Spatio-temporal network with depthwise separable convolutions and temporal attention

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
Fixed-point quantization and streaming architecture

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time, low-latency inference with reasonable resources

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Most methods ignore latency and hardware cost

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (online learning planned)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
NA

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (89.86%), recall, F1, latency, resource use

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Voltages, currents, speed and excitation current (8 channels)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Synchronous motors (electrical faults)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Public synchronous motor fault dataset (Sun et al.)

**SPQ14 - Was data transformation applied?**  
Yes: synchronization, scaling and windowing

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Fault diagnosis (predictive)

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
Fault severity prediction and multi-motor systems

## S01801 — A Hybrid 1D CNN-GOA Approach for Fault Detection in Feed water Pumps: Case Study of Al-Sabiya Steam Power Plant

**Cite:** `\cite{alhusaini2025hybrid}`

**SPQ1 - What are the main hardware platforms used in embedded and edge AI for predictive maintenance?**  
ESP32 microcontroller

**SPQ2 - What architectures are used (fully local processing, partially local and partially cloud processing, local training, cloud training, cloud and local training)?**  
Cloud training, edge inference: trained in Google Colab and run on the ESP32

**SPQ3 - Which frameworks and development tools are used to implement embedded and edge AI?**  
TensorFlow, Keras, TensorFlow Lite

**SPQ4 - What are the most commonly used algorithms, models, and techniques?**  
1D CNN tuned by Grasshopper Optimization Algorithm

**SPQ5 - What strategies are adopted to optimize AI models on resource-constrained devices (e.g., compression, quantization, TinyML)?**  
INT8 quantization through TensorFlow Lite conversion

**SPQ6 - What are the benefits of embedded and edge AI compared to cloud-based approaches, particularly in terms of latency, energy efficiency, computational performance, and privacy?**  
Real-time detection on the ESP32 (~9 ms per inference, 111 inferences/s); TFLite conversion cut latency from ~76.5 ms (TensorFlow) to ~0.775 ms and model size from 150.6 KB to 15.9 KB

**SPQ7 - What are the main technical challenges in the development and deployment of embedded and edge AI for PdM?**  
Rule-based monitoring misses complex anomalies

**SPQ8 - How is continuous learning (online learning) being implemented in embedded and edge AI systems?**  
NA (incremental learning suggested)

**SPQ9 - What are the main challenges related to datasets in predictive maintenance (e.g., data quality, availability, labeling, data drift, concept drift)?**  
Data quality; missing data hurt reliability

**SPQ10 - What evaluation metrics are used to validate embedded and edge AI models, including performance, latency, energy consumption, and adaptability, and how do they reflect practical effectiveness?**  
Accuracy (97%), precision, recall, F1, ROC-AUC, latency, model size

**SPQ11 - Which signals were monitored (e.g., current, voltage, vibration, acoustic, others)?**  
Process sensor data (temperature, pressure, flow)

**SPQ12 - What types of equipment do the data refer to (e.g., vehicles, CNC machines, motors, pumps, transformers)?**  
Boiler feedwater pumps (steam power plant)

**SPQ13 - Which dataset was used (i.e., public or proprietary)?**  
Not clearly identified: sensor data collected from the plant's feedwater pumps; public or proprietary status not stated

**SPQ14 - Was data transformation applied?**  
Yes: preprocessing and normalization

**SPQ15 - Does the article address predictive, preventive, and/or prescriptive maintenance?**  
Predictive maintenance

**SPQ16 - What are the emerging trends and promising research areas involving embedded and edge AI in predictive maintenance?**  
More realistic fault conditions and adaptive learning
