# Dataset sources and availability

Documentation prepared 28 November 2026. This record distinguishes the historical local inputs from public source metadata. Public version information is not proof of the local archive revision. No MRI images are redistributed.

## Source registry

| Source | Historical version | Recorded reference access date | Public license and evidence status | Study role |
|---|---|---|---|---|
| [Nickparvar](https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset) | 2 (manuscript-recorded 7200-image release; not independently matched to upstream archive) | 2026-09-14 | CC BY 4.0 reported for v2; older 7023-image release lists CC0; Secondary corroboration for v2; primary v2 DOI not readable | Main internal source; 322 + 150 + 256 exclusions; V4 train 4230, validation 1015, test 1227 |
| [Figshare](https://doi.org/10.6084/m9.figshare.1512427) | Not recovered | 2026-11-15 | CC BY 4.0 (public v8); Official Figshare listing; local revision not established | Source-reference audit and supplementary three-class patient-level sensitivity experiment |
| [SARTAJ](https://www.kaggle.com/datasets/sartajbhuvaji/brain-tumor-classification-mri) | Not recovered | 2026-09-16 | MIT (public DOI listing); Official Kaggle DOI listing; local revision not established | Source-reference and source-confounding investigation |
| [Br35H](https://www.kaggle.com/datasets/ahmedhamada0/brain-tumor-detection) | Not recovered | 2026-09-16 | Data files © Original Authors; Official public listing; no affirmative redistribution permission established | No-tumor source-reference and source-confounding investigation |
| [Pradeep](https://www.kaggle.com/datasets/pradeep2665/brain-mri) | Not recovered | Not recovered | Not verified; Public listing located; historical license unreadable | Selected; no exact/normalized V4 overlap detected; retained after targeted screening |
| [BDNeuro](https://doi.org/10.17632/zwr4ntf94j.8) | 8 (registry-recorded; local archive linkage not independently established) | Not recovered | CC BY 4.0 (v8); Official version-specific Mendeley record | Selected after 3 non-target, 3261 exact/normalized, 333 confirmed near-duplicate and 395 remaining ambiguous-image exclusions |
| [Sherif](https://www.kaggle.com/datasets/mohamedmetwalysherif/braintumordataset) | Not recovered | Not recovered | Not verified; Public listing located; historical license unreadable | Rejected; 3332/4292 V4 exact/normalized overlaps (77.63%) |
| [Fernando](https://www.kaggle.com/datasets/fernando2rad/brain-tumor-mri-images-17-classes) | Not recovered | Not recovered | Not verified; Public listing located; historical license unreadable | Screened, not selected; pituitary absent from local target-label mapping |

The companion `dataset_sources.csv` includes public version information, source URLs, date evidence and licensing evidence links.

## Public repository evidence (checked 28 November 2026)

- **Nickparvar:** 2; 2026-02-13 (secondary sources). CC BY 4.0 reported for v2; older 7023-image release lists CC0. Evidence: <https://doi.org/10.34740/KAGGLE/DSV/14832123>; <https://pmc.ncbi.nlm.nih.gov/articles/PMC13761405/>; <https://doi.org/10.34740/kaggle/dsv/2645886>.
- **Figshare:** 8; 2024-12-21. CC BY 4.0 (public v8). Evidence: <https://doi.org/10.6084/m9.figshare.1512427>.
- **SARTAJ:** Version-specific DOI 10.34740/KAGGLE/DSV/1183165. MIT (public DOI listing). Evidence: <https://doi.org/10.34740/KAGGLE/DSV/1183165>.
- **Br35H:** Not recovered. Data files © Original Authors. Evidence: <https://www.kaggle.com/Datasets/Ahmedhamada0/Brain-Tumor-Detection/data>.
- **Pradeep:** Not recovered. Not verified. Evidence: <https://www.kaggle.com/datasets/pradeep2665/brain-mri>.
- **BDNeuro:** 8 released 2026-09-08; v9 released 2026-10-12. CC BY 4.0 (v8). Evidence: <https://data.mendeley.com/datasets/zwr4ntf94j/8>.
- **Sherif:** Not recovered. Not verified. Evidence: <https://www.kaggle.com/datasets/mohamedmetwalysherif/braintumordataset>.
- **Fernando:** Not recovered. Not verified. Evidence: <https://www.kaggle.com/datasets/fernando2rad/brain-tumor-mri-images-17-classes>.

## Historical evidence and reproducibility

- The Part D manuscript references record access on 14 September 2026 (Nickparvar), 16 September 2026 (SARTAJ and Br35H), and 15 November 2026 (Figshare). These are recorded reference access dates, not independently timestamped download events. The Part D manuscript records checks of Pradeep, BDNeuro and Sherif on 24 November 2026, not their original acquisition dates.
- The original E0 audit summary (`E0_EXTERNAL_AUDIT_RESULTS(4).zip`, `E0_EXTERNAL_AUDIT/E0_AUDIT_SUMMARY.json`) has a ZIP-member timestamp of 2 October 2026, 23:07:52 (timezone unspecified). This is archive metadata, not independent proof of when the data were downloaded. The original E0 notebook uses repackaged local Kaggle inputs and its exported metadata does not identify upstream revision numbers. The V2 preparation notebook has an empty `dataSources` metadata array.
- Internal V2/V3/V4 labels refer to study-specific construction stages rather than public repository revisions. The 7,200-image starting inventory and all 728 historical removals are documented in `07_manifests/`.
- The earlier Nickparvar 7,023-image public release lists CC0; do not apply that license automatically to the 7,200-image v2 release. CC BY 4.0 for v2 is supported by secondary sources; the primary v2 DOI could not be fetched during this check. The underlying third-party image rights remain distinct.
- Figshare v8 and the SARTAJ version-specific public listing were located, but their local archive revisions have not been independently established. BDNeuro v8 is registry-recorded and its version-specific license is verified; the local archive is not independently matched to upstream archive bytes. Do not substitute BDNeuro v9.
- The public Pradeep, Sherif and Fernando pages did not expose usable license/version metadata. The original acquisition dates and archive-specific licenses remain unverified. Fernando is identified by its public collection name and audit input; exact upstream archive linkage remains unresolved.
- Exact local cohort membership is documented by the archived image lists and fingerprints in `07_manifests/`. Archived hash agreement is not an independent download-byte match or a guarantee of patient-level independence.

## Data use and redistribution

The primary evaluations used V4 internal test (1,227 images), E1 Pradeep (10,000), and E2 BDNeuro (1,952). Reference collections and rejected screening candidates are documented above. Public accessibility does not itself establish permission to redistribute the MRI images. Users should obtain data from the source repositories under the applicable terms. The repository is intended to provide research code and metadata, not copies of third-party image files. The release of metadata remains subject to rights and privacy checks.

## Outstanding metadata

Original acquisition timestamps are not independently established. Several historical revision IDs and license terms remain unavailable. These gaps are reported explicitly; current repository versions and verification dates must not be substituted for historical values.
