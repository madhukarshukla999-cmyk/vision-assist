"""Build notebooks/01_train_baseline.ipynb.

The notebook copies src/*.py into Colab with %%writefile cells, so it runs on
its own (no git clone needed) and always uses the same tested code as src/.

Run:  python tools/build_notebook.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "01_train_baseline.ipynb"

cells = []


def md(text):
    cells.append(("markdown", text.strip("\n")))


def code(text):
    cells.append(("code", text.strip("\n")))


md("""
# Vision-Assist, Notebook 01: baseline currency classifier

This notebook trains the first version of the Vision-Assist model. It covers
Modules 1-3 of the synopsis in their simplest form:

1. Download a public Indian currency dataset and look at it.
2. Split it into train / validation / test sets.
3. Train MobileNetV2 with transfer learning (frozen, then fine-tuned).
4. Measure accuracy, per-class recall and the confusion matrix.
5. Choose the confidence threshold.
6. Convert to TensorFlow Lite INT8 and check that accuracy holds.

**Before you start:** `Runtime > Change runtime type > T4 GPU`, then
`Runtime > Run all`. The whole notebook takes about 15-25 minutes.

Every code cell has a short explanation above it. Read the explanation, run the
cell, and look at the output before moving on.
""")

md("""
## 1. Setup

TensorFlow is Google's deep-learning library. Keras is its easy-to-use layer on
top. Colab already has both installed. We check that the GPU is visible:
training on a GPU is roughly 10-30x faster than on a CPU.
""")
code("""
!pip -q install kagglehub
import os, sys, json
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf

print("TensorFlow", tf.__version__)
print("GPU:", tf.config.list_physical_devices("GPU") or "NONE - switch the runtime to T4 GPU")
os.makedirs("src", exist_ok=True)
os.makedirs("results", exist_ok=True)
""")

md("""
The next cells write our project's Python files into Colab. These are the same
files as `src/` in the GitHub repo, where they have unit tests.

- `labels.py`: the 7 classes and folder-name matching.
- `dataset.py`: find images, remove duplicates, split into train/val/test.
- `decision.py`: the confidence rule that decides what the user hears.
""")
for name in ["labels.py", "dataset.py", "decision.py"]:
    source = (ROOT / "src" / name).read_text().rstrip("\n")
    code(f"%%writefile src/{name}\n{source}")

code("""
sys.path.insert(0, "src")
from labels import CLASS_NAMES, SPOKEN_EN
from dataset import find_images, remove_duplicates, split_items, count_by_label
from decision import decide
print("Classes:", CLASS_NAMES)
""")

md("""
## 2. Get the data

