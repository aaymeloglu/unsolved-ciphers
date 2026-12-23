"""Build the public reading page for the seven 1593-1594 Willem Lodewijk - Caspar van Ewsum letters."""
import json
import re
from html import escape

from _parts import scroll

LETTERS = [
    ("8924", "26 June 1593", "Leeuwarden", "scan 18", "https://proxy.archieven.nl/0/4D49FC55631B4CB7E0630132A8C0DAB3",
     "Reinforcements from Maurice of Nassau, demi-cannons for Ruinen and Ter Klencke, and the road by Schoonebeek"),
    ("8925", "12 July 1593", "Leeuwarden", "scan 1", "https://proxy.archieven.nl/0/4D49FC55630A4CB7E0630132A8C0DAB3",
     "Marsh guides across Twente and Drenthe, and a well by the gate"),
    ("8926", "3 August 1593 (letter 1)", "Leeuwarden", "scan 3", "https://proxy.archieven.nl/0/4D49FC55630C4CB7E0630132A8C0DAB3",
     "Rendezvous at Zwolle, guides for the road to Lingen, intelligence from the Oldambt, and artillery against enemy cavalry"),
    ("8927", "3 August 1593 (letter 2)", "No place given", "scan 19", "https://proxy.archieven.nl/0/4D49FC55631C4CB7E0630132A8C0DAB3",
     "A hidden note from Count Herman van den Bergh, and known men at Coevorden by the 11th"),
    ("8928", "28 August 1593", "Wedde", "scan 7", "https://proxy.archieven.nl/0/4D49FC5563104CB7E0630132A8C0DAB3",
     "Blocking the enemy's passage toward Groningen"),
    ("8929", "20 September 1593", "Tolbert", "scan 12", "https://proxy.archieven.nl/0/4D49FC5563154CB7E0630132A8C0DAB3",
     "Holding Gramsbergen until the enemy brings up artillery, or razing it"),
    ("8930", "3 May 1594", "Camp at Ommen", "scan 16", "https://proxy.archieven.nl/0/4D49FC5563194CB7E0630132A8C0DAB3",
     "Scouts to Emlichheim for the final convoy and forewarning Philips van Nassau"),
]

ALPHABET = [
    ("Top and left (┌)", "a", "k", "t"),
    ("Top, left and bottom (⊏)", "b", "l", "u / v"),
    ("Left and bottom (└)", "c", "m", "w"),
    ("Left, top and right (⊓)", "d", "n", "x"),
    ("Closed square (□)", "e", "o", "y"),
    ("Left, bottom and right (⊔)", "f", "p", "z"),
    ("Top and right (┐)", "g", "q", "—"),
    ("Top, right and bottom (⊐)", "h", "r", "—"),
    ("Right and bottom (┘)", "i / j", "s", "—"),
]


def _md_inline(text):
    """Render *italic* spans safely while preserving trailing word* markers for probable words."""
    escaped = escape(text)
    # Only italicize *...* spans that start at line start or after whitespace/punctuation (never word*)
    return re.sub(r"(^|[\s(\[])\*([^*\n]+?)\*(?=[\s.,;:!?)\]]|$)", r"\1<em>\2</em>", escaped)


def _split_reading(path):
    raw = path.read_text()
    nl_part = raw.split("## Dutch reading", 1)[1].split("## English translation", 1)[0]
    en_part = raw.split("## English translation", 1)[1]
    nl_blocks = [b.strip() for b in nl_part.strip().split("\n\n") if b.strip()]
    if nl_blocks and nl_blocks[0].startswith("("):
        nl_blocks = nl_blocks[1:]
    en_blocks = [b.strip() for b in en_part.strip().split("\n\n") if b.strip()]
    return nl_blocks, en_blocks


