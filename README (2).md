# Brain MRI Leakage-Aware Evaluation

Research code and reproducibility materials for leakage-aware brain tumor MRI classification, cross-dataset overlap screening, external generalization, calibration, and accuracy–complexity comparisons.

## Study overview

The study compares a compact custom CNN, ResNet50, and DenseNet121 using four image-level classes: glioma, meningioma, no tumor, and pituitary tumor. The original selected models use 64 × 64 RGB inputs. Supplementary experiments include a Figshare patient-level sensitivity analysis, repeated-seed stability experiments, and a separate 224 × 224 comparison with ResNet50, DenseNet121, and MobileNetV2.

### Dataset construction and evaluation cohorts

| Internal dataset stage | Images | Removed at stage |
|---|---:|---:|
| Starting inventory | 7,200 | — |
| V2 | 6,878 | 322 |
| V3 | 6,728 | 150 |
| V4 | 6,472 | 256 |

| Partition or cohort | Images |
|---|---:|
| V4 training | 4,230 |
| V4 validation | 1,015 |
| V4 internal test | 1,227 |
| E1 Pradeep external evaluation | 10,000 |
| E2 BDNeuro external evaluation | 1,952 |

V2, V3 and V4 are study-specific dataset construction stages, not upstream repository revision numbers. The two external cohorts were selected following overlap screening; Sherif and Fernando were screened but not retained for the primary external comparison. Original selected-model results and supplementary stability results must be kept distinct.

## Repository organization

| Directory or file | Purpose |
|---|---|
| [`01_dataset_preparation/`](01_dataset_preparation/) | Dataset preparation, historical exclusions and internal leakage audits |
| [`02_model_training/`](02_model_training/) | CNN optimization and transfer-learning development notebooks |
| [`03_external_audit/`](03_external_audit/) | External dataset inventory, overlap screening and adjudication |
| [`04_evaluation/`](04_evaluation/) | Locked internal and external evaluation notebooks |
| [`05_statistical_analysis/`](05_statistical_analysis/) | Supporting statistical analysis |
| [`06_supplementary_experiments/`](06_supplementary_experiments/) | Supporting sensitivity, stability and benchmark experiments |
| [`07_manifests/`](07_manifests/) | Dataset membership, available hashes, exclusions and audit evidence |
| [`DATA_SOURCES.md`](DATA_SOURCES.md), [`dataset_sources.csv`](dataset_sources.csv) | Dataset identifiers, versions, dates, licensing information and evidence gaps |
| [`ENVIRONMENT.md`](ENVIRONMENT.md), [`environment_records.json`](environment_records.json) | Recorded computing environments and random seeds |
| [`requirements.txt`](requirements.txt) | Starting Python dependency specification, not a complete historical lockfile |

## Reproduction workflow

1. Consult `DATA_SOURCES.md` and acquire the original datasets under their applicable terms. The MRI images are not supplied by this repository.
2. Consult `ENVIRONMENT.md` and configure the environment for the specific experiment. The original 64 × 64 runs and supplementary 224 × 224 experiments used different recorded software profiles. The dependency list has not been validated as a complete executable lockfile.
3. Review `07_manifests/` and the dataset preparation notebooks. Use the archived split and cohort membership rather than generating a different random split. Extract compressed audit records where applicable. Verify available image identifiers and hashes using the appropriate hashing method.
4. Configure the dataset and output paths in the relevant notebooks. Historical notebooks may contain Kaggle-specific paths, require additional packages or prior-stage outputs, and may require compatible pretrained weights.
5. Follow the training and validation protocols in `02_model_training/`. Preserve the locked V4 test set and do not use external evaluation results for model selection. Use architecture-specific preprocessing. Original internal and external image-resizing pipelines differ as documented in `ENVIRONMENT.md`.
6. Use the evaluation notebooks with the corresponding frozen checkpoints and exact cohort manifests. Reproducing original frozen predictions requires the original checkpoints; retraining is not a substitute for byte-identical checkpoints. Consult the authors if required original artifacts are not present in the repository.
7. Use the statistical and supplementary experiment materials for the corresponding analyses, keeping original selected-model evaluation separate from repeated-seed and post hoc sensitivity experiments.

## Reproducibility limitations

The repository is a curated research release, not a complete archive of every historical run. Historical acquisition dates, upstream dataset revisions, some license terms, individual exclusion reasons and hash provenance, CPU/RAM specifications, and complete software locks are not fully recoverable. See the accompanying source, environment and manifest documentation. End-to-end execution in a clean environment has not been independently verified.

Image-level screening reduces identified overlap under the documented rules but does not establish patient-level independence or complete removal of transformed duplicates. Later source-reference investigations revealed residual limitations. Results are research findings, not a clinically validated diagnostic system.

## Authors and contributions

This repository accompanies the joint research manuscript by the following authors:

- **Haidar Mahmoud Soramairy:** Conceptualization, methodology, software development, dataset preparation, data curation, model optimization, experimental implementation, validation, formal analysis, visualization, and writing of the original manuscript draft.
- **Hüseyin Güney:** Research supervision, methodological guidance, critical review, and editing of the manuscript.

The original research software was developed by Haidar Mahmoud Soramairy. The repository acknowledges both authors for their respective contributions to the research. Academic attribution does not by itself establish software copyright ownership or repository administration rights.

## Citation

Use [`CITATION.cff`](CITATION.cff) to cite the research code and reproducibility materials associated with the joint study. When an archival DOI is available, cite the specific archived version used. The associated manuscript citation should be added when its bibliographic details are finalized.

## License and third-party materials

The MIT license in [`LICENSE`](LICENSE) applies to original project software that the project rights holders are authorized to license. It does not grant rights to third-party MRI images, datasets, pretrained weights, or other third-party materials. Preserve applicable third-party notices and comply with source-specific licenses. Metadata and audit records are provided for research transparency subject to applicable rights and privacy restrictions.
