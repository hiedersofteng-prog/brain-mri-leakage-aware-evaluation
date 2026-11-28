# DenseNet121 V4 Fair-Comparison Protocol

## Objective

Create a leakage-controlled, publication-grade DenseNet121 baseline that is directly comparable with the locked custom CNN and ResNet50 pathways.

## Primary fairness controls

- Dataset: exact locked V4.
- Train / validation / test counts: 4,230 / 1,015 / 1,227.
- Input: 64×64 RGB.
- Class order: glioma, meningioma, notumor, pituitary.
- Training augmentation: rotation 5°, zoom 0.05, brightness 0.9–1.1, horizontal flip.
- No class weighting.
- No oversampling or undersampling.
- Global batch size: 8.
- Development seed: 42.
- Checkpoint within each run: minimum validation loss.
- Candidate selection: validation Macro F1 first, validation accuracy second.
- Test image bytes: prohibited during development.
- DenseNet121 preprocessing: official Keras DenseNet `preprocess_input`.

## Architecture

DenseNet121, ImageNet pretrained, `include_top=False`.

Classifier head:

`GlobalAveragePooling2D → Dense256 → LeakyReLU → Dropout0.5 → Dense128 → LeakyReLU → Dropout0.5 → Softmax4`

Dense layers use L2=0.001.

## Prespecified candidates

- `DN121-FROZEN`
- `DN121-FT-LR00001`: fine-tune `conv5_*`, BN frozen, Adam 1e-5.
- `DN121-FT-LR00003`: same, Adam 3e-5.
- `DN121-FT-LR00010`: same, Adam 1e-4.

All fine-tuning candidates branch from exactly the same shared warm-up best checkpoint.

## Why 64×64

This is the primary fair benchmark because the final custom CNN and ResNet50 comparison used 64×64 input. A higher-resolution DenseNet121 experiment would answer a different question and should be treated as a separately declared sensitivity analysis.

## After development

1. Audit all four candidate ZIPs.
2. Lock the validation winner.
3. Repeat the locked winner over the exact same 10 prespecified seeds:
   42, 84061, 83758, 96248, 82571, 87287, 60968, 7722, 79231, 50875.
4. No best-seed selection.
5. After stability, evaluate the original development seed-42 DenseNet121 checkpoint exactly once on V4 test.
6. Compare final custom CNN, ResNet50 and DenseNet121 on the same 1,227 test images.


## Implementation fix V1.1
The trainability audit now checks only layers that actually contain trainable variables.
This prevents Keras `InputLayer` from being falsely reported as a fine-tuned backbone layer
after model reload. The training protocol itself is unchanged: only weighted `conv5_*`
DenseNet backbone layers are fine-tuned, and all BatchNormalization layers remain frozen.
