"""Build the Moray page from the transcription, current manuscript assessment,
Scots/English reading and evidence notes. Experimental key artifacts stay separate."""
from collections import Counter
import html
import json
import re

from _parts import LINE_TH, in_english, scroll


def build(root, docs, page, crumbs, repo):
    folder = root / "moray-1568"
    key = {k: v for k, v in json.loads((folder / "key.json").read_text()).items() if not k.startswith("_")}
    lines = []
    for line in (folder / "transcription.txt").read_text().splitlines():
        if line.startswith("L"):
            tag, body = line.split(":", 1)
            lines.append((tag, [g.split() for g in body.split("|")]))
    # Present the manuscript assessment, keeping every uncertain value graded M.
    # key.json/reading.txt remain reproducible experimental artifacts, not the
    # authority for the current uncertain readings. See FRESH-MANUSCRIPT-REVIEW.md.
    for label, value, evidence in [
        ("Zz", "?", "k or t; lakkis and lattis are both attested; doubled in L3 and opens L4"),
        ("t", "?", "singleton after haill e; s (es = as) or a word-sign [as] are conjectures"),
        ("x3", "n", "curved x visually favours the n-sign; uncertain allograph"),
        ("Xs", "u", "crossed x visually favours the u-sign; uncertain allograph"),
    ]:
        key[label] = dict(value=value, grade="M", **{"from": evidence})
    key["Z2"]["from"] = "to, of; the long-stroked sign at L4.5 is not securely identified with this glyph"
    key["L4.5"] = dict(value="?", grade="M", **{"from": "long-stroked z-like sign; value and relationship to Z2 unresolved"})
    assessed_lines = []
    counts = Counter()
    for tag, groups in lines:
        position, rendered = 0, []
        for group in groups:
            letters = []
            for glyph in group:
                position += 1
                item = key["L4.5"] if (tag, position) == ("L4", 5) else key[glyph]
                value = item["value"]
                counts[item["grade"]] += 1
                letters.append(value if item["grade"] == "S" or value.startswith("[") else f"({value})")
            rendered.append("".join(letters))
        assessed_lines.append(" | ".join(rendered))
    readme = (folder / "README.md").read_text()
    scots = re.search(r"Divided into words:\n\n((?:> .*\n)+)", readme).group(1)
    english = re.search(r"\n\n((?:> The allowing.*\n)(?:> .*\n)*)", readme).group(1)
    q = lambda blk: html.escape(" ".join(l[2:] for l in blk.strip().splitlines()))
    conjecture = readme.split("## The proposed ending\n", 1)[1].split("## The cipher", 1)[0]
    proposed_quotes = re.findall(r"^> (.+)$", conjecture, re.M)
    open_pts = readme.split("## Open points")[1].split("## Failure log")[0]
    items = re.findall(r"^- (.*?)(?=^- |\Z)", open_pts, re.S | re.M)

    def md(s):
        s = html.escape(s.strip().replace("\n", " "))
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

    rows = "".join(
        f"<tr><th scope=\"row\">{tag}</th><td class=\"ct\">{html.escape(' | '.join(' '.join(g) for g in groups))}</td>"
        f"<td>{html.escape(rd)}</td></tr>"
        for (tag, groups), rd in zip(lines, assessed_lines))
    keyrows = "".join(
        f"<tr><td><code>{html.escape(k)}</code></td><td>{html.escape(v['value'])}</td><td>{v['grade']}</td><td>{html.escape(v['from'])}</td></tr>"
        for k, v in sorted(key.items(), key=lambda kv: (kv[1]['grade'], kv[0])))
    body = f"""{crumbs.format(f'<a href="{repo}/tree/main/moray-1568">write-up and files</a>')}
<header class="masthead">
  <p class="eyebrow">Partial · ending unresolved · 18 September 2026</p>
  <h1>Regent Moray to John Wood, 13 July 1568</h1>
  <p class="standfirst">The cipher postscript of a letter from the Regent of Scotland to his secretary at Elizabeth's court, BL Add MS 32091 f. 213v (DECODE R8345), read from the page image. A simple substitution with a few homophones and word-signs, in Scots, with word spacing.</p>
</header>
<section>
  <h2>Cipher and partial reading</h2>
  <p>Unread signs are left as question marks, among them the fifth sign of line 4, which may or may not be an o. Each sign has a label (<code>Zh</code>, <code>xd</code> and so on); <code>|</code> is a gap the scribe left; <code>[..]</code> a word-sign; <code>(..)</code> an uncertain sign.</p>
  {scroll("Transcription and reading", f'<table class="reading"><thead><tr>{LINE_TH}<th>Transcription</th><th>Reading</th></tr></thead><tbody>{rows}</tbody></table>')}
  <blockquote lang="sco">{in_english(q(scots), "[seven signs unresolved]")}</blockquote>
  <blockquote>{q(english)}</blockquote>
  <p>Mary was moved from Carlisle to Bolton on 13–15 July 1568, the date of the letter; Lord Fleming was back in Scotland in arms by 21 August. The two person-signs are read as the Queen from context only.</p>
</section>
<section>
  <h2>A possible ending</h2>
  <blockquote lang="sco">{html.escape(proposed_quotes[0])}</blockquote>
  <blockquote>{html.escape(proposed_quotes[1])}</blockquote>
  <p>By shape the last word is <code>?nau?is</code>. With k for the first sign and o for the fifth it comes out <strong>knauois</strong>. <em>Knauis</em> (knows) needs the fifth sign left out, and nothing shows that it was cancelled or is a null, though it does differ from the ordinary o-signs. Reading <em>es</em> (as) needs a value for a sign that occurs only once.</p>
  <p>The Dictionary of the Older Scottish Tongue (DOST) attests both <a href="https://dsl.ac.uk/entry/dost/lat_v_2">lattis</a> and <a href="https://dsl.ac.uk/entry/dost/lak_v">lakkis</a>, as well as <a href="https://dsl.ac.uk/entry/dost/as_adv_conj">es</a> and <a href="https://dsl.ac.uk/entry/dost21033">knauis</a>, so each is a possible word here.</p>
  <p>The <a href="{repo}/blob/main/moray-1568/FRESH-MANUSCRIPT-REVIEW.md">manuscript review</a> compares the signs one by one. An <a href="{repo}/blob/main/moray-1568/ONLINE-SOURCES.md">archive search</a> found no key and no other text in this cipher. The Historical Manuscripts Commission's Sixth Report (1877), p. 638, records seven cipher papers among the Earl of Moray's papers. The documents chosen for that report are in Box 45 of the family archive (NRAS217), so that is the place to start; whether the cipher papers are there is not known.</p>
</section>
<section>
  <h2>Glyph values and uncertainties</h2>
  <p>Of the 134 signs in the reading, {counts['S']} have values fixed by the cipher text itself (S in the table), {counts['M']} are uncertain (M) and {counts['I']} is inferred (I). No key or contemporary decipherment is known. The John Wood → Cecil line on the decipherer's specimen sheet Add MS 4136 f. 33 uses the same signs with a different key. The <a href="{repo}/blob/main/moray-1568/README.md#method-and-what-the-controls-say">method notes</a> give the statistical tests.</p>
  {scroll("Glyph values", f'<table class="key"><thead><tr><th>Glyph</th><th>Value</th><th>Grade</th><th>Evidence</th></tr></thead><tbody>{keyrows}</tbody></table>')}
</section>
<section>
  <h2>Open points</h2>
  <ul>{''.join(f'<li>{md(i)}</li>' for i in items)}</ul>
</section>
<section>
  <h2>Sources and files</h2>
  <p>British Library, Add MS 32091 ff. 213–214 (images not in the public domain, so not shown here). DECODE <a href="https://de-crypt.org/decrypt-web/RecordsView/8345">R8345</a>. Satoshi Tomokiyo, <a href="https://cryptiana.web.fc2.com/code/unsolved.htm">Unsolved Historical Ciphers</a>, "Moray-Wood Cipher (1568)". Joseph Bain, <em>Calendar of the State Papers relating to Scotland and Mary, Queen of Scots</em>, vol. ii (1900), for the Wood → Cecil crib (no. 804) and Fleming's movements (no. 775). The <a href="{repo}/tree/main/moray-1568">repository</a> has the transcription, the key and the method.</p>
</section>"""
    (docs / "moray-reading.html").write_text(page(
        "Moray to Wood, 1568",
        "The cipher postscript of Regent Moray's letter to John Wood, 13 July 1568, read from the page image: the Queen's stay at Carlisle and the sending home of Lord Fleming have done great evil.",
        body))
