# Dataset Preparation

This directory preserves the seven recovered notebooks for V2 preparation, image-level leakage screening, V3/V4 construction and final V4 verification. The released notebook copies have renamed filenames, cleared execution outputs and cleared cell metadata; all original cell source text is unchanged; one non-executable prose note in the V2 notebook is converted from a code cell to Markdown. No new dataset split or model training was performed to prepare this release.

## Starting point: original V2 preparation

The original executed V2 notebook has been recovered. Its final code cell (historical execution count 4) combines the original Training and Testing folders, computes SHA-256 over decoded RGB dimensions and pixel bytes, removes exact redundant copies, checks conflicting labels, and performs two stratified splits with seed 42 (64% train, 16% validation, 20% test). Historical output records 7,200 images, 277 duplicate groups, 322 removed copies, 6,878 unique images and zero cross-split exact pixel-hash overlap. Earlier cells contain a preliminary split and duplicate check; they are retained for traceability but are not the final V2 preparation procedure. For the final V2 procedure use the last code cell, headed FINAL DATASET PREPARATION PIPELINE, in an isolated Kaggle session with the exact original source inventory. The historical input path was `/kaggle/input/datasets/haidarsoramairy/v2400masodnickpavar`. The recorded source path is not proof of current availability or archive identity. Do not generate a replacement split for the reported results: compare any replay against the original locked image membership and manifests.

## Workflow and required inputs

| Notebook | Required dataset | Purpose |
| --- | --- | --- |
| `00_v2_dataset_preparation.ipynb` | Original 7,200-image source (`Training` and `Testing`) | Global decoded-pixel deduplication, stratified split, manifest export. Use final code cell for the historical final V2 pipeline. |
| `01_initial_leakage_provenance_audit.ipynb` | Locked V2 | Exact file/pixel hashing, pHash, HOG/DCT structural features, SSIM, optional provenance and manual-review integration. |
| `02_stage2a_near_duplicate_adjudication.ipynb` | Locked V2 | Additional image tests for 422 embedded candidate pairs. |
| `03_stage3_build_v3.ipynb` | Locked V2 | Build V3 using the embedded frozen list of 159 strict pairs; retain one representative per connected group (test > validation > train). |
| `04_stage4_v3_reaudit.ipynb` | Exact V3 | Verify counts and filename fingerprints; re-audit similarity and historical development overlap. |
| `05_stage5_build_v4.ipynb` | Exact V3 | Apply the embedded frozen exclusion paths and group policies to build V4. |
| `06_final_v4_clearance.ipynb` | Exact V4 | Verify counts and filename fingerprints, repeat similarity audit and check that historical overlap paths and prior strong pairs do not remain. |

These are original Kaggle implementations, not a new fully automated pipeline. Stage 2A's saved execution reported 5 automatically confirmed pairs, 18 probable pairs and 399 review-required pairs; the 159 strict pairs used in Stage 3 are a separate frozen list embedded in that notebook. The exact intervening selection procedure has not been independently recovered here. Stage 5 likewise embeds previously frozen decisions. Do not equate all Stage 3 strict pairs with Stage 2A automatic confirmations.

## Historical dataset counts

| Dataset | Train | Validation | Test | Total |
| --- | ---: | ---: | ---: | ---: |
| V2 | 4,401 | 1,101 | 1,376 | 6,878 |
| V3 | 4,272 | 1,084 | 1,372 | 6,728 |
| V4 | 4,230 | 1,015 | 1,227 | 6,472 |

The archived V3 re-audit report records 234 residual strong cross-split pairs and 65 historical V2-development-overlapping V3 test representatives. Stage 5 removes 256 images under its frozen policy. The archived final notebook output records matching V4 counts and filename fingerprints, zero exact cross-split groups, zero residual strict or strong pairs, zero remaining historical overlap paths and zero intact prior V3 strong pairs. These are historical recorded outputs, not new verification runs. Patient-level independence was not verified by this image-level clearance.

## Execution environment and cautions

- The notebooks use Kaggle's `/kaggle/input` and `/kaggle/working` directories. For notebook 00, attach the exact original dataset with `Training` and `Testing` folders. For notebooks 01–06, attach the exact required dataset with `train`, `validation`, and `test` class folders (`glioma`, `meningioma`, `notumor`, `pituitary`). Input discovery is based on folder structure/counts; attach only the intended matching dataset. For downstream stages, attach the saved output dataset as an input in a fresh session. Preserve original filenames and directory structure.
- Historical executed notebook metadata records Python 3.12.13 for notebooks 00, 01, 02 and 06. The other notebooks record Python 3 without a minor version. Imported third-party dependencies: NumPy, pandas, Pillow, OpenCV (`cv2`), scikit-learn, scikit-image Matplotlib and kagglehub (initial template cell in notebook 00). Exact historical package versions were not verified for these stages. This is a dependency inventory, not a tested pinned environment.
- Several notebooks delete/recreate their designated working output directories. Run in an isolated working directory/session and retain backups. Do not change locked counts, thresholds, pair lists, exclusion policies or fingerprint checks to make a run pass.
- Notebook outputs have been removed for publication hygiene; original executed copies should remain in the private research archive. The code copies have been syntax-checked and notebook-schema validated, not executed against MRI images for this release.
- No MRI image files, review montages, original dataset archives, or model checkpoints are included in this folder. Exact split manifests and exclusion evidence belong in `07_manifests` when recovered, checked, and cleared for release. Data reuse remains subject to the original dataset licenses and privacy requirements. These notebooks do not establish patient-level or source-level independence.

## Original file traceability

SHA-256 below refers to the original uploaded notebook bytes (including any saved output), not the cleaned release copy.

| Release filename | Original filename | Original SHA-256 |
| --- | --- | --- |
| `00_v2_dataset_preparation.ipynb` | `v2400-siplit-check-dublicate(1).ipynb` | `df78fe2e1cca03cfd78e03cf43b1923998be6957a3576d967677990378534dc2` |
| `01_initial_leakage_provenance_audit.ipynb` | `deep-leakage-provenance-audit2(3).ipynb` | `e2c3efb70503646feebfe43f1d17879309b856dcea42d72ea765cc10b2f5ba51` |
| `02_stage2a_near_duplicate_adjudication.ipynb` | `stage-2a-automatic-near-duplicate-adjudication(2).ipynb` | `0fdc852915fe604b797a6b397a29d5fa38bab096084733e93620dc733b1e218f` |
| `03_stage3_build_v3.ipynb` | `Stage3_Build_V3_Leakage_Audited_Dataset.ipynb` | `f25170fad8e5711afd1be6bc0727bf8187d33879e0a5a1070defeee16bc4e577` |
| `04_stage4_v3_reaudit.ipynb` | `Stage4_V3_Reaudit_and_Independence_Check.ipynb` | `c7b24d9d25f5454176a48c76ffa4713be9afe85005b3d98dc114496825d0387a` |
| `05_stage5_build_v4.ipynb` | `Stage5_Build_V4_Final_Leakage_Controlled_Dataset.ipynb` | `2415b4746126f60cf82dc341991b67f17c62fe5095d0e10ee5db9ab59eadc5ed` |
| `06_final_v4_clearance.ipynb` | `final-v4-leakage-re-audit-clearance-check(1).ipynb` | `acacb9d5bc0ae2707aa56f5d031adcd15fd4b25887c918ddea5bd455cc00091c` |