We start with public datasets from Kaggle so we can train today. Our own photos
(taken with the team's phones and later the glasses camera) will be added in
Month 2, because the model must work on images like the ones it will really see.

`find_images` reads the class from each image's folder name. Folders we don't
use (coins, the withdrawn 2000 note) are skipped. The table below shows which
folder became which label, so you can check that the mapping is right.

If a download fails with a login error, add your Kaggle username and key in
Colab's **Secrets** panel (key icon on the left) as `KAGGLE_USERNAME` and
`KAGGLE_KEY`, then run the cell again.
""")
code("""
import kagglehub
from collections import Counter
from pathlib import Path

DATASETS = [
    "omkarshinde23/indian-currency-notes",
    "abhaysharma01702/indian-currency-dataset",
]

def show_folders(root, items):
    per_folder = Counter((str(Path(p).parent.relative_to(root)), label) for p, label in items)
    for (folder, label), n in sorted(per_folder.items()):
        print(f"   {folder:<55} -> {label:<10} {n} images")

all_items = []
for ds in DATASETS:
    try:
        root = kagglehub.dataset_download(ds)
    except Exception as e:
        print("Could not download", ds, "->", e)
        continue
    items = find_images(root)
    print(f"\\n{ds}: {len(items)} usable images")
    show_folders(root, items)
    all_items += items

print("\\nTotal before cleaning:", len(all_items))
""")

md("""
### Clean the data

Two problems to remove before training:

- **Exact duplicates.** If the same photo is in both train and test, the test
  score is inflated. This is called *data leakage*.
- **Files TensorFlow can't read.** One broken file would crash training.
""")
code("""
all_items, removed = remove_duplicates(all_items)
print("Removed", removed, "exact duplicate files")

readable = []
for path, label in all_items:
    try:
        tf.io.decode_image(tf.io.read_file(path), channels=3, expand_animations=False)
        readable.append((path, label))
    except Exception:
        print("Skipping unreadable file:", path)
all_items = readable

counts = count_by_label(all_items)
print("\\nImages per class:", counts)
plt.figure(figsize=(7, 3))
plt.bar(counts.keys(), counts.values())
plt.title("Images per class"); plt.ylabel("images")
plt.savefig("results/class_counts.png", bbox_inches="tight"); plt.show()
""")

md("""
**Look at the bar chart.** If one class has far fewer images, the model will
be worse at it. We correct for that later with *class weights*. If
`background` is 0, the datasets had no "no note" images. That's fine for
today, and our own data collection will add them.
""")

md("""
### What the model sees

A colour image is a grid of pixels. Each pixel has 3 numbers (red, green,
blue) from 0 to 255. A 224x224 image is a 224x224x3 array of
150,528 numbers. That array is the model's input.
""")
code("""
fig, axes = plt.subplots(2, len(CLASS_NAMES), figsize=(2.2 * len(CLASS_NAMES), 5))
for col, name in enumerate(CLASS_NAMES):
    paths = [p for p, l in all_items if l == name][:2]
    for row in range(2):
        ax = axes[row, col]; ax.axis("off")
        if row < len(paths):
            ax.imshow(plt.imread(paths[row]))
        if row == 0:
            ax.set_title(name)
plt.savefig("results/samples.png", bbox_inches="tight"); plt.show()

example = tf.io.decode_image(tf.io.read_file(all_items[0][0]), channels=3, expand_animations=False)
print("One image as an array:", example.shape, example.dtype, "min", int(tf.reduce_min(example)), "max", int(tf.reduce_max(example)))
""")

md("""
## 3. Split into train / validation / test

- **train (70%)**: the model learns from these.
- **validation (15%)**: checked after every epoch to see whether the model is
  improving on images it hasn't learnt from. Also used to choose the threshold.
- **test (15%)**: used once, at the very end. This is the number we report.

The split is *stratified* (each class keeps the same proportions) and uses a
fixed seed, so it is identical every time we run the notebook.

**Limitation to mention in the report:** public datasets often contain several
photos of the same physical note. Those can land in both train and test, which
makes the score optimistic. Our own dataset will record a note ID so we can
split by physical note.
""")
code("""
splits = split_items(all_items, val_fraction=0.15, test_fraction=0.15, seed=42)
for name in ("train", "val", "test"):
    print(f"{name:<5} {len(splits[name]):>5} images", count_by_label(splits[name]))
""")

md("""
## 4. Input pipeline and augmentation

`tf.data` loads images in batches of 32, resizes them to 224x224 (the size
MobileNetV2 expects) and feeds them to the GPU.

**Augmentation** makes random changes to training images every epoch:
rotation (notes can be upside down), zoom, shifts, brightness and contrast.
The model never sees exactly the same image twice, so it has to learn what a
₹100 note looks like instead of memorising particular photos. Memorising is
called **overfitting**.

We do **not** mirror-flip images, because a real note is never seen mirrored.
Augmentation is applied only to the training set. Validation and test images
stay unchanged so they measure real performance.
""")
code("""
IMG_SIZE = 224
BATCH = 32
AUTOTUNE = tf.data.AUTOTUNE
label_index = {name: i for i, name in enumerate(CLASS_NAMES)}

def load_image(path, label):
    image = tf.io.decode_image(tf.io.read_file(path), channels=3, expand_animations=False)
    image = tf.image.resize(image, (IMG_SIZE, IMG_SIZE))
    image.set_shape((IMG_SIZE, IMG_SIZE, 3))
    # Keep as uint8 (1 byte per number) so the cache uses 4x less memory.
    return tf.cast(tf.clip_by_value(tf.round(image), 0, 255), tf.uint8), label

augment = tf.keras.Sequential([
    tf.keras.layers.RandomRotation(0.5, fill_mode="constant"),  # up to 180 degrees
    tf.keras.layers.RandomZoom((-0.2, 0.2)),
    tf.keras.layers.RandomTranslation(0.1, 0.1),
    tf.keras.layers.RandomBrightness(0.3, value_range=(0, 255)),
    tf.keras.layers.RandomContrast(0.3),
])

def make_ds(items, training):
    paths = [p for p, _ in items]
    labels = [label_index[l] for _, l in items]
    ds = tf.data.Dataset.from_tensor_slices((paths, labels))
    ds = ds.map(load_image, num_parallel_calls=AUTOTUNE).cache()
    if training:
        ds = ds.shuffle(len(paths), seed=42, reshuffle_each_iteration=True)
    ds = ds.batch(BATCH).map(lambda x, y: (tf.cast(x, tf.float32), y))  # float32, 0..255
    if training:
        ds = ds.map(lambda x, y: (tf.clip_by_value(augment(x, training=True), 0, 255), y),
                    num_parallel_calls=AUTOTUNE)
    return ds.prefetch(AUTOTUNE)

train_ds = make_ds(splits["train"], training=True)
train_ds_plain = make_ds(splits["train"], training=False)  # for INT8 calibration later
val_ds = make_ds(splits["val"], training=False)
test_ds = make_ds(splits["test"], training=False)

# Show 8 augmented versions of training images.
images, labels = next(iter(train_ds))
plt.figure(figsize=(12, 3))
for i in range(8):
    plt.subplot(1, 8, i + 1); plt.axis("off")
    plt.imshow(images[i].numpy().astype("uint8")); plt.title(CLASS_NAMES[int(labels[i])])
plt.savefig("results/augmented.png", bbox_inches="tight"); plt.show()
""")

md("""
**Class weights.** If ₹500 has twice as many images as ₹10, the model gets
more practice on ₹500. A class weight makes each mistake on a rare class count
more, which balances this out.
""")
code("""
train_counts = count_by_label(splits["train"])
present = {k: v for k, v in train_counts.items() if v > 0}
total = sum(present.values())
class_weight = {label_index[k]: total / (len(present) * v) for k, v in present.items()}
print({CLASS_NAMES[i]: round(w, 2) for i, w in class_weight.items()})
""")

md("""
## 5. Build the model: transfer learning with MobileNetV2

Training a vision model from scratch needs millions of images. **Transfer
learning** avoids that. MobileNetV2 was already trained by Google on ImageNet
(1.4 million photos, 1000 kinds of objects). Its layers already detect edges,
textures, shapes and patterns. We keep those layers and add a small new
**head** that maps those features to our 7 classes.

- `Rescaling`: changes pixels from 0..255 to -1..1, the range MobileNetV2 was trained on.
  Putting it inside the model means the Android app can pass raw pixels.
- `base.trainable = False`: **freeze** MobileNetV2. Only the head learns at first.
- `GlobalAveragePooling2D`: averages each of the 1280 feature maps into one number.
- `Dropout(0.3)`: randomly switches off 30% of those numbers during training, which reduces overfitting.
- `Dense(7, softmax)`: outputs 7 probabilities that add up to 1.

Look at the summary: only about 9,000 of the ~2.3 million parameters are trainable.
""")
code("""
base = tf.keras.applications.MobileNetV2(
    input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=False, weights="imagenet")
base.trainable = False

inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
x = tf.keras.layers.Rescaling(1 / 127.5, offset=-1)(inputs)
x = base(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.3)(x)
outputs = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x)
model = tf.keras.Model(inputs, outputs)

