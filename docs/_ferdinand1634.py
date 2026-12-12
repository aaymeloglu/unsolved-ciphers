"""The partial 1634 reading within the three-letter Ferdinand correspondence page."""
import csv
import html
import json

from _parts import region


def build_section(root, repo):
    folder = root / 'ferdinand-1634'
    rows = list(csv.DictReader((folder / 'alignment.tsv').open(), delimiter='\t'))
    spans = json.loads((folder / 'apparatus.json').read_text())
    grades = json.loads((folder / 'grades.json').read_text())
    unresolved = sum(a['status'] == 'unresolved' for a in spans)
    conjectures = sum(a['status'] == 'conjecture' for a in spans)
    escape = html.escape
    kind = {'literal': 'as the key gives', 'normalization': 'spelling', 'emendation': 'letter changed',
            'conjecture': 'conjecture', 'unresolved': 'unread', 'terminal': 'end signs'}
    link = f'{repo}/blob/main/ferdinand-1634'
    descriptions = [
        ('The welfare of the House of Austria', 'After the clear salutation and cum, p. 1',
         'The opening is about securing the welfare of “our most august house.” The formula is recognizable, though two vowels have to be corrected. The last two signs are treated as nulls, without proof.'),
        ('Protected princes and the French expedition', 'After facile colligere liceat, pp. 1–2',
         'Readable stretches concern princes who have placed themselves under another’s protection, especially Württemberg and Baden-Durlach; the effects on both correspondents’ interests; and efforts against their house’s enemies. The construction after “he … no …” is not resolved. The conjecture intermissurum would mean “would leave unattempted.” The reading does not show whether “he” is the French king.'),
        ('A request for an armed diversion', 'After Eandem perbenevole rogans, p. 2',
         'The wording refers to attention divided among several directions, military movement and diversion, and the common interest of the House of Austria. The surrounding clear text invokes the glory of Nördlingen. The means requested, the middle of the sentence and the final comparison are uncertain.'),
        ('The closing request', 'p. 3, followed by the same words in clear',
         '“Not refuse to advance [it].” The seventeen cipher groups give promovere haud dedignetur, the words that follow in clear, with u for v. The three signs after them are not read.'),
    ]

    def proposed(span):
        if span['status'] == 'terminal':
            return f'<span class="loc">⟦end signs: {escape(span["literal"] or "∅") }⟧</span>'
        if span['proposed'] is None:
            return f'<code>⟦{escape(span["literal"])}⟧</code>'
        text = escape(span['proposed'])
        if span['status'] == 'conjecture':
            text = '[' + text + '?]'
        elif span['status'] == 'emendation':
            text += '<sup>†</sup>'
        return f'<span lang="la" title="{escape(span["id"] + ": " + span["note"], quote=True)}">{text}</span>'

    parts = [f'''
<section class="wide" id="letter-1634">
  <h2>1634: the French Rhine expedition</h2>
  <p class="legend">Ferdinand, King of Hungary and Bohemia, to Cardinal-Infante Ferdinand · Stuttgart, 28 October 1634 · DECODE R1887</p>
  <span class="status">Substantial reading · several passages remain unresolved</span>
  <p>This letter has its own set of signs, numbers and syllable groups. The key proposed here was worked out from repeated formulas and the clear Latin around the cipher; no original key or draft has been found. The closing phrase is repeated in clear, which confirms it.</p>
  <p>The transcription has {grades['tokens']} groups, one of them cut off at the edge of the image. Of these, {grades['unknown']} have no value and {grades['assigned_empty']} are treated as nulls without proof. The <a href="{link}/alignment.tsv">alignment</a> lists other possible readings of the signs.</p>
  <p>The Latin has {unresolved} unread stretches and {conjectures} conjectures. Some of the stretches that do read need a letter changed, marked †. The 1635 and 1640 readings below have a draft behind their alphabet; this one rests more on context.</p>
  <p class="legend">Left: the cipher signs by label, from <a href="{link}/transcription.txt">the transcription</a>; a caret marks a diacritic, and p? is a group beginning with p that is cut off. Middle: the proposed Latin; † marks a letter changed, [word?] a conjecture, and ⟦…⟧ what the key gives where no word has been read. Right: the sense of the stretches that read, not a continuous translation. The fold-out under each passage gives the key's output and a note on each stretch; there ∅ is a sign treated as a null and ? one with no value.</p>
</section>''']
    for seg, (title, context, sense) in enumerate(descriptions):
        rr = [r for r in rows if int(r['segment']) == seg]
        aa = [a for a in spans if a['segment'] == seg]
        cipher = []
        for line in dict.fromkeys(r['physical_line'] for r in rr):
            tokens = ' '.join(r['token'] for r in rr if r['physical_line'] == line)
            cipher.append(f'<p><span class="rn">{line}</span> {escape(tokens)}</p>')
        notes = []
        for a in aa:
            changes = '; '.join(f'{e["before"] or "∅"} → {e["after"] or "∅"}' for e in a['edits'])
            notes.append(f'<tr><td class="ln">{a["id"]}<br>{a["first"]}–{a["last"]}</td><td class="tok">{escape(a["literal"] or "∅")}</td><td>{proposed(a)}</td><td><b>{kind[a["status"]]}</b><br>{escape(a["note"])}' +
                         (f'<br><small>Letter changes: {escape(changes)}</small>' if changes else '') + '</td></tr>')
        latin = ' '.join(proposed(a) for a in aa)
        parts.append(f'''
<section class="folio" id="r1887-passage-{seg+1}">
  <header class="folio-head"><h2>{title}</h2><p>R1887 · {context}</p></header>
  <div class="cols">
    <figure class="scan"><div class="rows">{''.join(cipher)}</div></figure>
    <div class="col it"><h3>Proposed Latin</h3><p>{latin}</p></div>
    <div class="col en"><h3>Sense</h3><p>{sense}</p></div>
  </div>
  <div class="apparatus"><details class="groups"><summary>Key output and notes</summary>
    <div class="scroll" {region(f"Key output and notes: {title}")}><table><thead><tr><th>Span</th><th>What the key gives</th><th>Proposed reading</th><th>Note</th></tr></thead><tbody>{''.join(notes)}</tbody></table></div>
  </details></div>
</section>''')
    parts.append(f'''
<section class="wide" id="key-1634">
  <h2>The 1634 key</h2>
  <div class="two"><div>
    <p>The syllable signs come in families that keep the vowel of the plaintext: <code>ab … ub</code> give <em>ma … mu</em>, <code>xar/xer/xir/xur</code> give <em>ta/te/ti/tu</em>, and <code>pan/pen/pin/pun</code> give <em>la/le/li/lu</em>. Other signs and numbers stand for the same syllables. All of these values are reconstructed from context, not taken from a key sheet.</p>
    <p>The <code>#</code> after <code>hi</code> supplies the s in <em>-tendis hisce</em>. A second group, cut off at the edge, is recorded as <code>p?</code>. The flat, stemmed and compound oval signs are treated as three different signs.</p>
    <p><a href="{link}/key.json">Proposed key</a> · <a href="{link}/observations.json">Other readings of the signs</a> · <a href="{link}/literal.txt">Full key output</a></p>
  </div><div>
    <p>Each of the three conjectures needs something the key does not have. <em>Intermissurum</em> needs tin changed to tun. <em>Subvertendis</em> needs the separate <code>10 8</code> joined as <code>108</code> = b. <em>Facilius mihi</em> needs a new value f for the flat oval and the cut-off group completed as pin.</p>
    <p>Only the seventeen groups of the closing phrase are confirmed by clear text. The other 457 rest on context or are unread.</p>
  </div></div>
  <p>Parts of seventeen key records in the Brussels Secrétairerie d'État Allemande and material from ten candidates in Vienna were looked at; none has a matching table. Many keys and letters remain unchecked. The neighbouring letters in inv. 540 are the place to look next, though no other letter in this cipher has been found. <a href="{link}/SOURCES.md">Source notes</a>.</p>
</section>''')
    return '\n'.join(parts)
