"""Build the public reading page for the six letters from Graz, March and April 1479."""
import re
from html import escape

LETTERS = [
    ("r5427", "16 March, probably to Cicco Simonetta", 127),
    ("r5428", "16 March, to the duke and duchess of Milan", 128),
    ("r5425", "28 March, to Cicco Simonetta", 125),
    ("r5426", "28 March, to the duke and duchess of Milan", 126),
    ("r5429", "22 April, to the duke and duchess of Milan", 129),
    ("r5430", "22 April, to Cicco Simonetta", 130),
]


def _paragraphs(path):
    text = "\n".join(line for line in path.read_text().splitlines() if not line.startswith("#"))
    return [re.sub(r"\[?&lt;(\w+)&gt;\]?", r"[<em>\1</em>]", escape(p.strip(), quote=False)).replace("{", "").replace("}", "")
            for p in text.strip().split("\n\n")]


def build(root, docs, page, crumbs, repo):
    folder = root / "sforza-r5430"
    source = f"{repo}/tree/main/sforza-r5430"

    def letter(name, head, number):
        pairs = "\n".join(
            f'<div class="two"><div><h4 class="vh">Italian</h4><p lang="it">{a}</p></div>'
            f'<div><h4 class="vh">English</h4><p>{b}</p></div></div>'
            for a, b in zip(_paragraphs(folder / f"reading_{name}.md"), _paragraphs(folder / f"translation_{name}.md"), strict=True))
        return f"""<section class="wide" id="{name}">
  <h2>{head}</h2>
  <p>No. {number} · <a href="https://de-crypt.org/decrypt-web/RecordsView/{name[1:]}">image at DECODE, with a login</a></p>
  <div class="two" aria-hidden="true"><h3>Italian</h3><h3>English</h3></div>
{pairs}
</section>"""

    title = "Milan’s man at the emperor’s court, 1479"
    desc = ("Six letters wholly in cipher from the Sforza archive in Milan. A secret agent in Graz reports how the pope’s envoys, "
            "and one Prospero da Camogli, try to turn the emperor against the duke of Milan.")
    body = f"""{crumbs.format(f'<a href="{source}">Key and method</a>')}
<header class="masthead">
  <p class="eyebrow">An unnamed agent to the rulers of Milan and Cicco Simonetta · Graz, 16 March to 22 April 1479 · Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597, nos. 125 to 130</p>
  <h1>{title}</h1>
  <p class="standfirst">{desc}</p>
  <span class="status">Deciphered · 3,245 of 3,411 cipher words read · first key and partial readings by Prabal Gupta</span>
</header>

<section class="wide">
  <h2>Overview</h2>
  <p>In the spring of 1479 Milan was ruled by Bona of Savoy for her young son Gian Galeazzo Sforza, with the secretary Cicco Simonetta at her side. The pope and the king of Naples were at war with her allies, and the Swiss threatened her from the north. Everyone wanted the emperor Frederick III, who could grant the duchy of Milan to someone else. The writer, a subject of Savoy, came to Graz half in secret to keep him friendly.</p>
  <p>He found a sick emperor and a court that “seems to me a hermitage and not a prince’s court”. He also found an unexpected friend. The bishop of Forlì, who was there as the pope’s legate, dictated the emperor’s letters telling the Swiss to stop, and hoped for an abbey in return.</p>
  <p>The villain of the letters is Prospero da Camogli, a Genoese diplomat who had served the Sforza, been imprisoned by them and wanted 111,000 ducats for it. He urged the emperor to lend his banners to the Swiss and make himself master of Italy. Frederick replied that a newly made bishop should not go looking for wars, and that he would not put the imperial banners in the hands of peasants. In April Prospero left his baggage in an abbey a mile from Graz and vanished. He was next expected in France, and the last letter asks Simonetta to have him discredited there before he arrives.</p>
  <p>One sign often stands for a whole name or title. The Italian shows such signs by their shape, as in [<em>bars</em>] for the emperor and [<em>zeta</em>] for the duchess. The English gives the name in square brackets where the letters make it clear. Other square brackets mark letters that are damaged, missing or uncertain.</p>
</section>

{chr(10).join(letter(*x) for x in LETTERS)}

<section class="wide">
  <h2>The cipher</h2>
  <p>Each letter of the alphabet has between one and six signs, many of them like Greek letters, and the words run together without a break. No key is known. The values were worked out from the last letter alone, by looking for the alphabet that turns its 1,277 signs into the most natural Italian. The same alphabet then read the other five. Each of those, solved on its own, gives almost the same alphabet again.</p>
  <p>Prabal Gupta was the first to break this cipher. He published <a href="https://github.com/prabal-rje/branicki-1757/tree/main/sforza-1597">a key and partial readings of all six letters</a> in November 2026. The key here was found separately.</p>
  <p><a href="{source}">Key, transcriptions and full notes</a></p>
</section>"""
    (docs / "sforza-reading.html").write_text(page(title, desc, body))
