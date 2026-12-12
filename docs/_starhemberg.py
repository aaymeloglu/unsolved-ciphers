"""Render the annotated manuscript edition without publishing source photographs."""
import html
import json
import re

from _parts import CRUMBS, region


def inline(text):
    text = html.escape(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'`(.+?)`', r'<code>\1</code>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    return text


def paragraphs(text, lang=''):
    return ''.join(f'<p{lang}>'+inline(p)+'</p>' for p in text.split('\n\n'))


def build(root, docs, repo, page):
    folder = root / 'starhemberg-1758/edition-2026-09-21'
    read = lambda name: json.loads((folder / name).read_text())
    passages = read('passages.json')
    rows = {r['line']: r['transcription'] for r in read('manuscript-lines.json')}
    verification = read('verification.json')
    base = repo + '/blob/main/starhemberg-1758/edition-2026-09-21/'
    link = lambda name, label: f'<a href="{base}{name}">{label}</a>'
    body = f'''{CRUMBS.format('Starhemberg')}
<header class="masthead">
  <p class="eyebrow">Paris, 23 May 1758 · 21 manuscript cipher lines · 1,726 digits</p>
  <h1 lang="de">Chiffre aus Paris</h1>
  <p class="standfirst">Starhemberg on the memorandum to Wall, Farinelli’s matching statement, and hopes that ceding Minorca to Spain would bring Spain into the war.</p>
  <p class="status">Substantially deciphered</p>
</header>
<section class="wide"><h2>Reading and evidence</h2><div class="two"><div>
<p>The surviving Austrian key of 1752, with its two tables Prima and Secunda, reads the letter from beginning to end. The central sentence pairs <strong>Farinelli speaking to the recipient</strong> with <strong>Wall speaking to the French ambassador</strong>: their closely agreeing statements raise hopes of Spanish participation. The letter also concerns forwarding reports, the memorandum delivered to Wall, and further confidential negotiations.</p>
<p>The reading depends on <strong>eleven conjectural repairs to the digits</strong>, four places where 99 is read as g from context, and several uncertain variants in the key, so particular words are in doubt but no long passage is unread. Square brackets mark substantial restorations and doubtful words. Spelling, word division, endings and the expansion of abbreviated key entries are editorial throughout.</p>
</div><div>
<p>The cipher lines are collated with photographs of the manuscript supplied by <strong>Satoshi Tomokiyo</strong>, with <strong>Alexandre Pillon’s permission</strong>, on 21 September 2026. The margin shows five digits missing from the transcription on Tomokiyo’s site Cryptiana: 5 at the end of V1, 11 at V2, and 31 at V9.</p>
<p>R is recto and V verso. Where a cipher paragraph ends partway through a manuscript line, the line is shown under both paragraphs. Spacing and punctuation in the digits follow the transcription. The last digit of the group read as 31405 in V5 may be 5 or 6.</p>
<p>{link('README.md', 'Full edition')} · {link('manuscript-tokens.json', 'Key output as written')} · {link('emended-tokens.json', 'Key output with repairs')} · {link('alignment.tsv', 'Line-by-line alignment')}</p>
</div></div></section>'''
    for i, p in enumerate(passages):
        cipher = ''.join(f'<p><span class="rn">{r}</span>{html.escape(rows[r])}</p>' for r in p['rows'])
        source = f'<div class="rows">{cipher}</div>' if cipher else '<p class="clear">Written in clear in the manuscript.</p>'
        body += f'''<section class="folio" id="passage-{i}">
<header class="folio-head"><h2>{p['title']}</h2><p>{'Ciphertext and reconstructed reading' if cipher else 'Manuscript prose'}</p></header>
<div class="cols"><figure class="scan">{source}</figure>
<div class="col it"><h3>German</h3>{paragraphs(p['de'], ' lang="de"')}</div>
<div class="col en"><h3>English</h3>{paragraphs(p['en'])}</div></div>
<div class="apparatus"><h4>Reading note</h4><p>{inline(p['note'])}</p></div></section>'''

    repairs = ''.join(f"<tr><td>{e['offset']}</td><td><code>{e['from']} → {e['to'] or '∅'}</code></td><td>{html.escape(e['reason'])}</td></tr>" for e in read('emendations.json')['edits'])
    body += f'''<section class="wide"><h2>What remains uncertain</h2><div class="two"><div>
<ul>
<li><strong>Opening adjective:</strong> the roots so / stat? / lich suggest stattlich, but the word and its translation “impressive” are tentative.</li>
<li><strong>Bereit and Verlangen:</strong> read from context. The key gives berg for the group read as 31405, and reading it as 31406 does not settle bereit. The letters of 31427 are uncertain.</li>
<li><strong>Gegen:</strong> longer handwritten ge-variants at Prima 31115 and Secunda 31010/31126 appear to give gege. Their letters are a judgment from the handwriting, supported by three contexts.</li>
<li><strong>Four 99 values:</strong> Hoffnung twice, vorsichtig and gschicktes require an inferred g. The numerical tables give Prima 99 = man and Secunda 99 = er. Alphabetical g headings have gg-like forms resembling 99, which could explain an encipherer’s mistake. In Zi / n / er (Zinner) 99 has its Secunda value er.</li>
</ul></div><div><ul>
<li><strong>Framing:</strong> an unmarked 883 stands at the beginning and at the end. The pair may frame the message; the surviving instructions for the cipher do not mention this.</li>
<li><strong>Punctuation and the page turn:</strong> the first boundary, 854, depends on reading a displaced mark. The defective 119 at the end of the recto is left out of the reading; restoring en there is as small a change.</li>
<li><strong>Minorca:</strong> the literal connective is scho / n. Its rendering as “indeed,” punctuation, and the relation of the clauses are editorial.</li>
<li><strong>Recipient:</strong> the letter supplies no personal name. Rosenberg is a contextual possibility. “This court” is interpreted as the Spanish court, although the author writes from Paris.</li>
</ul></div></div>
<p>A full comparison of the key’s handwritten alternatives with the surviving worked example and with contemporary decipherments might settle 99 and the repeated 55. It has not been made.</p>
</section>
<section class="wide"><h2>Proposed repairs</h2>
<p>Eleven places, thirteen digits changed. None of the changes is a correction visible in the photographs. Positions count digits from the start of the Cryptiana transcription; {link('alignment.tsv', 'the alignment')} gives the manuscript line for each.</p>
<div class="scroll" {region('Proposed repairs')}><table><thead><tr><th>Position</th><th>Change</th><th>Reason</th></tr></thead><tbody>{repairs}</tbody></table></div></section>
<section class="wide"><h2>Counts</h2><div class="two"><div>
<p>As written, the manuscript has <strong>1,726 digits</strong> in 413 groups, two of which are not valid groups of the cipher. With the repairs it has 1,721 digits in 404 groups, all valid. The cipher changes table at 876 (Prima to Secunda) and at 899 (Secunda to Prima).</p>
<p>Of the 413 groups as written, <strong>398</strong> are read from the 1752 key, <strong>12</strong> are uncertain and <strong>3</strong> are inferred: the framing pair and a displaced punctuation mark. With the repairs the figures are 378, 8 and 18. The counts include nulls and control groups.</p>
</div><div><p>The scripts in the repository rerun the reading from the digits and check these counts.</p>
<p>{link('collation.json', 'Collation with the photographs')} · {link('key-evidence.json', 'Key evidence')} · {link('emendations.json', 'Repairs')} · {link('verification.json', 'Checks')} · {link('manuscript-roots.txt', 'Key output as written')} · {link('emended-roots.txt', 'Key output with repairs')}</p>
</div></div></section>
<footer class="colophon"><div><h3>Sources and attribution</h3>
<p><a href="https://cryptiana.web.fc2.com/code/variable2.htm#Starhemberg">Cryptiana transcription, credited to Alexandre Pillon</a>; manuscript photographs via Satoshi Tomokiyo with Pillon’s permission. Neither the photographs nor the DECODE images are reproduced here.</p>
<p>1752 key: <a href="https://de-crypt.org/decrypt-web/RecordsView/1695">DECODE R1695</a> and <a href="https://de-crypt.org/decrypt-web/RecordsView/1698">R1698</a>. Instructions and worked example: <a href="https://de-crypt.org/decrypt-web/RecordsView/1696">R1696</a> and <a href="https://de-crypt.org/decrypt-web/RecordsView/1697">R1697</a>. Facsimiles accessed with the DECODE project's permission.</p>
</div><div><h3>Research</h3><p><a href="https://doi.org/10.1080/01611194.2025.2457096">Antal, Mírka and Kováč</a> describe the cipher system. <a href="https://archive.org/stream/mmoiresetjournal01will/mmoiresetjournal01will_djvu.txt">Wille’s journal</a>, 5 September 1759, vol. 1, p. 120, names a courier Zinner, possibly the same man.</p>
<p>Research and edition: Andy Aymeloglu with OpenAI Codex, 17–21 September 2026. {link('README.md', 'Edition and sources')}.</p></div></footer>'''
    # Ensure the summary and edition counts cannot silently diverge.
    assert verification['grade_counts'] == {'manuscript': {'H': 398, 'M': 12, 'I': 3}, 'emended': {'H': 378, 'M': 8, 'I': 18}}
    (docs / 'starhemberg-reading.html').write_text(page('Chiffre aus Paris', 'Starhemberg’s cipher letter from Paris, 23 May 1758, on bringing Spain into the war: cipher lines, German reading and English translation.', body))
