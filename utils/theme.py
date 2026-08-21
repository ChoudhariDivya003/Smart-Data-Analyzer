"""Chart theme for Smart Data Analyzer — "Meridian".

Plotly and Matplotlib never see styles/style.css, so the same
tokens are declared here. Call apply_theme() once in app.py.
"""

import plotly.graph_objects as go
import plotly.io as pio


# =========================================================
# TOKENS — keep in sync with styles/style.css :root
# =========================================================

ABYSS = "#040A15"
PANEL = "#0B1C3C"
RULE = "#16305C"
RULE_HI = "#24528F"

TEXT = "#E6E6E6"
MUTED = "#93AACB"
DIM = "#5E7BA3"

AZURE = "#2878BD"
SKY = "#70B0E0"
GOLD = "#FCB714"
TEAL = "#16C79A"
CORAL = "#FF7B72"
VIOLET = "#A78BFA"

MONO = "IBM Plex Mono, SF Mono, Consolas, monospace"
SANS = "IBM Plex Sans, -apple-system, sans-serif"


# Categorical palette. Leads with the reference dashboard's
# blue, then widens into gold and teal so charts with many
# series stay readable instead of turning into blue mush.
SEQUENCE = [
    AZURE,     # #2878BD
    GOLD,      # #FCB714
    TEAL,      # #16C79A
    SKY,       # #70B0E0
    CORAL,     # #FF7B72
    VIOLET,    # #A78BFA
    "#4ECDC4",  # aqua
    "#E4A0F7",  # orchid
]

# Single-hue ramp for magnitude (bar shading, imshow).
SEQUENTIAL = [
    [0.00, "#0B1C3C"],
    [0.25, "#1B4F8C"],
    [0.50, AZURE],
    [0.75, SKY],
    [1.00, "#C4E2F7"],
]

# Diverging ramp for correlation. Coral for negative, deep
# navy at zero, blue for positive — legible on a dark canvas
# in a way Plotly's stock RdBu is not.
DIVERGING = [
    [0.00, "#FF7B72"],
    [0.25, "#B85A63"],
    [0.50, "#0B1C3C"],
    [0.75, "#2878BD"],
    [1.00, "#9FCDEE"],
]

# Alias so pages can import a single obvious name.
HEATMAP = DIVERGING


# =========================================================
# PLOTLY TEMPLATE
# =========================================================

def _axis():

    return dict(
        gridcolor=RULE,
        gridwidth=1,
        zerolinecolor=RULE_HI,
        linecolor=RULE_HI,
        tickfont=dict(family=MONO, size=11, color=MUTED),
        title=dict(font=dict(family=MONO, size=11, color=DIM)),
        showline=True,
        ticks="outside",
        tickcolor=RULE,
        ticklen=4,
    )


def _build_template():

    return go.layout.Template(
        layout=go.Layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            colorway=SEQUENCE,
            colorscale=dict(
                sequential=SEQUENTIAL,
                diverging=DIVERGING,
            ),
            font=dict(family=SANS, size=12, color=TEXT),
            title=dict(
                font=dict(family=SANS, size=15, color="#FFFFFF"),
                x=0.01,
                xanchor="left",
                pad=dict(b=14),
            ),
            xaxis=_axis(),
            yaxis=_axis(),
            legend=dict(
                bgcolor="rgba(11,28,60,.6)",
                bordercolor=RULE,
                borderwidth=1,
                font=dict(family=MONO, size=10, color=MUTED),
            ),
            hoverlabel=dict(
                bgcolor=PANEL,
                bordercolor=AZURE,
                font=dict(family=MONO, size=11, color=TEXT),
            ),
            coloraxis=dict(
                colorbar=dict(
                    outlinewidth=0,
                    tickfont=dict(family=MONO, size=10, color=MUTED),
                    thickness=12,
                )
            ),
            margin=dict(l=58, r=26, t=56, b=48),
        )
    )


def apply_theme():
    """Register and activate the theme for every chart."""

    pio.templates["meridian"] = _build_template()
    pio.templates.default = "meridian"

    _apply_matplotlib()


# =========================================================
# MATPLOTLIB / SEABORN
# =========================================================

def _apply_matplotlib():

    try:
        import matplotlib as mpl
        from cycler import cycler

    except ImportError:
        return

    mpl.rcParams.update({
        "figure.facecolor": "none",
        "axes.facecolor": "none",
        "savefig.facecolor": "none",
        "axes.edgecolor": RULE_HI,
        "axes.labelcolor": MUTED,
        "axes.titlecolor": "#FFFFFF",
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": RULE,
        "grid.linewidth": .7,
        "text.color": TEXT,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "font.family": "monospace",
        "font.size": 10,
        "legend.frameon": False,
        "axes.prop_cycle": cycler(color=SEQUENCE),
    })
