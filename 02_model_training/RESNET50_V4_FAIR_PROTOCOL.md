# ResNet50 V4 Fair-Comparison Protocol

## Objective
Create a defensible ResNet50 transfer-learning baseline for comparison with the already-locked custom CNN without using the V4 test result to tune ResNet50.

## Fairness controls

The primary ResNet50 comparison is intentionally **input-matched** to the custom CNN.

- Dataset: exact locked V4.
- Train / validation / test counts: 4,230 / 1,015 / 1,227.
- Input resolution: 64×64 RGB.
- Class order: glioma, meningioma, no-tumor, pituitary.
- Training augmentation: rotation 5°, zoom 0.05, brightness 0.9–1.1, horizontal flip.
- No class weighting.
- No oversampling or undersampling.
- No synthetic image duplication.
- Global batch size: 8.
- Development seed: 42.
- Checkpoint: minimum validation loss.
- Candidate selection: validation Macro F1 first, validation accuracy second.
- Test bytes: prohibited during development.
- ResNet50 preprocessing: official ImageNet `preprocess_input`, because ImageNet-pretrained weights require their native preprocessing convention.

## Architecture

ResNet50, ImageNet pretrained, `include_top=False`.

Classifier head:
`GlobalAveragePooling2D → Dense256 → LeakyReLU → Dropout0.5 → Dense128 → LeakyReLU → Dropout0.5 → Softmax4`

Dense layers use L2=0.001. The dense widths, dropout and L2 match the custom-CNN design where applicable.

## Prespecified candidate space

The candidate space is deliberately small and frozen before any ResNet50 validation result is seen:

- `R50-FROZEN`: ImageNet backbone frozen after a shared head warm-up.
- `R50-FT-LR00001`: fine-tune only `conv5_*` with Adam 1e-5.
- `R50-FT-LR00003`: same with Adam 3e-5.
- `R50-FT-LR00010`: same with Adam 1e-4.

All fine-tuning candidates branch from exactly the same warm-up best checkpoint. BatchNormalization layers remain frozen during fine-tuning because global batch size is 8.

## Why 64×64 is the primary benchmark

The custom CNN was finalized at 64×64. Using 64×64 for ResNet50 gives both models exactly the same spatial information and makes the performance–complexity comparison interpretable.

A 224×224 ResNet50 can be studied only as a **separate, predeclared secondary sensitivity analysis**. It should not replace the 64×64 primary benchmark after results are seen.

## Next steps after development

1. Audit the four candidate ZIPs.
2. Lock the ResNet50 winner using validation only.
3. Repeat the winner across the exact same 10 prespecified seeds: 42, 84061, 83758, 96248, 82571, 87287, 60968, 7722, 79231, 50875.
4. Do not select the best seed.
5. Use seed 42 as the fixed development trajectory for the final ResNet50 test, matching the custom-CNN logic.
6. Evaluate the selected ResNet50 exactly once on the V4 test.
7. Compare accuracy, Macro F1, weighted F1, class metrics, confusion matrices, NLL/Brier/ECE, parameters, GFLOPs and identically benchmarked timing.

## Important post-Task-T limitation

The custom CNN V4 test result is already known. Therefore the ResNet50 protocol must be frozen **before** ResNet50 validation/test results are inspected, and the custom-CNN test result must not be used as a target for hyperparameter changes.
