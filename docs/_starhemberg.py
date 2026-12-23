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
  <p class="status">Deciphered</p>
</header>
<section class="wide"><h2>Reading and evidence</h2><div class="two"><div>
<p>The surviving Austrian key of 1752, with its two tables Prima and Secunda, reads the letter from beginning to end. The central sentence pairs <strong>Farinelli speaking to the recipient</strong> with <strong>Wall speaking to the French ambassador</strong>: their closely agreeing statements raise hopes of Spanish participation. The letter also concerns forwarding reports, the memorandum delivered to Wall, and further confidential negotiations.</p>
<p><strong>{verification['words_read']} of {verification['words']} cipher words</strong> ({verification['percent_read']}%) read from the key with the digits as Starhemberg’s clerk wrote them. The other eight are in square brackets. Spelling, word division, endings and the expansion of abbreviated key entries are editorial throughout.</p>
</div><div>
<p>The cipher lines are collated with photographs of the manuscript supplied by <strong>Satoshi Tomokiyo</strong>, with <strong>Alexandre Pillon’s permission</strong>, on 21 September 2026. The margin shows five digits missing from the transcription on Tomokiyo’s site Cryptiana: 5 at the end of V1, 11 at V2, and 31 at V9.</p>
<p>R is recto and V verso. Where a cipher paragraph ends partway through a manuscript line, the line is shown under both paragraphs. Spacing and punctuation in the digits follow the transcription.</p>
<p>{link('README.md', 'Full edition')} · {link('manuscript-tokens.json', 'Key output')} · {link('alignment.tsv', 'Line-by-line alignment')}</p>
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

    body += f'''<section class="wide"><h2>The clerk’s copy of the key</h2>
<p>The Austrian key has numerical tables for deciphering and alphabetical lists for enciphering. Two copies survive, DECODE R1698 and R1695. The lists in R1698 contain copying errors, and the letter repeats them: it was enciphered from that book or from one with the same mistakes.</p>
<div class="scroll" {region('Copying errors shared by the letter and the key')}><table><thead><tr><th>Line</th><th>In the letter</th><th>List in R1698</th><th>List in R1695</th><th>Reads</th></tr></thead><tbody>
<tr><td>R2</td><td><code>31211</code></td><td>es: 31211, 31429</td><td>es: 31221, 31429</td><td lang="de">es</td></tr>
<tr><td>R3, V10</td><td><code>31168</code></td><td>s: 31154, 31447, 31168</td><td>s: 31368</td><td lang="de">Statssecretario, Beseres</td></tr>
<tr><td>R4–R5</td><td><code>30073</code></td><td>sich: 30073</td><td>sich: 31073</td><td lang="de">vorsichtig</td></tr>
<tr><td>V6, V8</td><td><code>55</code></td><td>en: 55, 31158, 31275</td><td>en: 95</td><td lang="de">entschließen, setzen</td></tr>
</tbody></table></div>
<p>31211 also stands for <span lang="de">be</span> in the letter, and 31168 for <span lang="de">u</span>, their values in the numerical table. Without the lists of R1698 the key reads 176 of the 190 words (92.6%).</p></section>
<section class="wide"><h2>What remains uncertain</h2><div class="two"><div>
<ul>
<li><strong>99 for g:</strong> <span lang="de">Hoffnung</span> twice, <span lang="de">vorsichtig</span> and <span lang="de">geschicktes</span> have 99 where g belongs. The key gives 99 as <span lang="de">man</span> or <span lang="de">er</span>. In its lists the G line begins with a doubled letter, gg, that looks just like the number 99, and the clerk probably took it for a code.</li>
<li><strong>119 for und:</strong> 119 is not in the key. Its short group for <span lang="de">und</span> is 49, which the clerk may have misread.</li>
<li><strong><span lang="de">Ersprießlichen</span>:</strong> the groups give er, sp, s, lich, without the middle of the word.</li>
<li><strong><span lang="de">Gemachte</span>:</strong> the key has 31403 as <span lang="de">Macht</span> or <span lang="de">Machten</span>, without the final e.</li>
</ul></div><div><ul>
<li><strong>Framing:</strong> an unmarked 883 stands at the beginning and at the end. The pair may frame the message; the surviving instructions for the cipher do not mention this.</li>
<li><strong>Minorca:</strong> the connective is <span lang="de">schon</span>. Its rendering as “indeed,” the punctuation, and the relation of the clauses are editorial.</li>
<li><strong>Recipient:</strong> the letter supplies no personal name. Rosenberg is a contextual possibility. “This court” is the Spanish court, although the author writes from Paris.</li>
</ul></div></div></section>
<section class="wide"><h2>Counts</h2><div class="two"><div>
<p>The manuscript has <strong>1,726 digits</strong> in 407 groups. The cipher changes table at 876 (Prima to Secunda) and at 899 (Secunda to Prima). Of the 407 groups, <strong>398</strong> are read from the 1752 key, <strong>7</strong> are inferred (99 four times, 119 twice and a displaced punctuation mark) and <strong>2</strong> are the unexplained 883. The counts include nulls and control groups.</p>
</div><div>
<p>{link('collation.json', 'Collation with the photographs')} · {link('key-corrections.tsv', 'Key values')} · {link('verification.json', 'Checks')} · {link('manuscript-roots.txt', 'Key output in one line')}</p>
</div></div></section>
<footer class="colophon"><div><h3>Sources and attribution</h3>
<p><a href="https://cryptiana.web.fc2.com/code/variable2.htm#Starhemberg">Cryptiana transcription, credited to Alexandre Pillon</a>; manuscript photographs via Satoshi Tomokiyo with Pillon’s permission. Neither the photographs nor the DECODE images are reproduced here.</p>
<p>1752 key: <a href="https://de-crypt.org/decrypt-web/RecordsView/1695">DECODE R1695</a> and <a href="https://de-crypt.org/decrypt-web/RecordsView/1698">R1698</a>. Instructions and worked example: <a href="https://de-crypt.org/decrypt-web/RecordsView/1696">R1696</a> and <a href="https://de-crypt.org/decrypt-web/RecordsView/1697">R1697</a>. Facsimiles accessed with the DECODE project's permission.</p>
</div><div><h3>Research</h3><p><a href="https://doi.org/10.1080/01611194.2025.2457096">Antal, Mírka and Kováč</a> describe the cipher system. <a href="https://archive.org/stream/mmoiresetjournal01will/mmoiresetjournal01will_djvu.txt">Wille’s journal</a>, 5 September 1759, vol. 1, p. 120, names a courier Zinner, possibly the same man.</p>
<p>Research and edition: Andy Aymeloglu with OpenAI Codex, 17–21 September 2026, and Claude, 23 December 2026. {link('README.md', 'Edition and sources')}.</p></div></footer>'''
    # Ensure the summary and edition counts cannot silently diverge.
    assert verification['grade_counts'] == {'H': 398, 'I': 7, 'M': 2}
    assert (verification['words_read'], verification['words'], verification['percent_read_by_numeric_tables_alone']) == (182, 190, 92.6)
    (docs / 'starhemberg-reading.html').write_text(page('Chiffre aus Paris', 'Starhemberg’s cipher letter from Paris, 23 May 1758, on bringing Spain into the war: cipher lines, German reading and English translation.', body))
