# Progress Report 1

**Project:** Vision-Assist: An AI-Based Wearable System for Indian Currency Recognition for the Visually Impaired
**Guide:** Dr. Arpit Jain
**Team:** Saurabh Shukla (2312140100057), Abhijeet Singh (2312140100001), Dhananjay Chaudhary (2312140100025), Madhukar Shukla (2312140100030)
**Date:** [DD Month YYYY]
**Phase:** Month 1, Requirement analysis, dataset protocol and baseline model

> Before submitting, fill in the date, item 13 and Section 6 (team contributions).

## 1. Summary

The synopsis has been submitted. Development has started on the AI/ML core
(Modules 1–3). The project repository, data-handling code with unit tests, the
dataset collection protocol and a complete baseline training pipeline are in
place. The pipeline covers data loading, transfer learning on MobileNetV2,
evaluation, and TensorFlow Lite INT8 conversion. A first baseline model has
been trained on 13,467 public images. It reaches 84.77% test accuracy
(83.53% after INT8 conversion, 2.74 MB), against a final target of 95%.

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

| Item | Value | Target |
|---|---|---|
| Images after cleaning (train / val / test) | 9,423 / 2,022 / 2,022 (13,467 total) | – |
| Epochs run (frozen + fine-tune) | 10 + 8 | – |
| Test accuracy, Keras float model | **84.77%** | ≥ 95% |
| Test accuracy, TFLite INT8 model | **83.53%** | – |
| Accuracy drop from quantisation | 1.24 percentage points | < 1 |
| TFLite INT8 model size | **2.74 MB** | 2–4 MB ✔ |
| Confidence threshold (chosen on validation set) | 0.90 | – |

Images per class: background 1,977; ₹10 1,857; ₹20 1,571; ₹50 1,431;
₹100 4,405; ₹200 1,032; ₹500 1,194. Class weights were used to compensate for
the larger ₹100 class.

Per-class recall on the test set (target ≥ 90% for every class):

| Background | ₹10 | ₹20 | ₹50 | ₹100 | ₹200 | ₹500 |
|---|---|---|---|---|---|---|
| 93.3% ✔ | 80.3% | 86.9% | **67.9%** | 85.3% | 92.9% ✔ | 86.0% |

Figures (attach from `results.zip`): training curves (`training_curves.png`),
confusion matrix (`confusion_matrix.png`), sample images (`samples.png`).

**Observations:**

- The complete pipeline works end to end: raw images → trained model →
  2.74 MB INT8 TFLite file ready for Android. The model size meets the target.
- Baseline test accuracy is 84.77%, below the 95% target. Only background and
  ₹200 reach the 90% per-class recall target.
- Both training stages ran for their full epoch limit (10 and 8). Early stopping
  never triggered, which means validation loss was still improving. The model is
  under-trained, and longer training is the first improvement to try.
- ₹50 is the weakest class (67.9% recall). The ₹200 vs ₹500 confusion we expected
  in the synopsis is not the main problem: ₹200 has the best recall of all notes.
- INT8 quantisation lost 1.24 percentage points, slightly over the 1-point target.
  If this persists after retraining, quantisation-aware training is the fallback.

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

- Improve the baseline: train longer (early stopping decides when to stop), unfreeze more
  MobileNetV2 layers, and study the ₹50 errors in the confusion matrix.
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
