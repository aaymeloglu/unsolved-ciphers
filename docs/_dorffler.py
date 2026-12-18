"""Build the Dörffler pages from their folders: the frozen transcription,
the edits, the key output and the reading and translation in each README."""
import html
import json
import re

from _parts import LINE_TH, scroll


PAGES = {
    "dorffler-1682": dict(
        out="dorffler-reading.html", paragraphs=(3, 4),
        eyebrow="Verified against the clerk’s decipherment · {read} of {words} cipher words · 9 December 2026",
        h1="Simon Dörffler to Charles XI, Kraków, 6 December 1682",
        standfirst='One page of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/100, <a href="https://sok.riksarkivet.se/bildvisning/R0003594_00303">image 303</a>, right-hand page: 27 lines, {groups} code groups. The key is applied unchanged.',
        legend="The six words in bold do not read as the cipher is written.",
        after_slips='<p>Cyphersolver\'s reviewers compared the reading with the Stockholm clerk\'s decipherment between the lines and found that it agrees (<a href="https://github.com/dbourdeau/cyphersolver/pull/1561#issuecomment-7554927442">review, 9 December 2026</a>). The clerk has <em>seyn</em>, <em>und</em> and <em>weit</em> at three of the six words that do not read.</p>',
        sources='The image is public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0). The right-hand page of image 304, later in the same despatch, was read by minimumnz for <a href="https://github.com/dbourdeau/cyphersolver/tree/main/targets/dorffler1682">Cyphersolver</a> (catalogue 1772). The transcription was made by AI; Andrew Aymeloglu read 15 doubted places from crops.',
        title="Dörffler to Charles XI, 1682",
        desc="One page of the Swedish resident Simon Dörffler's despatch from Kraków, 6 December 1682, read with the surviving original key: the Imperial ministers at Vienna give out a triple alliance of the Emperor, Sweden and Poland as concluded."),
    "dorffler-1683-03": dict(
        out="dorffler1683-03-reading.html", paragraphs=(1, 2),
        eyebrow="Verified against the clerk’s decipherment · {read} of {words} cipher words · 10 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 5 March 1683",
        standfirst='One page from the middle of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/100, <a href="https://sok.riksarkivet.se/bildvisning/R0003594_00326">image 326</a>, right-hand page: 27 cipher lines, {groups} code groups. The page begins and ends inside a word. Two values of the transcribed key, 223 and 225, are exchanged.',
        legend="The five words in bold do not read as the cipher is written; they are shown as the key gives them.",
        after_slips="",
        sources='The image is public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page. The transcription was made by AI.',
        title="Dörffler to Charles XI, March 1683",
        desc="One page of the Swedish resident Simon Dörffler's despatch from Warsaw, 5 March 1683, read with the surviving original key: the Crown Treasurer's wife says she burned the cipher the King asked for three weeks ago, and has no answer when told the letter is fourteen days old."),
    "dorffler-1683": dict(
        out="dorffler1683-reading.html", paragraphs=(1, 2),
        eyebrow="Verified against the clerk’s decipherment · {read} of {words} cipher words · 9 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 18 June 1683",
        standfirst='The closing page of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/100, <a href="https://sok.riksarkivet.se/bildvisning/R0003594_00386">image 386</a>, right-hand page: 19 cipher lines, {groups} code groups. Two values of the transcribed key, 223 and 225, are exchanged.',
        legend="The five words in bold do not read as the cipher is written; they are shown as the key gives them.",
        after_slips="",
        sources='The image is public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page. The transcription was made by AI.',
        title="Dörffler to Charles XI, 1683",
        desc="The closing page of the Swedish resident Simon Dörffler's despatch from Warsaw, 18 June 1683, read with the surviving original key: a plan to bring Swedish troops through Lithuania on the pretext of helping Poland against the Turk, and then turn them on Prussia."),
    "dorffler-1689": dict(
        out="dorffler1689-reading.html", paragraphs=(2, 3),
        eyebrow="Verified in part against the clerk’s decipherment · {read} of {words} cipher words · 9 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 22 July 1689",
        standfirst='All the cipher of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/102, images <a href="https://sok.riksarkivet.se/bildvisning/R0003596_00540">540</a> right and <a href="https://sok.riksarkivet.se/bildvisning/R0003596_00541">541</a> left: 25 lines, {groups} code groups. Two values of the transcribed key, 223 and 225, are exchanged. Six words are garbled in the cipher itself and one has a digit in the binding fold.',
        legend="The eight words in bold do not read as the cipher is written; they are shown as the key gives them.",
        after_slips="",
        sources='The images are public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), whose list of the coded pages of these volumes led to this despatch. The transcription was made by AI.',
        title="Dörffler to Charles XI, 1689",
        desc="The cipher of the Swedish resident Simon Dörffler's despatch from Warsaw, 22 July 1689, read in part with the surviving original key: Brandenburg's interest at the Polish court, the security of Ducal Prussia, and distrust lifted by the treaty of Altona."),
    "dorffler-1684": dict(
        out="dorffler1684-reading.html", paragraphs=(1, 2),
        eyebrow="Verified against the clerk’s decipherment · {read} of {words} cipher words · 10 December 2026",
        h1="Simon Dörffler to Charles XI, Kraków, 9 December 1684",
        standfirst='The cipher passage of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/101, <a href="https://sok.riksarkivet.se/bildvisning/R0003595_00209">image 209</a>, right-hand page: 7 cipher lines, {groups} code groups. The same passage stands in the despatch of the same day to the Chancellor (<a href="https://sok.riksarkivet.se/bildvisning/R0003595_00206">image 206</a>), read separately, with the same {groups} groups.',
        legend="The word in bold does not read as the cipher is written; it is shown as the key gives it.",
        after_slips="",
        sources='The images are public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page, and the clear text follows his rough transcription. The transcription of the cipher was made by AI.',
        title="Dörffler to Charles XI, 1684",
        desc="The cipher passage of the Swedish resident Simon Dörffler's despatch from Kraków, 9 December 1684, read with the surviving original key: the Polish court has moved the post day at Lemberg so that the foreign ministers' letters are delayed and the court has the advantage."),
    "dorffler-1685": dict(
        out="dorffler1685-reading.html", paragraphs=(1, 2),
        eyebrow="Verified against the clerk’s decipherment · {read} of {words} cipher words · 18 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 9 March 1685",
        standfirst='One page from the middle of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/101, <a href="https://sok.riksarkivet.se/bildvisning/R0003595_00277">image 277</a>, right-hand page: 31 cipher lines, {groups} code groups. The page begins and ends inside a word. Two values of the transcribed key, 223 and 225, are exchanged.',
        legend="The four words in bold do not read; they are shown as the key gives them. The four underlined words read only if a doubtful digit is taken the second way a reader saw it, and are not counted.",
        brackets="Square brackets mark letters the numbers as read do not give.",
        slip_intro="At ten of these 11 groups a word comes out only with one digit changed against what the readers saw. The eleventh, 361 in line 17, has no value in the key; its word, Brandenburg, is not counted. Mike German’s transcription has the same digit as the readers at seven of the ten and the digit the word wants at 209 and 261, and a reviewing model reads 132, 107 and 209 at three of them from the image, so some of these are probably misreadings and not Dörffler’s slips.",
        after_slips="",
        sources='The image is public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page. The transcription was made by AI.',
        title="Dörffler to Charles XI, March 1685",
        desc="One page of the Swedish resident Simon Dörffler's despatch from Warsaw, 9 March 1685, read with the surviving original key: the Queen is pushing an embassy to France to win Mademoiselle de Bourbon for Prince Jakub, and Dörffler is asked whether he has orders to work against a French queen in Poland."),
    "dorffler-1689-03": dict(
        out="dorffler1689-03-reading.html", paragraphs=(1, 2),
        eyebrow="Verified in part against the clerk’s decipherment · {read} of {words} cipher words · 18 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 25 March 1689",
        standfirst='One page from the middle of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/102, <a href="https://sok.riksarkivet.se/bildvisning/R0003596_00468">image 468</a>, right-hand page: 28 cipher lines, {groups} code groups. The page ends inside a word and an ink blot lies over three of its lines. Two values of the transcribed key, 223 and 225, are exchanged.',
        legend="The eleven words in bold do not read or rest on a digit under the blot; they are shown as the key gives them, with _ for a group no reader could read. The seven underlined words read only if a doubtful digit is taken the second way a reader saw it, and are not counted.",
        brackets="Square brackets mark letters the numbers as read do not give.",
        slip_intro="At these 2 groups the word comes out only with one digit changed against what the readers saw. The first is in einzugehen, which is counted; the second is in schwer, which is not, because one reader could not read two of its groups under the blot.",
        after_slips="",
        sources='The image is public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page. The transcription was made by AI.',
        title="Dörffler to Charles XI, March 1689",
        desc="One page of the Swedish resident Simon Dörffler's despatch from Warsaw, 25 March 1689, read in part with the surviving original key: the Imperial minister Zierowski wants the neighbouring powers to help the Lithuanian Grand Hetman against the King with ready money, not troops."),
    "dorffler-1689-04": dict(
        out="dorffler1689-04-reading.html", paragraphs=(1, 2),
        eyebrow="Verified in part against the clerk’s decipherment · {read} of {words} cipher words · 18 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 15 April 1689",
        standfirst='One page from the middle of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/102, <a href="https://sok.riksarkivet.se/bildvisning/R0003596_00483">image 483</a>, right-hand page: 30 cipher lines, {groups} code groups. The page ends inside a word. Two values of the transcribed key, 223 and 225, are exchanged.',
        legend="The thirteen words in bold do not read; they are shown as the key gives them. The eight underlined words read only if a doubtful digit is taken the second way a reader saw it, and are not counted.",
        brackets="Square brackets mark letters the numbers as read do not give.",
        slip_intro="At these 13 groups the word comes out only with one digit changed against what the readers saw. Four have 29 where the word wants 28 or 20 and one has 69 for 60: the readers may be taking the open 8 of this page for a 9.",
        after_slips="",
        sources='The image is public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page. The transcription was made by AI.',
        title="Dörffler to Charles XI, April 1689",
        desc="One page of the Swedish resident Simon Dörffler's despatch from Warsaw, 15 April 1689, read in part with the surviving original key: the court talks of a Diet in the field to enthrone the King's son, and the Imperial and Electoral ministers want the Lithuanian Hetman helped with a subsidy."),
    "dorffler-1690": dict(
        out="dorffler1690-reading.html", paragraphs=(1, 2),
        eyebrow="Verified against the clerk’s decipherment · {read} of {words} cipher words · 10 December 2026",
        h1="Simon Dörffler to Charles XI, Warsaw, 14 February 1690",
        standfirst='The cipher passage of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/103, <a href="https://sok.riksarkivet.se/bildvisning/R0003597_00017">image 17</a>, right-hand page: 7 cipher lines, {groups} code groups, four of them written in the margin and placed by a sign above the third line.',
        legend="Every cipher word reads as the key gives it.",
        brackets="Square brackets mark letters hidden in the binding.",
        table_note_extra=" The third line is given with the four marginal groups (211.119.127.28) after 157, where a hash sign stands above the line. On the page they stand in the margin, before 53.",
        after_slips="",
        sources='The images are public domain at Riksarkivet. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0), with 223 read as wie and 225 as wir. His list of the coded pages of these volumes led to this page, and the clear text follows his rough transcription. The transcription of the cipher was made by AI.',
        title="Dörffler to Charles XI, 1690",
        desc="The cipher passage of the Swedish resident Simon Dörffler's despatch from Warsaw, 14 February 1690, read with the surviving original key: the Crown Hetman is in league with the Sapiehas and others, and it will be a wonder if the King brings the Diet to its end."),
}


