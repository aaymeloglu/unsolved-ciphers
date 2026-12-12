"""Markup the page modules share."""
import html

SKIP = '<a class="skip" href="#main">Skip to content</a>'
CRUMBS = '<nav class="crumbs screen-only" aria-label="Breadcrumb"><a href="index.html">Unsolved ciphers</a> / {}</nav>'
# Column header for the row labels of a reading table, for screen readers only.
LINE_TH = '<th scope="col"><span class="vh">Line</span></th>'


def in_english(passage, *notes):
    """Mark an editor's English note that stands inside a passage in another language."""
    for note in notes:
        passage = passage.replace(note, f'<span lang="en">{note}</span>')
    return passage


def region(label):
    """Attributes of a box that scrolls sideways: a named region the keyboard can reach."""
    return f'role="region" aria-label="{html.escape(label, quote=True)}" tabindex="0"'


def scroll(label, table):
    """A wide table set in the page as before, scrolling in its own box on a narrow screen."""
    return f'<div class="scroll plain" {region(label)}>{table}</div>'
