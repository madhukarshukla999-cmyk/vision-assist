"""Turn model output into what the user hears.

This mirrors the logic the Android app will use, so it is tested here first.
"""

from labels import CLASS_NAMES, SPOKEN_EN

FALLBACK_MESSAGE = "Could not see clearly, please hold the note closer"
NO_NOTE_MESSAGE = "No note found, please hold a note in front of the glasses"


def decide(probabilities, threshold=0.85):
    """probabilities: one number per class in CLASS_NAMES order (softmax output).

    Speak a denomination only when the model is confident. A wrong answer is
    worse than asking the user to try again.
    """
    if len(probabilities) != len(CLASS_NAMES):
        raise ValueError(f"expected {len(CLASS_NAMES)} probabilities, got {len(probabilities)}")
    best = max(range(len(probabilities)), key=lambda i: probabilities[i])
    confidence = float(probabilities[best])
    label = CLASS_NAMES[best]

    if confidence < threshold:
        return FALLBACK_MESSAGE
    if label == "background":
        return NO_NOTE_MESSAGE
    return SPOKEN_EN[label]
