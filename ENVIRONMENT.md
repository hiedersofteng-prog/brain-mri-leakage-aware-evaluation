# Computational environment and reproducibility

Historical evidence summary — 2026-11-28. The study used different Kaggle runtimes across experiments. The values below describe the named records, not a single universal runtime. Missing historical details are marked explicitly.

## Original 64 × 64 internal evaluation (V4 test)

| Model | Python | TensorFlow | NumPy | pandas | Linux platform | Visible GPUs |
|---|---|---|---|---|---|---|
| Custom CNN | 3.12.13 | 2.20.0 | 2.0.2 | 2.3.3 | 6.18.55+, x86_64, glibc 2.35 | 2 |
| ResNet50 | 3.12.13 | 2.20.0 | 2.0.2 | 2.3.3 | 6.18.48+, x86_64, glibc 2.35 | 2 |
| DenseNet121 | 3.13.15 | 2.20.0 | 2.1.3 | 2.3.3 | 6.18.48+, x86_64, glibc 2.39 | 2 |

Source: original `environment.json` and `experiment_config.json` members of `task_T_V4_FINAL_INTERNAL_TEST(1).zip`, `R50_T_V4_FINAL_INTERNAL_TEST(2).zip`, and `DN121_T_V4_FINAL_INTERNAL_TEST(2).zip`. See `environment_records.json` for the recovered records and archive fingerprints. These are evaluation environments, not complete training logs. GPU model, GPU capacity, CPU model, host RAM, CUDA/cuDNN and standalone Keras version were not captured in these environment files. Device visibility does not establish multi-GPU execution.

The original selected checkpoint inventory records Keras 3.13.2 for all three saved models. This is checkpoint serialization metadata, not proof of the installed Keras version in every evaluation session. Source: `Gate1_Frozen_Model_Inventory_2026-11-16.json` in `B1_Gate1_Verified_Preflight_and_Inference_Package(1).zip`.

## Original CNN optimization and external evaluation

The locked phase records for B1, P, C and D document TensorFlow 2.20.0 and two visible GPUs. Phase A records seed 42. Phase B2 records nine runs with two visible GPUs and candidate G3 with no visible GPU; timing from that candidate is not directly comparable. Full per-run training environments, including the transfer-learning and ten-seed training runs, have not been reconstructed. Sources: locked Task N phase records (A, B1, B2, P, C, D).

The executed `zero-shot-external-validation-e1-pradeep-e2-bd(2).ipynb` contains TensorFlow device-creation output for two NVIDIA Tesla T4 GPUs, each reporting 13,756 MB in the TensorFlow device log. This is reported device memory at initialization, not a measurement of installed VRAM or peak usage. Exact external Python, package versions, driver, CUDA/cuDNN, CPU and host RAM are not established by that output. The notebook fixes 10,000 bootstrap replicates and bootstrap seed 20261003; each cohort call uses the default seed.

## Supplementary A3 224 × 224 experiments

The Gate 4B benchmark registry (`Registry_3_V14_Gate4B_Standardized_Benchmark.xlsx`, audit/scope/provenance sheet) records Python 3.13.16, TensorFlow 2.21.0, float32 precision, two detected NVIDIA Tesla T4 devices, 15,360 MiB/device and NVIDIA driver 580.178.04. The standardized benchmark used 30 warm-up and 100 timed synchronized model-forward iterations per batch size (1, 8, 16); active GPU count is not established. No CPU or end-to-end clinical timing was obtained.

Related A3 `hardware_software.json`, `hardware_software(2).json` and `runtime(2).json` records report Keras 3.13.2, NumPy 2.1.3, Linux 6.18.55+ x86_64/glibc 2.39, and TensorFlow build CUDA 12.5.1 / cuDNN 9. These are associated runtime records; do not assume that unrecorded packages were identical in every session. Standalone latency logs are distinct from the standardized Gate 4B measurements.

## Random seeds and statistical analysis

- Original selected-model internal evaluation configs: seed 42.
- Original CNN optimization records: seed 42 where recorded.
- Ten-seed stability schedule: 42, 84061, 83758, 96248, 82571, 87287, 60968, 7722, 79231, 50875. The locked CNN Phase D record defines the schedule; ResNet50 and DenseNet121 verification records in the B1 package confirm the same set. Preserve the original selected checkpoints separately from the stability checkpoints.
- Original external bootstrap: 10,000 replicates, seed 20261003 in the external notebook.
- Revised internal paired bootstrap (C16): 10,000 class-stratified image-level paired percentile replicates, seed 20261127, NumPy 2.3.5, default_rng (PCG64), from `C16_bootstrap_audit.json`. This is the revised analysis, not the unrecovered original bootstrap RNG record.

## Re-running the code

Use the exact cohort manifests and architecture-specific preprocessing in the archived notebooks. In particular, historical internal PIL/Keras bilinear uint8 preprocessing differs from external TensorFlow float32 bilinear preprocessing. The selected-model and stability runs must not be interchanged.

`requirements.txt` is a starting dependency list for a Python 3.12 original internal CNN/ResNet50 evaluation-style environment. It is not a complete historical lockfile or a tested installation. For the original DenseNet121 internal evaluation, use Python 3.13.15 and NumPy 2.1.3 rather than the default NumPy pin. For the A3 profile, use Python 3.13.16, TensorFlow 2.21.0, NumPy 2.1.3 and Keras 3.13.2. The A3 pandas version was not recovered. For revised C16 statistical analysis, use NumPy 2.3.5 in a separate environment. Unpinned packages were identified in available notebooks; exact versions and compatibility must be confirmed for the target runtime. Kaggle's preinstalled environment and system GPU drivers may differ from local environments.

## Limitations

The historical CPU models, system RAM, peak VRAM, full package locks, and some per-run GPU/software details are unavailable in the inspected records. Do not substitute current Kaggle machine specifications for these historical values. The original 64 × 64 comparison uses analytical convolution/dense FLOPs; the supplementary 224 × 224 benchmark uses a frozen-graph profiler and standardized GPU timing. No matched original 64 × 64 latency or peak-memory benchmark is claimed. No experiments were rerun to construct this documentation.
