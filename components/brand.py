"""Brand and home-page building blocks.

IMPORTANT — why every HTML string here is assembled with
"".join([...]) instead of a triple-quoted block:

Streamlit runs textwrap.dedent() on markdown, which strips only
the *common* indent. A triple-quoted HTML block indented deeper
than its container ends up four spaces in, and Markdown renders
four-space-indented lines as a CODE BLOCK — which is exactly
what printed raw <b> tags on the old footers. Joining a list of
stripped strings makes that failure impossible.
"""

import streamlit as st


# =========================================================
# LOGO MARK
# =========================================================

def logo_svg(size=100):
    """Ascending bars under a rising trend line, gold marker at
    the peak. Inline SVG: sharp at any size, no file load, and
    it inherits the theme palette directly."""

    return "".join([
        f'<svg viewBox="0 0 100 100" width="{size}" '
        f'height="{size}" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Smart Data Analyzer" '
        'style="display:block;">',

        '<defs>',
        '<linearGradient id="sdaTile" x1="0" y1="0" x2="1" y2="1">',
        '<stop offset="0%" stop-color="#122A52"/>',
        '<stop offset="55%" stop-color="#0B1C3C"/>',
        '<stop offset="100%" stop-color="#061223"/>',
        '</linearGradient>',
        '<linearGradient id="sdaEdge" x1="0" y1="0" x2="1" y2="1">',
        '<stop offset="0%" stop-color="#2878BD"/>',
        '<stop offset="60%" stop-color="#70B0E0"/>',
        '<stop offset="100%" stop-color="#FCB714"/>',
        '</linearGradient>',
        '<linearGradient id="sdaA" x1="0" y1="1" x2="0" y2="0">',
        '<stop offset="0%" stop-color="#1B4F8C"/>',
        '<stop offset="100%" stop-color="#2878BD"/>',
        '</linearGradient>',
        '<linearGradient id="sdaB" x1="0" y1="1" x2="0" y2="0">',
        '<stop offset="0%" stop-color="#2878BD"/>',
        '<stop offset="100%" stop-color="#70B0E0"/>',
        '</linearGradient>',
        '<linearGradient id="sdaC" x1="0" y1="1" x2="0" y2="0">',
        '<stop offset="0%" stop-color="#70B0E0"/>',
        '<stop offset="100%" stop-color="#C4E2F7"/>',
        '</linearGradient>',
        '</defs>',

        '<rect x="2" y="2" width="96" height="96" rx="24" '
        'fill="url(#sdaTile)" stroke="url(#sdaEdge)" '
        'stroke-width="2"/>',

        '<line x1="22" y1="75" x2="78" y2="75" stroke="#24528F" '
        'stroke-width="2" stroke-linecap="round"/>',

        '<rect x="24" y="52" width="13" height="23" rx="3.5" '
        'fill="url(#sdaA)"/>',
        '<rect x="43.5" y="40" width="13" height="35" rx="3.5" '
        'fill="url(#sdaB)"/>',
        '<rect x="63" y="28" width="13" height="47" rx="3.5" '
        'fill="url(#sdaC)"/>',

        '<polyline points="30.5,46 50,34 69.5,22" fill="none" '
        'stroke="#FCB714" stroke-width="2.6" '
        'stroke-linecap="round" stroke-linejoin="round"/>',

        '<circle cx="69.5" cy="22" r="5.2" fill="#040A15"/>',
        '<circle cx="69.5" cy="22" r="4" fill="#FCB714"/>',
        '</svg>',
    ])


# =========================================================
# SIDEBAR LOCKUP
# =========================================================

def sidebar_brand():
    """Compact mark-plus-wordmark for the sidebar.

    Called once at module level in app.py so it appears on
    every page, not only Home.
    """

    with st.sidebar:

        st.markdown(
            "".join([
                '<div class="sda-brand">',
                f'<div class="sda-brand__mark">{logo_svg(38)}</div>',
                '<div class="sda-brand__text">',
                '<span class="sda-brand__name">Smart Data Analyzer</span>',
                '<span class="sda-brand__kicker">Analytics Workbench</span>',
                '</div>',
                '</div>',
            ]),
            unsafe_allow_html=True
        )


# =========================================================
# HOME HERO
# =========================================================

def hero(tagline, chips=None):
    """Hero for the empty state.

    The mark and the wordmark appear here ONCE. The previous
    layout rendered a banner image that already contained the
    title, then repeated the same title as an st.title directly
    underneath it.
    """

    strip = ""

    if chips:
        strip = "".join(
            ['<div class="sda-hero__chips">'] +
            [f'<span class="sda-chip">{item}</span>' for item in chips] +
            ['</div>']
        )

    st.markdown(
        "".join([
            '<div class="sda-hero">',
            '<div class="sda-hero__glow"></div>',
            f'<div class="sda-hero__mark">{logo_svg(94)}</div>',
            '<h1 class="sda-hero__title">Smart Data '
            '<span class="sda-hero__accent">Analyzer</span></h1>',
            f'<p class="sda-hero__tagline">{tagline}</p>',
            strip,
            '</div>',
        ]),
        unsafe_allow_html=True
    )


def hero_compact(rows, columns, missing):
    """Slimmer hero once a dataset is loaded."""

    state = "clean" if missing == 0 else f"{missing:,} gaps to review"

    st.markdown(
        "".join([
            '<div class="sda-hero sda-hero--compact">',
            f'<div class="sda-hero__mark">{logo_svg(52)}</div>',
            '<div class="sda-hero__body">',
            '<h1 class="sda-hero__title sda-hero__title--sm">'
            'Dataset loaded</h1>',
            '<p class="sda-hero__tagline sda-hero__tagline--sm">',
            f'{rows:,} rows · {columns:,} columns · {state}',
            '</p>',
            '</div>',
            '</div>',
        ]),
        unsafe_allow_html=True
    )


# =========================================================
# WORKFLOW STEPS
# =========================================================

def steps(items):
    """Numbered process strip.

    Numbers are used here because this genuinely is a sequence:
    you cannot clean before you upload. Where order carries no
    meaning, use features() instead.

    items: list of (title, description) tuples.
    """

    cells = []

    for index, (title, description) in enumerate(items, start=1):

        cells.append("".join([
            '<div class="sda-step">',
            f'<span class="sda-step__num">{index:02d}</span>',
            f'<h4 class="sda-step__title">{title}</h4>',
            f'<p class="sda-step__desc">{description}</p>',
            '</div>',
        ]))

    st.markdown(
        '<div class="sda-steps">' + "".join(cells) + '</div>',
        unsafe_allow_html=True
    )


# =========================================================
# FEATURE CARDS
# =========================================================

def features(items):
    """Capability grid.

    items: list of (tone, title, description) tuples, where
    tone is azure, sky, gold, teal, coral or violet.
    """

    cells = []

    for tone, title, description in items:

        cells.append("".join([
            f'<div class="sda-feature sda-feature--{tone}">',
            '<span class="sda-feature__bar"></span>',
            f'<h4 class="sda-feature__title">{title}</h4>',
            f'<p class="sda-feature__desc">{description}</p>',
            '</div>',
        ]))

    st.markdown(
        '<div class="sda-features">' + "".join(cells) + '</div>',
        unsafe_allow_html=True
    )
