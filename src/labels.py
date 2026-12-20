"""Class labels for Vision-Assist and mapping from dataset folder names to labels.

Public datasets name their folders differently ("10", "Rs_10", "ten_rupees",
"500_new", "Background", "invalid" ...). `folder_to_label` turns any of these
into one of our fixed class names, or None if the folder is not a class we use
(for example coins, the withdrawn 2000 note, or "train"/"test" folders).
"""

import re

# Order matters: index i in the model output means CLASS_NAMES[i].
CLASS_NAMES = ["background", "10", "20", "50", "100", "200", "500"]

# What the phone will say for each class.
SPOKEN_EN = {
    "10": "ten rupees",
    "20": "twenty rupees",
    "50": "fifty rupees",
    "100": "one hundred rupees",
    "200": "two hundred rupees",
    "500": "five hundred rupees",
}

_BACKGROUND_WORDS = ("background", "invalid", "no_note", "nonote", "negative", "none", "other")

# Longest phrases first so "twohundred" is not read as "hundred".
_NUMBER_WORDS = [
    ("twothousand", "2000"),
    ("fivehundred", "500"),
    ("twohundred", "200"),
    ("onehundred", "100"),
    ("hundred", "100"),
    ("twenty", "20"),
    ("fifty", "50"),
    ("ten", "10"),
]


def folder_to_label(folder_name):
    """Return a class name from CLASS_NAMES for a folder name, or None to skip it."""
    name = folder_name.lower()
    compact = re.sub(r"[^a-z0-9]", "", name)

    if any(word.replace("_", "") in compact for word in _BACKGROUND_WORDS):
        return "background"

    # Whole numbers only: "100" must not match "10".
    numbers = re.findall(r"\d+", name)
    if numbers:
        value = str(int(numbers[0]))
        return value if value in CLASS_NAMES else None

    for word, value in _NUMBER_WORDS:
        if word in compact:
            return value if value in CLASS_NAMES else None
    return None
