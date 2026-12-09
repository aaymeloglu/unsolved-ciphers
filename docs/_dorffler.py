"""Build the Dörffler 1682 page from dorffler-1682/: the frozen transcription,
the edits, the key output and the reading and translation in its README."""
import html
import json
import re


def build(root, docs, page, crumbs, repo):
    folder = root / "dorffler-1682"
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
                out.append(f"<em>{html.escape(part[1:-1])}</em>")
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

    clear = lambda t: re.sub(r"\{([^}]*)\}", r"<em>\1</em>", html.escape(t))
    table = "".join(
        f'<tr><th>{tag}</th><td class="ct">{numbers(tag, body)}</td><td>{clear(decoded[tag])}</td></tr>'
        for tag, body in (l.split(" | ", 1) for l in rows("transcription.txt")))

    def md(s):
        s = html.escape(s.strip().replace("\n", " "))
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

    readme = (folder / "README.md").read_text()
    section = lambda name: readme.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]
    german = [md(p[2:]) for p in section("Reading").splitlines() if p.startswith("> ") and p[2:].strip()]
    english = [md(p) for p in section("Translation").split("\n\n") if p.strip()]
    assert len(german) == 3 and len(english) == 4, (len(german), len(english))
    slips = "".join(
        f"<tr><td>{tag}, group {n}</td><td>{frozen}</td><td>{taken}</td><td>{md(note)}</td></tr>"
        for (tag, n), (frozen, taken, kind, note) in sorted(edits.items()) if kind == "slip")
    open_items = re.findall(r"^- (.*)$", section("Open"), re.M)

    body = f"""{crumbs.format(f'<a href="{repo}/tree/main/dorffler-1682">write-up and files</a>')}
<header class="masthead">
  <p class="eyebrow">Deciphered · {read} of {counts['cipher_words']} cipher words · 9 December 2026</p>
  <h1>Simon Dörffler to Charles XI, Kraków, 6 December 1682</h1>
  <p class="standfirst">One page of a despatch from the Swedish resident in Poland, in a numeric code whose original key survives in Stockholm. Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/19/100, <a href="https://sok.riksarkivet.se/bildvisning/R0003594_00303">image 303</a>, right-hand page: 27 lines, {counts['groups']} code groups. The key is applied unchanged.</p>
</header>
<section>
  <h2>German and English</h2>
  <p>Words in italics stand in clear on the page. The six words in bold do not read as the cipher is written. Square brackets mark letters the cipher as written does not give.</p>
  {''.join(f'<blockquote>{p}</blockquote>' for p in german)}
  {''.join(f'<p>{p}</p>' for p in english)}
</section>
<section>
  <h2>The page, line by line</h2>
  <p>The numbers as read from the image, and what the key gives for them. Bold numbers are the one-digit slips; underlined numbers are places where a second reader's reading was taken. Words in italics are in clear on the page.</p>
  <table class="reading"><thead><tr><th></th><th>Code groups</th><th>Key output</th></tr></thead><tbody>{table}</tbody></table>
</section>
<section>
  <h2>One-digit slips</h2>
  <p>At these {counts['edits_slip']} groups the word comes out only with one digit changed against the ink. {counts['cipher_words'] - counts['holes'] - counts['edits_slip']} of the {counts['cipher_words']} cipher words read with no digit changed.</p>
  <table class="key"><thead><tr><th>Place</th><th>On the page</th><th>Taken</th><th>Word</th></tr></thead><tbody>{slips}</tbody></table>
  <p>Cyphersolver's reviewers compared the reading with the Stockholm clerk's decipherment between the lines and found that it agrees (<a href="https://github.com/dbourdeau/cyphersolver/pull/1561#issuecomment-7554927442">review, 9 December 2026</a>). The clerk has <em>seyn</em>, <em>und</em> and <em>weit</em> at three of the six holes.</p>
</section>
<section>
  <h2>Open points</h2>
  <ul>{''.join(f'<li>{md(i)}</li>' for i in open_items)}</ul>
</section>
<section>
  <h2>Sources and files</h2>
  <p>The image is public domain at Riksarkivet and is linked, not copied. The key is Riksarkivet, Chifferklaver vol. 3, III:20, transcribed by Mike German (CC BY 4.0). The right-hand page of image 304, later in the same despatch, was read by minimumnz for <a href="https://github.com/dbourdeau/cyphersolver/tree/main/targets/dorffler1682">Cyphersolver</a> (catalogue 1772). The transcription here is by AI sessions; Andrew Aymeloglu read 15 doubted places from crops. <a href="{repo}/tree/main/dorffler-1682">Transcription, readers' files, key, edits and verifier</a>.</p>
</section>"""
    (docs / "dorffler-reading.html").write_text(page(
        "Dörffler to Charles XI, 1682",
        "One page of the Swedish resident Simon Dörffler's despatch from Kraków, 6 December 1682, read with the surviving original key: the Imperial ministers at Vienna give out a triple alliance of the Emperor, Sweden and Poland as concluded.",
        body))
