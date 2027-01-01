"""Build the public reading page for the letter about Prospero da Camogli, 22 April, probably 1479."""
import re
from html import escape


def _paragraphs(path):
    text = "\n".join(line for line in path.read_text().splitlines() if not line.startswith("#"))
    text = text.split("do not give.\n", 1)[-1]
    return [re.sub(r"\[?&lt;(\w+)&gt;\]?", r"[<em>\1</em>]", escape(p.strip(), quote=False))
            for p in text.strip().split("\n\n")]


def build(root, docs, page, crumbs, repo):
    folder = root / "sforza-r5430"
    source = f"{repo}/tree/main/sforza-r5430"
    pairs = "\n".join(
        f'<div class="two"><div><h3 class="vh">Italian</h3><p lang="it">{a}</p></div>'
        f'<div><h3 class="vh">English</h3><p>{b}</p></div></div>'
        for a, b in zip(_paragraphs(folder / "reading_r5430.md"), _paragraphs(folder / "translation_r5430.md"), strict=True))

    title = "Prospero da Camogli slips away, 1479"
    desc = ("A letter wholly in cipher from the Sforza archive in Milan, dated 22 April and probably of 1479: a diplomat has gone "
            "off against the emperor’s will, and must be discredited in France before he gets there.")
    body = f"""{crumbs.format(f'<a href="{source}">Key and method</a>')}
<header class="masthead">
  <p class="eyebrow">An unnamed agent to an unnamed lord · 22 April, probably 1479 · Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597, no. 130</p>
  <h1>{title}</h1>
  <p class="standfirst">{desc}</p>
  <span class="status">Deciphered · 270 of 298 cipher words read</span>
</header>

<section class="wide">
  <h2>Overview</h2>
  <p>Prospero Schiaffino, called da Camogli, had been Francesco Sforza’s envoy to the future Louis XI. Francesco’s son drove him out of Milan, and he went over to the emperor Frederick III. In this letter he has set out for Constance and Berne, left his baggage in an abbey a mile down the road, and gone off against the emperor’s will. The writer expects him in France, full of bitter words.</p>
  <p>The remedy is to get in first. The ambassador in France is to report what Prospero has said about the ruler there: that he is unstable and never keeps a promise. The letter closes with a warning of a plot to split a league and punish its members one by one, and a proverb: strength united is greater than the same strength dispersed.</p>
  <p>The letter has no year. Early in 1479 the pope sent Prospero to the emperor to settle a dispute over the bishopric of Constance, and the journey fits that spring. The place, <em>Gret[z]</em>, would then be Graz.</p>
  <p>Ten signs stand for names and titles, and are shown by their shape: [<em>flag</em>], [<em>rings</em>]. [<em>flag</em>] is the title of the person addressed, and [<em>Aloop</em>] the ruler in France, who would be Louis XI. [<em>rings</em>] may be the Swiss. Other square brackets mark letters that are damaged, missing or uncertain.</p>
</section>

<section class="wide">
  <h2>The letter</h2>
  <div class="two" aria-hidden="true"><h3>Italian</h3><h3>English</h3></div>
{pairs}
</section>

<section class="wide">
  <h2>The cipher</h2>
  <p>Each letter has between one and four signs, many of them like Greek letters, and the words run together without a break. No key is known. The values were worked out from this one letter, by looking for the alphabet that turns its 1,277 signs into the most natural Italian. Either half of the letter gives almost the same alphabet on its own.</p>
  <p><a href="https://de-crypt.org/decrypt-web/RecordsView/5430">Image at DECODE, with a login</a> · <a href="{source}">Key, transcription and full notes</a></p>
</section>"""
    (docs / "sforza-reading.html").write_text(page(title, desc, body))
