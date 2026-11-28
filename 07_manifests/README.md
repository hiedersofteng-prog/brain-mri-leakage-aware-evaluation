# Dataset Manifests and Leakage-Audit Records

This directory contains dataset manifests, image hashes, exclusion records, and leakage-audit evidence supporting the reproducibility of the study.

## Internal Dataset Development

| Dataset version | Images | Images excluded |
|---|---:|---:|
| Original dataset | 7,200 | — |
| V2 | 6,878 | 322 |
| V3 | 6,728 | 150 |
| V4 | 6,472 | 256 |

The final V4 dataset comprises 4,230 training, 1,015 validation, and 1,227 test images.

## Directory Structure

- `internal_V2/`: Original dataset inventory, exact duplicate-removal records, and V2 split manifests.
- `internal_V3/`: Historical V3 construction, removal ledger, and leakage re-audit records.
- `internal_V4/`: Final V4 split manifests, Stage 5 exclusions, and final leakage-audit records.
- `external_cohorts/E0_audit/`: External dataset inventories and cross-dataset overlap evidence.
- `external_cohorts/E0B_adjudication/`: Near-duplicate adjudication records, provided as a compressed archive.
- `external_cohorts/E2_locked/`: Original locked BDNeuro manifest and derived exclusion records.
- `final_locked_evaluation/`: Frozen manifests for the original evaluation cohorts.

## Final Evaluation Cohorts

| Cohort | Images |
|---|---:|
| V4 internal test | 1,227 |
| E1 Pradeep | 10,000 |
| E2 BDNeuro | 1,952 |
| Total | 13,179 |

## Reproducibility and Limitations

Original archived records are preserved alongside derived manifests and verification reports where applicable.

Historical exclusion records cover 728 removed internal images. Some historical exclusion reasons and hash identifiers remain subject to provenance verification.

Image-level leakage screening does not establish patient-level independence. Archived hash agreement does not constitute independent rehashing of the original MRI files.

No MRI images are redistributed in this directory.