model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
              loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.summary(show_trainable=True)
""")

md("""
## 6. Train the head (frozen base)

An **epoch** is one pass over all training images. After each epoch Keras
prints training accuracy and validation accuracy (`val_accuracy`).

- Both going up: the model is learning.
- Training accuracy going up while `val_accuracy` stays flat or drops: it is
  overfitting.

`EarlyStopping` stops training when validation loss stops improving and keeps
the best version of the model.
""")
code("""
early_stop = tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=3, restore_best_weights=True)
history = model.fit(train_ds, validation_data=val_ds, epochs=10,
                    class_weight=class_weight, callbacks=[early_stop])
""")

md("""
## 7. Fine-tune (unfreeze the top of MobileNetV2)

Now we unfreeze the last 30 layers of MobileNetV2 so they can adapt to
banknote details such as numerals, colours and portrait position. We use a
learning rate 100x smaller (`1e-5`). Large updates would destroy the useful
ImageNet features. That failure is called *catastrophic forgetting*.
""")
code("""
base.trainable = True
for layer in base.layers[:-30]:
    layer.trainable = False

model.compile(optimizer=tf.keras.optimizers.Adam(1e-5),
              loss="sparse_categorical_crossentropy", metrics=["accuracy"])
history_ft = model.fit(train_ds, validation_data=val_ds, epochs=8,
                       class_weight=class_weight, callbacks=[early_stop])