def build(root, docs, page, crumbs, repo):
    folder = root / "nassau-ewsum-1593"
    source = f"{repo}/tree/main/nassau-ewsum-1593"
    summary = json.loads((folder / "summary.json").read_text())
    letters_counts = summary["letters"]
    totals = summary["totals"]

    overview_rows = []
    sections = []
    for cid, date, place, scan, url, subtitle in LETTERS:
        c = letters_counts[cid]
        read_n = c["cipher_words"] - c["holes"]
        alt_n = read_n + c["words_read_only_with_a_second_reading"]
        pct = 100.0 * read_n / c["cipher_words"]
        overview_rows.append(
            f'<tr><th scope="row"><a href="#letter-{cid}">{escape(date)}</a></th>'
            f'<td>{escape(place)}</td>'
            f'<td><a href="{escape(url)}">{escape(scan)}</a></td>'
            f'<td>{read_n} of {c["cipher_words"]} ({pct:.1f}%)</td>'
            f'<td>{alt_n} of {c["cipher_words"]}</td>'
            f'<td>{escape(subtitle)}</td></tr>'
        )
        nl_blocks, en_blocks = _split_reading(folder / "letters" / cid / "reading.md")
        pairs = "\n".join(
            f'<div class="two">'
            f'<div><h3 class="vh">Dutch</h3><p lang="nl">{_md_inline(nl)}</p></div>'
            f'<div><h3 class="vh">English</h3><p>{_md_inline(en)}</p></div>'
            f'</div>'
            for nl, en in zip(nl_blocks, en_blocks, strict=True)
        )
        sections.append(
            f'<section class="wide" id="letter-{cid}">'
            f'<h2>{escape(date)}, {escape(place)}</h2>'
            f'<p>{escape(subtitle)}. '
            f'<a href="{escape(url)}">Groninger Archieven, 696 inv. 201, {escape(scan)}</a> · '
            f'{read_n} of {c["cipher_words"]} enciphered words read'
            f'{f" ({alt_n} with the probable ones)" if alt_n > read_n else ""}.</p>'
            f'<div class="two" aria-hidden="true"><h3>Dutch</h3><h3>English</h3></div>'
            f'{pairs}</section>'
        )

    overview_table = scroll(
        "Summary of the seven Willem Lodewijk letters to Caspar van Ewsum",
        '<table><thead><tr><th scope="col">Date</th><th scope="col">Place</th><th scope="col">Manuscript</th>'
        '<th scope="col">Words read</th><th scope="col">With probable words</th><th scope="col">Subject</th></tr></thead>'
        f'<tbody>{"".join(overview_rows)}</tbody></table>'
    )

    alpha_rows = "".join(
        f'<tr><th scope="row">{escape(cell)}</th><td>{escape(d0)}</td><td>{escape(d1)}</td><td>{escape(d2)}</td></tr>'
        for cell, d0, d1, d2 in ALPHABET
    )
    key_table = scroll(
        "The twenty-four-letter geometric alphabet from Koninklijk Huisarchief A23-311",
        '<table><thead><tr><th scope="col">Box shape</th><th scope="col">No dot</th>'
        '<th scope="col">One dot</th><th scope="col">Two dots</th></tr></thead>'
        f'<tbody>{alpha_rows}</tbody></table>'
    )

    title = "Willem Lodewijk van Nassau to Caspar van Ewsum, 1593–1594"
    desc = ("Seven enciphered military dispatches from the Stadtholder of Friesland during the campaigns around "
            "Coevorden, Drenthe and Groningen, read with the surviving key from the Koninklijk Huisarchief.")

    body = f"""{crumbs.format(f'<a href="{source}">Key and method</a>')}
<header class="masthead">
  <p class="eyebrow">Leeuwarden, Wedde, Tolbert and Ommen · June 1593 – May 1594 · Groninger Archieven 696, inv. 201</p>
  <h1>{title}</h1>
  <p class="standfirst">{desc}</p>
  <span class="status">Substantially deciphered · {totals["read_strict"]} of {totals["cipher_words"]} enciphered words read</span>
</header>

<section class="wide">
  <h2>Overview</h2>
  <p>Between June 1593 and May 1594, Willem Lodewijk, Count of Nassau and Stadtholder of Friesland, sent seven partly enciphered dispatches to Caspar van Ewsum concerning troop movements, marsh guides, intelligence from the Oldambt, the defence and demolition of Gramsbergen, and the final convoy toward Coevorden three days before its relief. None of the seven sheets carries a contemporary decipherment, and no printed edition is known. <a href="https://github.com/dbourdeau/cyphersolver/tree/main/targets/ewsum1593">Craig Vander Galien</a> read them first, for Cyphersolver, with the same key. The letter of 20 September 1593 opens with a page wholly in clear, not printed here; <a href="https://github.com/dbourdeau/cyphersolver/blob/main/targets/ewsum1593/8929.nl.md">Vander Galien&#x27;s transcription</a> has it.</p>
  <p>The original key survives in the Koninklijk Huisarchief in The Hague (A23-311, headed <em>Eusum</em> / <em>Ewsum</em>): a twenty-four-letter box-and-dot alphabet, thirty-one barred and stemmed null signs, and a nomenclator covering towns, provinces and commanders. Fifteen of the twenty-four letters differ from another only by a dot, and the clerks sometimes dropped or added one: <em>edige</em> stands for <em>enige</em>, <em>beslelt</em> for <em>bestelt</em>. Other gaps come from worn or torn paper, chiefly in the letters of September 1593 and May 1594. In the texts below, clear cursive passages are set in italics, enciphered words upright, words resting on a doubtful sign are marked with an asterisk (*), and letters supplied or changed by the editor appear in square brackets.</p>
  {overview_table}
</section>

{"".join(sections)}

<section class="wide">
  <h2>The surviving key</h2>
  <p>Koninklijk Huisarchief A23-311 preserves the alphabet, nulls and nomenclator in three contemporary copies (twenty-three of the twenty-four letters occur in these dispatches; z does not appear). Alongside the box alphabet below, seven nomenclator signs occur: a dotted circle for Groningen, a crossed circle for Coevorden, a figure 8 for artillery (<em>geschut</em>), a stemmed circle for Gramsbergen, a crossed A-shape for Emlichheim, a tilde-topped omega for Jan van der Stappen, and a two-digit number read in the key as 98 for the enemy (<em>die viandt</em>, written with an open-top cursive 8 on 3 May 1594 and counted as uncertain).</p>
  {key_table}
  <p><a href="https://www.archieven.nl/nl/zoeken?mivast=0&amp;mizig=210&amp;miadt=5&amp;miview=inv2&amp;milang=nl&amp;micode=696&amp;minr=917468&amp;miaet=1">Groninger Archieven inventory and scans</a> · <a href="{source}">Key, transcriptions and full notes</a></p>
</section>"""

    (docs / "nassau-ewsum-reading.html").write_text(page(title, desc, body))