def build(root, docs, page, crumbs, repo):
    for name, cfg in PAGES.items():
        build_one(root / name, name, cfg, docs, page, crumbs, repo)


def build_one(folder, name, cfg, docs, page, crumbs, repo):
    rows = lambda name: [l for l in (folder / name).read_text().splitlines() if l and not l.startswith("#")]
    edits = {}
    for line in rows("edits.tsv"):
        tag, group, frozen, taken, kind, note = line.split("\t")
        edits[(tag, int(group))] = (frozen, taken, kind, note)
    decoded = dict(l.split(" | ", 1) for l in rows("decryption.txt"))
    counts = json.loads((folder / "counts.json").read_text())
    read = counts["cipher_words"] - counts["holes"]

    def numbers(tag, body):
        out, n = [], 0
        for part in re.split(r"(\{[^}]*\})", body):
            if part.startswith("{"):
                out.append(f'<em lang="de">{html.escape(part[1:-1])}</em>')
                continue
            groups = []
            for token in re.split(r"[.\s]+", part.strip()):
                if not token:
                    continue
                n += 1
                first = token.split("/")[0]
                if (tag, n) in edits:
                    frozen, taken, kind, _ = edits[(tag, n)]
                    assert first == frozen, (tag, n, first, frozen)
                    groups.append(f"<strong>{taken}</strong>" if kind == "slip" else f"<u>{taken}</u>")
                else:
                    groups.append(html.escape(first))
            if groups:
                out.append(".".join(groups))
        return " ".join(out)

    clear = lambda t: re.sub(r"\{([^}]*)\}", r'<em lang="de">\1</em>', html.escape(t))
    table = "".join(
        f'<tr><th scope="row">{tag}</th><td class="ct">{numbers(tag, body)}</td><td>{clear(decoded[tag])}</td></tr>'
        for tag, body in (l.split(" | ", 1) for l in rows("transcription.txt")))

    def md(s):
        s = html.escape(s.strip().replace("\n", " "))
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"&lt;ins&gt;(.+?)&lt;/ins&gt;", r"<u>\1</u>", s)  # a word resting on a reader's second reading
        s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
        return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

    readme = (folder / "README.md").read_text()
    section = lambda name: readme.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]
    german = [md(p[2:]) for p in section("Reading").splitlines() if p.startswith("> ") and p[2:].strip()]
    english = [md(p) for p in section("Translation").split("\n\n") if p.strip()]
    assert (len(german), len(english)) == cfg["paragraphs"], (name, len(german), len(english))
    slips = "".join(
        f"<tr><td>{tag}, group {n}</td><td>{frozen}</td><td>{taken}</td><td>{md(note)}</td></tr>"
        for (tag, n), (frozen, taken, kind, note) in sorted(edits.items(), key=lambda e: (e[0][0][0] != "R", e[0])) if kind == "slip")
    open_items = re.findall(r"^- (.*)$", section("Open"), re.M)

    table_note = ("The numbers as read from the image, and what the key gives for them. Bold numbers are the one-digit slips; underlined numbers are doubtful digits read the second way. Words in italics are in clear on the page."
                  if edits else "The numbers as read from the image, and what the key gives for them. Words in italics are in clear on the page.")
    slip_section = f"""<section>
  <h2>One-digit slips</h2>
  <p>{cfg.get('slip_intro') or f"At these {counts['edits_slip']} groups the word comes out only with one digit changed against the ink."} {counts['cipher_words'] - counts['holes'] - counts['words_read_only_with_a_slip_edit']} of the {counts['cipher_words']} cipher words read with no digit changed.</p>
  {scroll("One-digit slips", f'<table class="key"><thead><tr><th>Place</th><th>On the page</th><th>Taken</th><th>Word</th></tr></thead><tbody>{slips}</tbody></table>')}
  {cfg['after_slips']}
</section>""" if counts["edits_slip"] else ""
    body = f"""{crumbs.format(f'<a href="{repo}/tree/main/{name}">write-up and files</a>')}
<header class="masthead">
  <p class="eyebrow">{cfg['eyebrow'].format(read=read, words=counts['cipher_words'])}</p>
  <h1>{cfg['h1']}</h1>
  <p class="standfirst">{cfg['standfirst'].format(groups=counts['groups'])}</p>
</header>
<section>
  <h2>German and English</h2>
  <p>Words in italics stand in clear on the page. {cfg['legend']} {cfg.get('brackets', 'Square brackets mark letters the cipher as written does not give.')}</p>
  {''.join(f'<blockquote lang="de">{p}</blockquote>' for p in german)}
  {''.join(f'<p>{p}</p>' for p in english)}
</section>
<section>
  <h2>The page, line by line</h2>
  <p>{table_note}{cfg.get('table_note_extra', '')}</p>
  {scroll("Code groups and key output", f'<table class="reading"><thead><tr>{LINE_TH}<th>Code groups</th><th>Key output</th></tr></thead><tbody>{table}</tbody></table>')}
</section>
{slip_section}
<section>
  <h2>Open points</h2>
  <ul>{''.join(f'<li>{md(i)}</li>' for i in open_items)}</ul>
</section>
<section>
  <h2>Sources and files</h2>
  <p>{cfg['sources']} <a href="{repo}/tree/main/{name}">Transcription, key and scripts</a>.</p>
</section>"""
    (docs / cfg["out"]).write_text(page(
        cfg["title"], cfg["desc"],
        body))
