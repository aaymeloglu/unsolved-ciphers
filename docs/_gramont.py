"""Build the public reading page for Gramont's two cipher letters from Rome, 20 May 1530."""
import json
import re
from html import escape

from _parts import scroll

GALLICA = "https://gallica.bnf.fr/ark:/12148/btv1b9059991d"
LETTERS = [
    ("no21", "To Villandry", "No. 21, f. 29", "f31", "A separate article for the King, kept from the Pope"),
    ("no22", "To the King", "No. 22, ff. 30–30v", "f32", "How to use the Pope while Florence is besieged"),
]
ALPHABET = "abcdefghilmnopqrstvxz"


def _blocks(path):
    raw = path.read_text()
    fr = raw.split("## French reading", 1)[1].split("## English translation", 1)[0]
    en = raw.split("## English translation", 1)[1]
    return [[escape(b.strip()).replace("[?", "[?&#8288;") for b in part.strip().split("\n\n")] for part in (fr, en)]


def _key(folder):
    """How many signs stand for each letter, from the two key files."""
    values = {}
    for name in ("key.tsv", "key-corrections.tsv"):
        for line in (folder / name).read_text().splitlines():
            if line and not line.startswith(("#", "label\t")):
                label, value = line.split("\t")[:2]
                values[label] = value
    letters = {a: sum(v == a for v in values.values()) for a in ALPHABET}
    return letters, sum(v == "" for v in values.values())


def build(root, docs, page, crumbs, repo):
    folder = root / "gramont-1530"
    source = f"{repo}/tree/main/gramont-1530"
    rows, sections, total, read_total = [], [], 0, 0
    for name, to, number, view, subject in LETTERS:
        c = json.loads((folder / "letters" / name / "counts.json").read_text())
        total += c["cipher_words"]
        read_total += c["read"]
        share = f'{c["read"]} of {c["cipher_words"]} ({100 * c["read"] / c["cipher_words"]:.1f}%)'
        rows.append(f'<tr><th scope="row"><a href="#{name}">{to}</a></th><td>{number}</td><td>{c["signs"]:,}</td>'
                    f'<td>{share}</td><td>{escape(subject)}</td></tr>')
        fr, en = _blocks(folder / "letters" / name / "reading.md")
        pairs = "\n".join(
            f'<div class="two"><div><h3 class="vh">French</h3><p lang="fr">{a}</p></div>'
            f'<div><h3 class="vh">English</h3><p>{b}</p></div></div>'
            for a, b in zip(fr, en, strict=True))
        sections.append(
            f'<section class="wide" id="{name}"><h2>{to}, 20 May 1530</h2>'
            f'<p>{escape(subject)}. <a href="{GALLICA}/{view}.item">BnF, français 2980, {number[0].lower() + number[1:]}</a> · '
            f'{share} cipher words read.</p>'
            f'<div class="two" aria-hidden="true"><h3>French</h3><h3>English</h3></div>{pairs}</section>')

    overview = scroll(
        "The two letters",
        '<table><thead><tr><th scope="col">Letter</th><th scope="col">Manuscript</th><th scope="col">Signs</th>'
        '<th scope="col">Words read</th><th scope="col">Subject</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>')
    letters, nulls = _key(folder)
    most = max(letters.values())
    richest = " and ".join(f"<em>{a}</em>" for a, n in letters.items() if n == most)

    title = "The Pope, the King and besieged Florence, 1530"
    desc = ("Two letters in cipher from Gabriel de Gramont, Francis I's ambassador in Rome, written on 20 May 1530 "
            "while an imperial and papal army besieged Florence.")
    body = f"""{crumbs.format(f'<a href="{source}">Key and method</a>')}
<header class="masthead">
  <p class="eyebrow">Gabriel de Gramont, bishop of Tarbes · Rome, 20 May 1530 · BnF, français 2980, nos. 21 and 22</p>
  <h1>{title}</h1>
  <p class="standfirst">{desc}</p>
  <span class="status">Substantially deciphered · {read_total} of {total} cipher words read</span>
</header>

<section class="wide">
  <h2>Overview</h2>
  <p>In May 1530 the troops of Charles V and Pope Clement VII had been besieging the Florentine republic since the autumn. Gramont tells the King that his other letters of that day were written to content someone else, and that the Pope should go on thinking France will do as he likes. Open help to the people he names with a single sign would lose the Pope entirely. The Pope had even declared that he would go to Avignon; Gramont did not believe it, unless the declaration of the liberty of Florence were in the King's hands. He advises either holding the town outright or helping the same people in secret behind good words.</p>
  <p>The letter to the secretary Jean Breton, seigneur de Villandry, covers a separate article meant for the King. Gramont had shown the Pope his long letters to put him out of suspicion, but not this one. The letter to the King may be that article.</p>
  <p>The sign for the people to be helped, a long bar with two uprights, stands three times in the two letters. The Florentines fit every place, but no other source gives its meaning, so it is printed as [?Florentins]. Every word in square brackets is uncertain: the signs are cut off, unknown, or spell something else, and the word printed is the one the sense wants. The exception is [et], twice, in the letter to the King: the signs give it, but the sentence does not need it. A bare [...] is a sign that has not been read.</p>
  {overview}
</section>

{"".join(sections)}

<section class="wide">
  <h2>The cipher</h2>
  <p>Each letter of the alphabet has several signs, up to {most} for {richest}; {nulls} further signs mean nothing, and single signs stand for <em>et</em>, <em>con</em>, the Pope and the Emperor. There are no spaces between words. George Lasry recovered the cipher in 2023 from another of Gramont's letters, Satoshi Tomokiyo tabulated part of it from a letter with its decipherment, and <a href="https://cryptiana.web.fc2.com/code/francis.htm">Tomokiyo</a> noted that it would open these two.</p>
  <p>Twenty-four of the signs read here are missing from their tables, and two have a further or different value. Seventeen of these were found in letters that the recipient's clerk deciphered between the lines (français 3019 and 3040). Nine are fixed only by the words of the letter to the King; if they are set aside, 327 of its 439 words still read, and 126 of the 132 in the letter to Villandry. The letter to Villandry also has six words with a sign that is worn or easily confused with another; the shape of one was confirmed by eye.</p>
  <p><a href="{GALLICA}">Images on Gallica</a> · <a href="{source}">Key, transcriptions and full notes</a></p>
</section>"""
    (docs / "gramont-reading.html").write_text(page(title, desc, body))
