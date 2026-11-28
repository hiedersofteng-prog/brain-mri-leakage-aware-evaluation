# RESNET50 — FINAL INTERNAL V4 TEST RECORD

**Protocol:** `RESNET50-T-V4-ONE-TIME-INTERNAL-TEST-V1`  
**Status:** **FINAL / LOCKED**  
**Model:** original development `R50-FT-LR00010`, seed 42  
**V4 test:** **1,227 images**  
**Training during final test:** **NONE**  
**Tuning after test:** **PROHIBITED**

## Integrity audit

The final ResNet50 test archive passed all checks:

- exactly **23 standardized files**;
- **22-entry self-excluding manifest**;
- every manifest SHA-256 and byte size verified;
- exact V4 train / validation / test fingerprints;
- exact original development model SHA-256:
  `9b6b0d0b38b65b8c9b667dc2ec9632f5ac1be55e2193ee9374315df57fcd309c`;
- total inference/model parameters: **24,145,668**;
- one prediction pass;
- no retraining;
- no fine-tuning;
- no threshold tuning;
- no TTA;
- test metrics independently recomputed from saved predictions and matched.

## Final ResNet50 test result

- Accuracy: **0.933985**
- Macro F1: **0.935428**
- Weighted F1: **0.933885**
- Errors: **81 / 1,227**
- NLL: **0.190707**
- Brier score: **0.100367**
- ECE10: **0.026220**
- Mean confidence: **0.959739**
- Parameters: **24,145,668**
- GFLOPs/image: **0.630653952**
- Prediction time in this run: **12.567 ms/image**

Stratified 10,000-bootstrap 95% CIs:
- Accuracy: **0.920130 to 0.947025**
- Macro F1: **0.921553 to 0.948667**
- Weighted F1: **0.919951 to 0.947032**

## Class-level result

| Class | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Glioma | 0.940828 | 0.893258 | 0.916427 | 356 |
| Meningioma | 0.891813 | 0.913174 | 0.902367 | 334 |
| No tumor | 0.927835 | 0.972973 | 0.949868 | 185 |
| Pituitary | 0.971671 | 0.974432 | 0.973050 | 352 |

Confusion matrix:

```text
                 Predicted
True          G      M      N      P
Glioma       318     29      7      2
Meningioma    16    305      5      8
No tumor       3      2    180      0
Pituitary      1      6      2    343
```

The dominant residual confusion is **glioma ↔ meningioma**:
29 glioma→meningioma + 16 meningioma→glioma = **45/81 errors = 55.6%**.

## Validation-to-test generalization

Development validation:
- Accuracy: **0.933990**
- Macro F1: **0.935192**
- Weighted F1: **0.933987**

Final test:
- Accuracy: **0.933985**
- Macro F1: **0.935428**
- Weighted F1: **0.933885**

Changes:
- Accuracy: **-0.000005**
- Macro F1: **+0.000236**
- Weighted F1: **-0.000102**

The final ResNet50 test therefore reproduces its original development validation performance almost exactly.

## Decision

**RESNET50 FINAL INTERNAL RESULT ACCEPTED / LOCKED.**

No further ResNet50 V4 tuning is permitted. The next comparison is against the already-locked custom CNN on the identical test cases.
