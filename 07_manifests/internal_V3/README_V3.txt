# Internal V3 Dataset Manifests

This directory contains the recovered historical V3 dataset construction records, near-duplicate exclusion manifests, and leakage re-audit evidence.

## Dataset Construction

- Original V2 images: 6,878
- Removed images: 150
- Retained V3 images: 6,728
- Strict similarity pairs: 159
- Connected similarity groups: 102

## Directory Structure

- `build/`: Original Stage 3 construction reports, dataset manifest, removal ledger, and strict similarity groups.
- `reaudit/`: Original Stage 4 leakage re-audit reports and residual similarity evidence.
- `V3_verification.json`: Verification results.
- `README_V3.txt`: Detailed provenance and technical documentation.

## Limitations

The recovered removal ledger documents all 150 excluded image paths. Historical hash verification and the upstream provenance of the strict similarity pairs remain subject to further verification.

The V3 re-audit identified residual leakage risks that motivated the subsequent V4 construction.

No MRI images are redistributed.
