import streamlit as st


# Tone is assigned by what the number means, not at random.
# Counts read azure, problems read gold or coral, clean
# results read teal.

_TONE_RULES = [
    (("missing", "null", "nan", "empty"), "gold"),
    (("duplicate", "error", "outlier", "invalid"), "coral"),
    (("memory", "size", "usage", "bytes"), "violet"),
    (("row", "record", "entry", "count"), "azure"),
    (("column", "field", "feature", "variable"), "sky"),
    (("clean", "valid", "unique", "complete"), "teal"),
]

_FALLBACK = ["azure", "sky", "gold", "teal", "violet", "coral"]


def _tone_for(title):
    """Pick a tone from the label's meaning, stably."""

    key = str(title).lower()

    for words, tone in _TONE_RULES:
        if any(word in key for word in words):
            return tone

    # Deterministic fallback — same label always same colour,
    # across reruns and across pages.
    index = sum(ord(char) for char in key) % len(_FALLBACK)

    return _FALLBACK[index]


def metric_card(title, value, emoji="", unit=None, tone=None):
    """Coloured readout card.

    emoji is accepted for backward compatibility with existing
    calls and is not rendered.
    """

    tone = tone or _tone_for(title)

    # Split a trailing unit out of "22.8 KB" so the number
    # stays dominant and the unit sits back.
    text = str(value)

    if unit is None and " " in text:
        head, tail = text.rsplit(" ", 1)

        if tail.isalpha():
            text, unit = head, tail

    suffix = (
        f'<span class="sda-metric__unit">{unit}</span>'
        if unit else ""
    )

    st.markdown(
        f'<div class="sda-metric sda-metric--{tone}">'
        f'<span class="sda-metric__label">{title}</span>'
        f'<p class="sda-metric__value">{text}{suffix}</p>'
        f'</div>',
        unsafe_allow_html=True
    )


def stat_row(pairs):
    """Render a dict of label -> value as evenly spaced cards."""

    items = list(pairs.items())

    columns = st.columns(len(items))

    for column, (label, value) in zip(columns, items):

        with column:
            metric_card(label, value)
