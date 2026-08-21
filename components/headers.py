import streamlit as st


# NOTE ON INDENTATION
# -------------------
# Every markdown string in this file is built on ONE line.
# Streamlit runs textwrap.dedent() on markdown, which strips
# only the *common* indent — so a multi-line HTML block that
# is indented deeper than its container ends up four spaces
# in, and Markdown renders it as a code block instead of HTML.
# That is the bug that printed raw <b> tags on your footers.
# Single-line strings cannot hit it.


def page_header(title, subtitle, icon="", eyebrow=None):
    """Banded page header with an accent spine."""

    label = eyebrow or title

    st.markdown(
        '<div class="sda-header">'
        f'<div class="sda-header__eyebrow">{label}</div>'
        f'<h1 class="sda-header__title">{title}</h1>'
        f'<p class="sda-header__sub">{subtitle}</p>'
        '</div>',
        unsafe_allow_html=True
    )


def section(title, note=None):
    """Small section heading with a hairline rule."""

    extra = (
        f'<p class="sda-header__sub" style="font-size:.85rem;'
        f'margin-top:.35rem;">{note}</p>'
        if note else ""
    )

    st.markdown(
        '<div style="margin:2rem 0 1rem 0;padding-bottom:.5rem;'
        'border-bottom:1px solid var(--rule);">'
        f'<div class="sda-header__eyebrow" style="margin-bottom:0;">'
        f'{title}</div>{extra}</div>',
        unsafe_allow_html=True
    )


def footer(tagline="Analyze · Visualize · Understand"):
    """Shared page footer. Replaces the raw-HTML blocks."""

    st.markdown(
        '<div class="sda-footer">'
        '<div class="sda-footer__rule"></div>'
        '<p class="sda-footer__mark">Smart Data Analyzer</p>'
        f'<p class="sda-footer__tag">{tagline}</p>'
        '</div>',
        unsafe_allow_html=True
    )