""")
code("""
acc = history.history["accuracy"] + history_ft.history["accuracy"]
val_acc = history.history["val_accuracy"] + history_ft.history["val_accuracy"]
loss = history.history["loss"] + history_ft.history["loss"]
val_loss = history.history["val_loss"] + history_ft.history["val_loss"]
switch = len(history.history["accuracy"])

fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4))
a1.plot(acc, label="train"); a1.plot(val_acc, label="validation"); a1.set_title("Accuracy")
a2.plot(loss, label="train"); a2.plot(val_loss, label="validation"); a2.set_title("Loss")
for a in (a1, a2):
    a.axvline(switch - 0.5, color="gray", linestyle="--", label="start fine-tuning")
    a.set_xlabel("epoch"); a.legend()
plt.savefig("results/training_curves.png", bbox_inches="tight"); plt.show()
""")

md("""
## 8. Evaluate on the test set

Now we use the test set for the first time.

- **Accuracy**: the fraction of test images classified correctly.
- **Recall** for a class: of all real ₹200 notes, the fraction the model
  called ₹200. The synopsis target is ≥90% for every class.
- **Precision** for a class: of everything the model *called* ₹200, the
  fraction that really was ₹200.
- **Confusion matrix**: rows are the true class, columns the predicted class.
  The diagonal holds correct answers. Anything off the diagonal is a mistake,
  so check the ₹200/₹500 and ₹10/₹20 cells.
""")
code("""
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

y_true, y_prob = [], []
for images, labels in test_ds:
    y_prob.append(model.predict_on_batch(images))
    y_true.append(labels.numpy())
y_true = np.concatenate(y_true); y_prob = np.concatenate(y_prob)
y_pred = y_prob.argmax(axis=1)

test_accuracy = float((y_pred == y_true).mean())
print(f"Test accuracy: {test_accuracy:.2%}\\n")
report = classification_report(y_true, y_pred, labels=list(range(len(CLASS_NAMES))),
                               target_names=CLASS_NAMES, zero_division=0, output_dict=True)
print(classification_report(y_true, y_pred, labels=list(range(len(CLASS_NAMES))),
                            target_names=CLASS_NAMES, zero_division=0))

