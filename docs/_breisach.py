"""Build the public reading page for the commissioners' letter from Breisach, 18 August 1634."""
import json
import re
from html import escape

SCAN = "https://www.digitale-sammlungen.de/en/view/bsb00116454?page=697"


def _paragraphs(part):
    return [re.sub(r"\*(\w+)\*", r"<em>\1</em>", escape(p.strip())).replace("[?", "[?&#8288;")
            for p in part.strip().split("\n\n")]


def build(root, docs, page, crumbs, repo):
    folder = root / "breisach-1634"
    source = f"{repo}/tree/main/breisach-1634"
    c = json.loads((folder / "counts.json").read_text())
    read, total = c["cipher_words"] - c["holes"], c["cipher_words"]
    spanish, english = (folder / "reading.md").read_text().split("## Spanish reading", 1)[1].split("## English translation", 1)
    pairs = "\n".join(
        f'<div class="two"><div><h3 class="vh">Spanish</h3><p lang="es">{a}</p></div>'
        f'<div><h3 class="vh">English</h3><p>{b}</p></div></div>'
        for a, b in zip(_paragraphs(spanish), _paragraphs(english), strict=True))

    title = "The empty stores of Breisach, 1634"
    desc = ("A letter partly in cipher from the fortress of Breisach on the Rhine, 18 August 1634: the order to inspect the "
            "stores, the council that resisted it, and how little was found.")
    body = f"""{crumbs.format(f'<a href="{source}">Key and method</a>')}
<header class="masthead">
  <p class="eyebrow">Two commissioners to an unnamed lord · Breisach, 18 August 1634 · Munich, Bayerische Staatsbibliothek, Clm 10406, no. 215</p>
  <h1>{title}</h1>
  <p class="standfirst">{desc}</p>
  <span class="status">Substantially deciphered · {read} of {total} cipher words read</span>
</header>

<section class="wide">
  <h2>Overview</h2>
  <p>In August 1634 two commissioners at Breisach, one signing in Italian and one in Spanish, told the council that they had orders from His Highness to inspect the whole fortress. Nobody would support them. The inspection was an insult, the members said, and the townspeople would lay in no more food if it might be taken from them. The Statthalter threatened to ask for a passport and go.</p>
  <p>The search found forty <em>somas</em> of wine and a little grain. They suspect that the rest had been sold, or hidden and brought out little by little. There was meat, at least: a raid near Colmar had just brought in 515 cows. The letter goes on to the quarrel over the money they had charge of, the jealousies among the chief men, and the news that the French had taken La Mothe and the Rhinegrave was close by.</p>
  <p>Most of the people are hidden behind code numbers and signs, which are printed as they stand: [204], [99], [#]. Nobody has found the list that would name them. A word in square brackets with a question mark is damaged, or spelled otherwise, and the word printed is the one the sense wants; [...] is lost, often in the binding. A word followed by * has a sign that can be read in two ways. The Italian signature is <em>Ant. Christanell</em>, perhaps with a final <em>o</em>; the other has not been read.</p>
</section>

<section class="wide">
  <h2>The letter</h2>
  <div class="two" aria-hidden="true"><h3>Spanish</h3><h3>English</h3></div>
{pairs}
</section>

<section class="wide">
  <h2>The cipher</h2>
  <p>Numbers stand for letters and for syllables, and a dot underneath changes the value: 20 is <em>e</em>, but 20 with a dot is <em>na</em>. Both lists run in alphabetical order. Names have numbers above a hundred, or a sign of their own.</p>
  <p>Craig Vander Galien first transcribed the letter and recovered most of the key, for <a href="https://github.com/dbourdeau/cyphersolver/pull/1866">Cyphersolver</a>, in December 2026. Many of the dotted 2s had been taken for 7s; once they are put right the order of the table shows, and the letter can be read.</p>
  <p><a href="{SCAN}">Images at the Bayerische Staatsbibliothek</a> · <a href="{source}">Key, transcription and full notes</a></p>
</section>"""
    (docs / "breisach-reading.html").write_text(page(title, desc, body))
