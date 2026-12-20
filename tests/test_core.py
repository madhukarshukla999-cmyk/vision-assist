import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dataset import count_by_label, find_images, remove_duplicates, split_items
from decision import FALLBACK_MESSAGE, NO_NOTE_MESSAGE, decide
from labels import CLASS_NAMES, folder_to_label


@pytest.mark.parametrize(
    "folder, expected",
    [
        ("10", "10"),
        ("100", "100"),
        ("Rs_200", "200"),
        ("500_new", "500"),
        ("Twenty", "20"),
        ("two_hundred", "200"),
        ("fifty rupees", "50"),
        ("Background", "background"),
        ("invalid", "background"),
        ("2000", None),
        ("1", None),
        ("train", None),
    ],
)
def test_folder_to_label(folder, expected):
    assert folder_to_label(folder) == expected


def make_dataset(root, per_class=20):
    for folder in ["10", "Rs_100", "500", "Background", "2000"]:
        d = root / "train" / folder
        d.mkdir(parents=True)
        for i in range(per_class):
            (d / f"img{i}.jpg").write_bytes(b"x")
        (d / "notes.txt").write_text("not an image")


def test_find_images_labels_and_skips(tmp_path):
    make_dataset(tmp_path)
    counts = count_by_label(find_images(tmp_path))
    assert counts["10"] == 20
    assert counts["100"] == 20
    assert counts["background"] == 20
    assert sum(counts.values()) == 80  # 2000 folder and .txt files skipped


def test_split_is_stratified_disjoint_and_repeatable(tmp_path):
    make_dataset(tmp_path)
    items = find_images(tmp_path)
    splits = split_items(items, seed=1)

    sets = [{p for p, _ in splits[k]} for k in ("train", "val", "test")]
    assert not (sets[0] & sets[1]) and not (sets[0] & sets[2]) and not (sets[1] & sets[2])
    assert sum(len(s) for s in sets) == len(items)
    assert count_by_label(splits["test"])["10"] == 3  # 15% of 20
    assert split_items(items, seed=1) == splits


def test_remove_duplicates(tmp_path):
    a, b, c = tmp_path / "a.jpg", tmp_path / "b.jpg", tmp_path / "c.jpg"
    a.write_bytes(b"same")
    b.write_bytes(b"same")
    c.write_bytes(b"different")
    kept, removed = remove_duplicates([(str(a), "10"), (str(b), "10"), (str(c), "20")])
    assert removed == 1
    assert [p for p, _ in kept] == [str(a), str(c)]


def probs(label, value):
    rest = (1 - value) / (len(CLASS_NAMES) - 1)
    return [value if name == label else rest for name in CLASS_NAMES]


def test_decide():
    assert decide(probs("100", 0.95)) == "one hundred rupees"
    assert decide(probs("500", 0.60)) == FALLBACK_MESSAGE
    assert decide(probs("background", 0.99)) == NO_NOTE_MESSAGE
    with pytest.raises(ValueError):
        decide([1.0])