cm = confusion_matrix(y_true, y_pred, labels=list(range(len(CLASS_NAMES))))
ConfusionMatrixDisplay(cm, display_labels=CLASS_NAMES).plot(cmap="Blues", colorbar=False)
plt.title("Confusion matrix (test set)")
plt.savefig("results/confusion_matrix.png", bbox_inches="tight"); plt.show()
""")

md("""
### Look at the mistakes

Seeing *which* images fail tells you what data to collect next: dark photos,
folded notes, a particular side of the note, and so on.
""")
code("""
wrong = np.where(y_pred != y_true)[0][:12]
print(len(np.where(y_pred != y_true)[0]), "wrong out of", len(y_true))
if len(wrong):
    plt.figure(figsize=(15, 4))
    for k, i in enumerate(wrong):
        plt.subplot(2, 6, k + 1); plt.axis("off")
        plt.imshow(plt.imread(splits["test"][i][0]))
        plt.title(f"true {CLASS_NAMES[y_true[i]]}\\npred {CLASS_NAMES[y_pred[i]]} ({y_prob[i].max():.2f})", fontsize=9)
    plt.savefig("results/mistakes.png", bbox_inches="tight"); plt.show()
""")

md("""
## 9. Choose the confidence threshold

The app only speaks a denomination when the top probability is at least the
**threshold**. Otherwise it says "please hold the note closer".

- Higher threshold: fewer wrong answers, but more "try again" messages.
- Lower threshold: fewer retries, but more wrong answers.

For a blind user, a confidently wrong "five hundred" is much worse than a
retry. We choose the threshold on the **validation** set, so the test set stays
untouched, and pick the lowest one where wrong answers stay under 1%.
""")
code("""
def probabilities(ds):
    yt, yp = [], []
    for images, labels in ds:
        yp.append(model.predict_on_batch(images)); yt.append(labels.numpy())
    return np.concatenate(yt), np.concatenate(yp)

def threshold_table(yt, yp, thresholds=(0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95)):
    rows = []
    conf, pred = yp.max(axis=1), yp.argmax(axis=1)
    for t in thresholds:
        answered = conf >= t
        wrong_spoken = (answered & (pred != yt)).mean()
        acc_answered = (pred[answered] == yt[answered]).mean() if answered.any() else float("nan")
        rows.append((t, answered.mean(), acc_answered, wrong_spoken))
    print(f"{'threshold':>9} {'answered':>9} {'acc when answered':>18} {'wrong answers':>14}")
    for t, a, acc, w in rows:
        print(f"{t:>9.2f} {a:>9.1%} {acc:>18.1%} {w:>14.1%}")
    return rows

val_true, val_prob = probabilities(val_ds)
print("Validation set:")
rows = threshold_table(val_true, val_prob)
ok = [r for r in rows if r[3] <= 0.01]
THRESHOLD = float(ok[0][0]) if ok else 0.95
print("\\nChosen threshold:", THRESHOLD)

print("\\nTest set with that threshold:")
_ = threshold_table(y_true, y_prob, thresholds=(THRESHOLD,))
print("\\nExample decision:", decide(list(y_prob[0]), threshold=THRESHOLD),
      "| true label:", CLASS_NAMES[y_true[0]])
""")

md("""
## 10. Convert to TensorFlow Lite INT8

The Keras model stores each weight as a 32-bit float. **INT8 quantisation**
stores each weight as an 8-bit integer instead. The file becomes about 4x
smaller and runs faster on phones, usually with a very small accuracy loss.

To choose the integer ranges, the converter runs some real images through the
model. These are the *representative dataset* (calibration data). We then
re-check accuracy on the test set to make sure it dropped by less than 1%
(the synopsis target).
""")
code("""
model.save("results/vision_assist_float.keras")
model.export("results/saved_model")

def representative_data():
    for images, _ in train_ds_plain.take(10):
        for i in range(images.shape[0]):
            yield [images[i:i + 1]]

