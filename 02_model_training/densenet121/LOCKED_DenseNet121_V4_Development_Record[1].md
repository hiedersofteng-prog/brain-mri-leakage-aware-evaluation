# DENSENET121 V4 FAIR DEVELOPMENT — LOCKED RECORD

**Protocol:** `DENSENET121-V4-FAIR-DEVELOPMENT-V1.1`  
**Status:** **FINAL / LOCKED**  
**Selected candidate:** `DN121-FT-LR00001`  
**V4 test used:** **NO**

## Integrity audit

All four uploaded DenseNet121 archives passed:

- exactly **23 standardized files** per archive;
- exactly **22 manifest entries** per archive;
- every manifest SHA-256 and byte size verified;
- exact locked V4 train / validation / test fingerprints;
- counts = **4,230 / 1,015 / 1,227**;
- 64×64 RGB, batch 8, seed 42;
- ImageNet DenseNet121 with official DenseNet `preprocess_input`;
- same light augmentation policy used in the fair baseline study;
- no test generator and no test image bytes;
- saved predictions independently reproduce accuracy, Macro F1, weighted F1, class metrics, confusion matrices and probability metrics;
- official checkpoint metadata matches the minimum-validation-loss epoch;
- fine-tuned models contain only weighted `conv5_*` DenseNet backbone layers as trainable;
- all BatchNormalization layers remain frozen.

## Candidate results

| Candidate | Macro F1 | Accuracy | Errors | Checkpoint | Params | GFLOPs |
|---|---:|---:|---:|---:|---:|---:|
| DN121-FROZEN | 0.841378 | 0.837438 | 165 | 24 | 7,333,316 | 0.463144 |
| DN121-FT-LR00001 | **0.928949** | **0.927094** | **74** | **26** | **7,333,316** | **0.463144** |
| DN121-FT-LR00003 | 0.916341 | 0.914286 | 87 | 14 | 7,333,316 | 0.463144 |
| DN121-FT-LR00010 | 0.924982 | 0.923153 | 78 | 13 | 7,333,316 | 0.463144 |

Ranking:
1. `DN121-FT-LR00001`
2. `DN121-FT-LR00010`
3. `DN121-FT-LR00003`
4. `DN121-FROZEN`

Winner vs runner:
- ΔMacro F1 = **+0.003967**
- Δaccuracy = **+0.003941**
- exact McNemar p = **0.665**
- paired bootstrap ΔMacro F1 95% CI = **[-0.008818, 0.017190]**

Therefore the winner is selected by the frozen validation rule, but there is **no statistical-superiority claim** over `DN121-FT-LR00010`.

## Global candidate statistics

Cochran Q:
- Q = **128.076923**
- df = **3**
- p = **1.404e-27**

**3/6** exact McNemar comparisons remained significant after Holm correction. These significant comparisons are driven by the frozen model versus fine-tuned models.

## Training dynamics of the selected model

- checkpoint epoch = **26**
- epochs run = **41**
- minimum validation loss = **0.360369**
- validation accuracy at official checkpoint = **0.927094**
- highest transient validation accuracy = **0.931035** at epoch **40**
- training accuracy at official checkpoint = **0.969267**
- train–validation accuracy gap = **0.042174**
- LR at official checkpoint = **0.00000500**
- final LR = **0.00000125**

The official checkpoint remains **minimum validation loss**, not the later maximum-accuracy epoch.

## Comparison with existing locked baselines on the same V4 validation set

| Model | Macro F1 | Accuracy | Errors | Params | GFLOPs |
|---|---:|---:|---:|---:|---:|
| Custom CNN | **0.968770** | **0.968473** | **32** | **691,940** | **0.041879** |
| ResNet50 | 0.935192 | 0.933990 | 67 | 24,145,668 | 0.630654 |
| DenseNet121 selected | 0.928949 | 0.927094 | 74 | 7,333,316 | 0.463144 |

DenseNet121 vs ResNet50:
- ΔMacro F1 = **-0.006243**
- exact McNemar p = **0.489**
- paired bootstrap ΔMacro F1 95% CI = **[-0.022865, 0.010135]**

There is no statistically supported validation difference between the selected DenseNet121 and ResNet50.

DenseNet121 vs custom CNN:
- ΔMacro F1 = **-0.039821**
- exact McNemar p = **4.303e-07**
- paired bootstrap ΔMacro F1 95% CI = **[-0.055500, -0.024896]**

The validation evidence strongly favors the custom CNN.

## Efficiency

Relative to the custom CNN, DenseNet121 uses:
- **10.60×** more parameters;
- **11.06×** more analytical GFLOPs.

Relative to DenseNet121, ResNet50 uses:
- **3.29×** more parameters;
- **1.36×** more GFLOPs.

## Decision

**SELECT / LOCK `DN121-FT-LR00001`.**

No DenseNet121 V4 test is allowed yet.

## Next step

Repeat the locked winner across the exact same 10 prespecified seeds:

`42, 84061, 83758, 96248, 82571, 87287, 60968, 7722, 79231, 50875`

No best-seed selection is permitted. After stability, use the **original development seed-42 checkpoint** for the one-time DenseNet121 V4 final test.
