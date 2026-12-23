"""Decode the manuscript digits with the 1752 key and count the words read.

The transcription is never changed: every group is looked up as it stands. Two groups do not
come from the key as written (99 for g, four times; 119 for 49 und, twice). They are graded I
and every word that rests on one is a hole in the count.
Run with Python's standard library; --check compares with the committed files.
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent
sys.path.insert(0, str(OLD))
from cipher_model import parse_units  # noqa: E402

GENERATED = ['manuscript-tokens.json', 'manuscript-roots.txt', 'alignment.tsv', 'verification.json']
checking = '--check' in sys.argv
committed = {n: (HERE / n).read_bytes() for n in GENERATED} if checking else {}


def read(name):
    return json.loads((HERE / name).read_text())


def write(name, obj):
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


# The digits: the published transcription plus five seen at the line ends of the photographs.
published = ''.join(c for r in json.loads((OLD / 'ciphertext-lines.json').read_text())
                    for c in r if c.isascii() and c.isdigit())
rows = read('manuscript-lines.json')
digits = ''.join(c for r in rows for c in r['transcription'] if c.isascii() and c.isdigit())
inserted = {e['old_offset']: e['insert'] for e in read('collation.json')['observed_insertions']}
rebuilt, new_position = '', {}
for i, c in enumerate(published):
    rebuilt += inserted.get(i, '')
    new_position[i] = len(rebuilt)
    rebuilt += c
assert rebuilt == digits and len(published) == 1721 and len(digits) == 1726
locations = []
for row in rows:
    width = sum(c.isascii() and c.isdigit() for c in row['transcription'])
    locations.extend((row['line'], i + 1) for i in range(width))

# The key: the working tables with the corrections read on the key images.
keys = {t: dict(l.split('\t', 1) for l in (OLD / f).read_text().splitlines())
        for t, f in [('A', 'working-prima-v4.tsv'), ('B', 'working-secunda.tsv')]}
corrections = list(csv.DictReader((HERE / 'key-corrections.tsv').open(), delimiter='\t'))
sources = {}
listed = {}   # groups whose value comes from the alphabetical list of R1698
for c in corrections:
    if c['basis'] == 'numeric':
        keys[c['table']][c['code']] = c['value']
        sources[c['table'], c['code']] = '1752 key: ' + c['source']
    else:
        listed[c['table'], c['code']] = c
# 31168 is u in vergnüglich and s in Statssecretario and Beseres; 31211 is be in behändigte
# and behalten and es once. The list of R1698 gives both values. Positions of the second value:
LIST_VALUE = {115: '31211', 195: '31168', 325: '30073', 1061: '55', 1216: '55', 1414: '31168'}
G_FOR_99 = (97, 335, 945, 1608)
UND = (445, 624)      # 119 in the letter; the key's short group for und is 49
GEGE = (725, 796, 1369)   # the last begins with the two digits 31 seen at the end of V9

at = lambda old: new_position[old]
baseline = json.loads((OLD / 'two-table-parsing.json').read_text())['tokens']
controls = {at(t['offset']): (t['code'], '') for t in baseline if t['kind'] in ('control', 'switch')}
assert digits.startswith('883') and digits.endswith('883')
frame = (0, len(digits) - 3)
und = {at(p): p for p in UND}
for p in frame:
    controls[p] = ('883', '')
for p in und:
    assert digits[p:p + 3] == '119', digits[p - 5:p + 8]
    controls[p] = ('119', '')

tokens = parse_units(digits, controls, keys, locations)
place = {t['offset']: t for t in tokens}
for t in tokens:
    if t['kind'] == 'ordinary' and (t['table'], t['code']) in sources:
        t['basis'] = sources[t['table'], t['code']]
for p in frame:
    place[p].update(kind='frame', value='[883]', grade='M', basis='unmarked 883 at both ends; meaning unknown')
for p in und:
    place[p].update(kind='ordinary', value='[und]', grade='I',
                    basis='119 written for 49; the 4 of the list in R1698 is open and can be taken for 11')
for p in G_FOR_99:
    t = place[at(p)]
    assert t['code'] == '99'
    t.update(value='[g]', grade='I',
             basis='the G line of the lists is written gg. 31114 (A), gg 31004 (B), and gg looks like 99')
for p, code in LIST_VALUE.items():
    t = place[at(p)]
    c = listed[t['table'], code]
    assert t['code'] == code
    t.update(kind='ordinary', value=c['value'], grade='H', basis='1752 key: ' + c['source'])
for p in GEGE:
    t = place[at(p) - (2 if p == 1369 else 0)]
    assert t['code'] in ('31010', '31126', '31115')
    t.update(value='gege', grade='H', basis='1752 key: ge - gege in tables and lists')
t = place[at(719)]
assert t['code'] == '31183'
t.update(value='Farinelli', grade='H', basis='1752 key: no // Farinelli')
place[at(109)].update(grade='I', basis='854 (coma); the mark stands over the next digit')
for t in tokens:                       # values the working tables still show with a query
    assert '?' not in t['value'] and '{' not in t['value'], t
assert ''.join(t['code'] for t in tokens) == digits
assert not [t for t in tokens if t['kind'] == 'invalid']
assert [(t['table'], t['code']) for t in tokens if t['kind'] == 'switch'] == [('A', '876'), ('B', '899')]
grades = dict(sorted(Counter(t['grade'] for t in tokens).items()))
write('manuscript-tokens.json', dict(digit_count=len(digits), token_count=len(tokens),
                                     grade_counts=grades, tokens=tokens))
(HERE / 'manuscript-roots.txt').write_text(
    ' / '.join(t['value'] for t in tokens if t['kind'] != 'null') + '\n')
with (HERE / 'alignment.tsv').open('w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['table', 'code', 'root', 'start_line', 'start_digit', 'end_line', 'end_digit', 'grade', 'basis'])
    for t in tokens:
        w.writerow([t['table'], t['code'], t['value'], *t['source_start'], *t['source_end'], t['grade'], t['basis']])

# The count (CONVENTIONS.md section 7). Square brackets in the German mark the holes.
words = [w for p in read('passages.json') if p['rows']
         for w in re.findall(r"[\w\[\]]+", p['de'].replace('*', ''))]
holes = [w for w in words if '[' in w]
# Check the German against the groups, letter by letter. A group gives its value, or one of the
# forms endings.tsv records from its entry in the key; nothing else may appear outside brackets.
# Ignored: capitals, umlauts, doubled letters, ß/s, y/i, and the three spellings named here.
SPELLING = {'gibt': 'giebt', 'gäntzlich': 'gänzlich', 'engelländischen': 'engellandschen'}
forms = {(r['table'], r['code']): r for r in csv.DictReader((HERE / 'endings.tsv').open(), delimiter='\t')}


def letters(s):
    for a, c in ('äa', 'öo', 'üu', 'ßs', 'yi'):
        s = s.lower().replace(a, c)
    return re.sub(r'(.)\1+', r'\1', re.sub('[^a-z]', '', s))


text, owner = '', []
for i, w in enumerate(words):
    # [g] and [und] stand on a group; other bracketed letters have none.
    for c in letters(SPELLING.get(w, re.sub(r'\[(?!g\]|und\])\w+\]', '', w))):
        text, owner = text + c, owner + [i]
ordinary = [t for t in tokens if t['kind'] == 'ordinary']


def options(t):
    r = forms.get((t['table'], t['code']))
    return {letters(f) for f in (r['forms'].split() if r else []) + (
        [] if r and '/' in t['value'] else t['value'].split('/'))}


paths = {0: []}          # position in the text -> the forms chosen so far
for t in ordinary:
    step = {}
    for at_, chosen in paths.items():
        for f in options(t):
            for g in {f, f[1:]} if at_ and text[at_ - 1] == f[0] else {f}:
                if text.startswith(g, at_):
                    step.setdefault(at_ + len(g), chosen + [(at_, f)])
    if not step:
        raise SystemExit(f"{t['table']} {t['code']} does not fit the German near "
                         f"{words[owner[min(max(paths), len(owner) - 1)]]!r}")
    paths = step
assert len(text) in paths, 'the German has letters that no group gives'
used = Counter((t['table'], t['code']) for t, (_, f) in zip(ordinary, paths[len(text)])
               if (t['table'], t['code']) in forms and f != letters(t['value']))

# Words that need a value or an ending found only in the alphabetical list of R1698.
from_list = ['es', 'Statssecretario', 'entschließen', 'setzen', 'Beseres', 'gleicher']
assert all(words.count(w) == 1 for w in from_list)
write('verification.json', {
    'source_sha256': hashlib.sha256(digits.encode()).hexdigest(),
    'digits': len(digits), 'digits_changed': 0, 'groups': len(tokens), 'grade_counts': grades,
    'words': len(words), 'holes': holes, 'words_read': len(words) - len(holes),
    'percent_read': round(100 * (len(words) - len(holes)) / len(words), 1),
    'words_resting_on_the_R1698_list': from_list,
    'percent_read_by_numeric_tables_alone':
        round(100 * (len(words) - len(holes) - len(from_list)) / len(words), 1),
    'groups_with_a_listed_ending': sum(used.values()),
    'switches': ['A876→B', 'B899→A']})
print((HERE / 'verification.json').read_text())
if checking:
    stale = [n for n in GENERATED if (HERE / n).read_bytes() != committed[n]]
    for n, data in committed.items():
        (HERE / n).write_bytes(data)
    if stale:
        raise SystemExit('Stale edition files: ' + ', '.join(stale))