converter = tf.lite.TFLiteConverter.from_saved_model("results/saved_model")
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.representative_dataset = representative_data
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
converter.inference_input_type = tf.uint8   # the app passes raw 0..255 pixels
converter.inference_output_type = tf.uint8
tflite_model = converter.convert()

with open("results/vision_assist_int8.tflite", "wb") as f:
    f.write(tflite_model)
float_mb = sum(f.stat().st_size for f in Path("results/saved_model").rglob("*") if f.is_file()) / 1e6
int8_mb = len(tflite_model) / 1e6
print(f"Float SavedModel: {float_mb:.1f} MB   INT8 TFLite: {int8_mb:.1f} MB")
""")
code("""
interpreter = tf.lite.Interpreter(model_content=tflite_model)
interpreter.allocate_tensors()
inp = interpreter.get_input_details()[0]
out = interpreter.get_output_details()[0]
in_scale, in_zero = inp["quantization"]
out_scale, out_zero = out["quantization"]

def tflite_predict(image):
    q = image if in_scale == 0 else image / in_scale + in_zero
    q = np.clip(np.round(q), 0, 255).astype(np.uint8)
    interpreter.set_tensor(inp["index"], q[None])
    interpreter.invoke()
    raw = interpreter.get_tensor(out["index"])[0].astype(np.float32)
    return raw if out_scale == 0 else (raw - out_zero) * out_scale

tflite_pred = []
for images, _ in test_ds:
    for image in images.numpy():
        tflite_pred.append(tflite_predict(image).argmax())
tflite_accuracy = float((np.array(tflite_pred) == y_true).mean())
print(f"Keras float accuracy: {test_accuracy:.2%}")
print(f"TFLite INT8 accuracy: {tflite_accuracy:.2%}")
print(f"Accuracy drop:        {(test_accuracy - tflite_accuracy) * 100:.2f} percentage points")
""")

md("""
## 11. Save the results for the progress report

This writes `results/summary.json` and downloads `results.zip`. The zip holds
the plots, the confusion matrix, the TFLite model and `labels.txt`. Copy the
numbers from `summary.json` into the progress report.
""")
code("""
with open("results/labels.txt", "w") as f:
    f.write("\\n".join(CLASS_NAMES))

summary = {
    "tensorflow_version": tf.__version__,
    "datasets": DATASETS,
    "images_per_split": {k: len(v) for k, v in splits.items()},
    "images_per_class": count_by_label(all_items),
    "epochs_frozen": len(history.history["accuracy"]),
    "epochs_finetune": len(history_ft.history["accuracy"]),
    "test_accuracy_float": round(test_accuracy, 4),
    "test_accuracy_tflite_int8": round(tflite_accuracy, 4),
    "per_class_recall": {n: round(report[n]["recall"], 4) for n in CLASS_NAMES if report[n]["support"] > 0},
    "confidence_threshold": THRESHOLD,
    "tflite_int8_size_mb": round(int8_mb, 2),
}
with open("results/summary.json", "w") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))

!cd results && zip -qr ../results.zip . -x "saved_model/*"
from google.colab import files
files.download("results.zip")
""")


def to_cell(kind, text):
    lines = text.split("\n")
    source = [line + "\n" for line in lines[:-1]] + [lines[-1]]
    cell = {"cell_type": kind, "metadata": {}, "source": source}
    if kind == "code":
        cell.update({"execution_count": None, "outputs": []})
    return cell


notebook = {
    "cells": [to_cell(k, t) for k, t in cells],
    "metadata": {
        "accelerator": "GPU",
        "colab": {"provenance": [], "gpuType": "T4"},
        "kernelspec": {"display_name": "Python 3", "name": "python3"},
        "language_info": {"name": "python"},
    },
    "nbformat": 4,
    "nbformat_minor": 0,
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n")
print(f"Wrote {OUT} ({len(cells)} cells)")
