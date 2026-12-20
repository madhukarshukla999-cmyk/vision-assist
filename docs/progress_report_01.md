# Progress Report 1

**Project:** Vision-Assist: An AI-Based Wearable System for Indian Currency Recognition for the Visually Impaired
**Guide:** Dr. Arpit Jain
**Team:** Saurabh Shukla (2312140100057), Abhijeet Singh (2312140100001), Dhananjay Chaudhary (2312140100025), Madhukar Shukla (2312140100030)
**Date:** [DD Month YYYY]
**Phase:** Month 1, Requirement analysis, dataset protocol and baseline model

> Fill every `[ ... ]` before submitting. The numbers in Section 3 come from
> `results/summary.json`, which the Colab notebook produces.

## 1. Summary

The synopsis has been submitted. Development has started on the AI/ML core
(Modules 1–3). The project repository, data-handling code with unit tests, the
dataset collection protocol and a complete baseline training pipeline are in
place. The pipeline covers data loading, transfer learning on MobileNetV2,
evaluation, and TensorFlow Lite INT8 conversion. A first baseline model has
been trained on public Kaggle datasets.

## 2. Work completed

| # | Task | Module | Status |
|---|---|---|---|
| 1 | Requirement analysis and synopsis | – | Done |
| 2 | Technology stack finalised (TensorFlow/Keras, TFLite, Kotlin, ESP32-S3) | – | Done |
| 3 | Git repository and project structure set up on GitHub | – | Done |
| 4 | Dataset collection protocol: classes, conditions, file naming, split-by-note rule | 1 | Done |
| 5 | Class-label mapping, including old- and new-series ₹10/₹20/₹50/₹100 notes | 1 | Done |
| 6 | Dataset loader: duplicate removal, stratified 70/15/15 split | 1 | Done |
| 7 | Augmentation pipeline: rotation, zoom, shift, brightness, contrast | 1 | Done |
| 8 | MobileNetV2 transfer-learning training (frozen head, then fine-tuning) | 2 | Done (baseline) |
| 9 | Evaluation: accuracy, per-class precision/recall, confusion matrix | 2 | Done (baseline) |
| 10 | Confidence-threshold selection on the validation set | 4 | Done (baseline) |
| 11 | TFLite INT8 post-training quantisation and accuracy check | 3 | Done (baseline) |
| 12 | Unit tests for label mapping, dataset split, duplicate removal and decision logic (16 tests, all passing) | 6 | Done |
| 13 | Team photo collection of our own INR dataset | 1 | [Started / Not started] |

## 3. Baseline results

Trained on public Kaggle datasets (`omkarshinde23/indian-currency-notes`,
`abhaysharma01702/indian-currency-dataset`) on Google Colab (NVIDIA T4).

| Item | Value |
|---|---|
| Images (train / val / test) | [ ] / [ ] / [ ] |
| Epochs (frozen + fine-tune) | [ ] + [ ] |
| Test accuracy, Keras float model | [ ]% |
| Test accuracy, TFLite INT8 model | [ ]% |
| Accuracy drop from quantisation | [ ] percentage points (target < 1) |
| TFLite INT8 model size | [ ] MB (target 2–4 MB) |
| Chosen confidence threshold | [ ] |

Per-class recall (target ≥ 90% for every class):

| ₹10 | ₹20 | ₹50 | ₹100 | ₹200 | ₹500 |
|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Figures (attach from `results.zip`): training curves (`training_curves.png`),
confusion matrix (`confusion_matrix.png`), sample images (`samples.png`).

**Observations:** [Write 2–3 lines after looking at the confusion matrix. For
example: which pairs are confused, whether ₹200 vs ₹500 is a problem, what the
wrong images in `mistakes.png` have in common.]

**Limitation:** these public datasets may contain several photos of the same
physical note in both train and test, so this score is likely optimistic. The
final evaluation will use our own photos, split by physical note.

## 4. Issues identified and actions

| Issue | Action |
|---|---|
| Old-series ₹10/₹20/₹50/₹100 notes are still in circulation and look different from new ones | Both designs included in data protocol under the same label |
| Public datasets contain no "no note" images, or only a few | Background class to be collected by the team |
| Risk of inflated test accuracy from near-duplicate photos | Exact duplicates removed. Own dataset will be split by physical note ID |
| Synopsis plays TTS on the glasses speaker, which needs phone-to-ESP32 audio streaming | Plan: synthesise speech to WAV on the phone and send it to the ESP32 for I2S playback. Bluetooth earpiece as fallback |

## 5. Plan for next period

- Collect at least 300 photos per class following the protocol, including the background class.
- Retrain on combined public data and our own data, and evaluate on our own test set only.
- Laptop prototype: webcam → classify → speak (Month 3 milestone).
- Order hardware: ESP32-S3 + OV2640, MAX98357, speaker, LiPo + TP4056.

## 6. Contribution this period

| Member | Work |
|---|---|
| Saurabh Shukla | [ ] |
| Abhijeet Singh | [ ] |
| Dhananjay Chaudhary | [ ] |
| Madhukar Shukla | [ ] |
