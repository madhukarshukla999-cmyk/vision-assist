"""Find labelled images on disk and split them into train / validation / test sets.

Pure Python (no TensorFlow), so it can be unit-tested anywhere.

Why three sets?
- train: the model learns from these.
- val:   we check progress on these while training and pick settings (epochs,
         confidence threshold). The model never learns from them directly.
- test:  touched once at the end. This is the honest accuracy we report.
"""

import random
from collections import Counter
from pathlib import Path

from labels import CLASS_NAMES, folder_to_label

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}


def label_for_path(path):
    """Use the nearest parent folder that maps to a class, so both
    data/100/x.jpg and data/train/100/x.jpg work."""
    for parent in Path(path).parents:
        label = folder_to_label(parent.name)
        if label is not None:
            return label
    return None


def find_images(root):
    """Return a sorted list of (path, label) for every usable image under root."""
    items = []
    for path in sorted(Path(root).rglob("*")):
        if path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        label = label_for_path(path.relative_to(root))
        if label is not None:
            items.append((str(path), label))
    return items


def remove_duplicates(items):
    """Drop files whose bytes are identical to an earlier file.

    Public datasets often contain the same photo twice (or two datasets share
    photos). If one copy lands in train and the other in test, the model is
    tested on a photo it has already seen and the accuracy looks better than
    it really is. This is called data leakage.
    Returns (kept_items, number_removed).
    """
    import hashlib

    seen = set()
    kept = []
    for path, label in items:
        digest = hashlib.md5(Path(path).read_bytes()).hexdigest()
        if digest in seen:
            continue
        seen.add(digest)
        kept.append((path, label))
    return kept, len(items) - len(kept)


def split_items(items, val_fraction=0.15, test_fraction=0.15, seed=42):
    """Stratified split: every class keeps the same train/val/test proportions.

    A fixed seed makes the split identical every run, so results are comparable.
    """
    rng = random.Random(seed)
    by_label = {}
    for path, label in items:
        by_label.setdefault(label, []).append(path)

    splits = {"train": [], "val": [], "test": []}
    for label in sorted(by_label):
        paths = sorted(by_label[label])
        rng.shuffle(paths)
        n_test = round(len(paths) * test_fraction)
        n_val = round(len(paths) * val_fraction)
        splits["test"] += [(p, label) for p in paths[:n_test]]
        splits["val"] += [(p, label) for p in paths[n_test:n_test + n_val]]
        splits["train"] += [(p, label) for p in paths[n_test + n_val:]]
    return splits


def count_by_label(items):
    counts = Counter(label for _, label in items)
    return {name: counts.get(name, 0) for name in CLASS_NAMES}
