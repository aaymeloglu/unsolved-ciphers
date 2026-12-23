"""Decode the December transcription of doc. 192 and count the words the signs give.

    python3 amiens-1513/december/count.py          # writes signs.tsv, decode.txt, counts.json
    python3 amiens-1513/december/count.py --check  # the committed files must match, and so must the brackets

italian.txt holds the reading. A word is read when the voted signs spell it exactly and none of them is doubtful. A word that
needs a sign settled after the vote (settled.tsv) is probable: it ends in * and counts as a hole. Every other word must stand
in brackets, and no word that the signs do give may, except those in NOT_IN_PLACE.
"""
import json
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import decode  # noqa: E402
import vote  # noqa: E402

K = decode.load_key()
OLD_NAME = {'Qu': 'qu', 'a': 'α', 'L': 'H', 'ss': 'J'}
PROPOSED = {'G^1'}  # ora: a value of our own, which the key does not show
NOT_IN_PLACE = {('R05', 'et', 'passati')}  # potevono et passati: a word, but not one that fits there
NEW = {}
for line in (HERE / 'key-additions.tsv').read_text().splitlines():
    if line and line[0] != '#':
        kind, sign, val, *_ = line.split('\t')
        NEW[kind, sign] = val


def rows(name):
    return [l.split('\t') for l in (HERE / name).read_text().splitlines() if l and l[0] != '#']


def value(sign):
    """Letters of one sign, '' for a struck one, '?' if the key has none. A doubtful sign shows its first option."""
    if sign.startswith('{'):
        sign = sign[1:].split('/')[0]
    if sign == 'del':
        return ''
    if sign in PROPOSED:
        return '?'
    for kind in ('bare', 'word'):
        if (kind, sign) in NEW:
            return NEW[kind, sign]
    if sign in K['word']:
        return K['word'][sign]
    base, _, sup = sign.partition('^')
    if sup in K['vowel']:
        for table in ({s: v for (k, s), v in NEW.items() if k == 'base'}, K['base']):
            if base in table:
                return table[base] + K['vowel'][sup]
    sign = OLD_NAME.get(base, base) + ('^' + sup if sup else '')
    return K['word'].get(sign) or K['bare'].get(sign, '?')


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub('[^a-z?]', '', ''.join(c for c in s if not unicodedata.combining(c)))


def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1):
            c.append(min(p[j] + 1, c[-1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]


def words():
    """(text, bracketed) for each unit; Sua Maestà and Sua Santità are one sign and two words."""
    body = '\n'.join(l for l in (HERE / 'italian.txt').read_text().splitlines() if not l.startswith('#'))
    out = []
    for w in body.split():
        bare = re.sub(r'[\[\],;:*]', '', w)
        code = re.match(r'\.\d+\.|\.\.\.', bare)
        out.append((code.group() if code else bare.rstrip('.'), '[' if '[' in w else '*' if '*' in w else ''))
    pairs, i = [], 0
    while i < len(out):
        if out[i][0] == 'Sua' and i + 1 < len(out) and out[i + 1][0] in ('Maestà', 'Santità'):
            pairs.append(('Sua ' + out[i + 1][0], out[i][1])); i += 2
        else:
            pairs.append(out[i]); i += 1
    return pairs


def align(signs, units):
    """Least-cost division of the sign row into the words of the reading."""
    dv = [norm(value(s)) for s in signs]

    @lru_cache(None)
    def cost(i, k, w):
        s = ''.join(signs[i:i + k])
        if re.fullmatch(r'\.?\d+\.?', w):
            n = w.strip('.')
            return 0 if s == n else 1 + abs(k - len(n)) + (0 if s[:1] in '0123456789{' else 1)
        if w == '...':
            return 2 + .5 * k if k else 6
        return lev(''.join(dv[i:i + k]), norm(w)) + (.3 if k == 0 else 0)

    D = [{0: (0, None)}]
    for w, _ in units:
        step = {}
        for i, (c, _) in D[-1].items():
            for k in range(min(16, len(signs) - i + 1)):
                t = c + cost(i, k, w)
                if i + k not in step or t < step[i + k][0]:
                    step[i + k] = (t, i)
        best = min(x[0] for x in step.values())
        D.append({a: b for a, b in step.items() if b[0] < best + 14})
    i, spans = len(signs), []
    for j in range(len(units), 0, -1):
        p = D[j][i][1]
        spans.append((p, i)); i = p
    return spans[::-1]


def gives(word, signs):
    if any(s.startswith('{') for s in signs):
        return False
    signs = [s for s in signs if s != 'del']
    if re.fullmatch(r'\.?\d+\.?', word):
        n = word.strip('.')
        return ''.join(signs) == n and (word[0] != '.' or n in K['code'] and n != '15')
    return word != '...' and ''.join(norm(value(s)) for s in signs) == norm(word)


def given(signs, units, where):
    """For each word of the reading: do these signs give it, and where does it start."""
    out = []
    for n, ((w, _), (a, b)) in enumerate(zip(units, align(signs, units))):
        line = where[a][0] if a < len(where) else ''
        after = units[n + 1][0] if n + 1 < len(units) else ''
        out.append((gives(w, signs[a:b]) and (line, w, after) not in NOT_IN_PLACE, line))
    return out


def main():
    voted = vote.vote()
    where = [(r[0], r[1]) for r in voted]
    strict = [r[2] for r in voted]
    settled = {(l, int(i)): (s, w) for l, i, s, w, *_ in rows('settled.tsv')}
    assert set(settled) <= set(where)
    final = [settled[p][0] if p in settled else s for p, s in zip(where, strict)]
    units = words()
    now, first = given(final, units, where), given(strict, units, where)
    size = [2 if w.startswith('Sua ') else 1 for w, _ in units]
    marks = ['[' if not a else '' if b else '*' for (a, _), (b, _) in zip(now, first)]
    wrong = [f'{line} {w} {want or "read"}' for (w, m), want, (_, line) in zip(units, marks, now) if m != want]
    if wrong:
        raise SystemExit(f'marks in italian.txt do not match the signs at: {wrong}')
    total = sum(size)
    read, probable = (sum(n for n, m in zip(size, marks) if m == k) for k in ('', '*'))
    readme = (HERE.parent / 'README.md').read_text()
    if not all(p in readme for p in (HERE / 'italian.txt').read_text().splitlines() if p and p[0] != '#'):
        raise SystemExit('the Italian in ../README.md differs from italian.txt')
    counts = {'signs': len(final), 'words': total, 'read': read, 'share': round(100 * read / total, 1),
              'probable': probable, 'signs_settled_after_the_vote': len(settled),
              'probable_words': [f'{line} {w}' for (w, _), m, (_, line) in zip(units, marks, now) if m == '*'],
              'holes': [f'{line} {w}' for (w, _), m, (_, line) in zip(units, marks, now) if m == '[']}
    text = {'signs.tsv': 'line\tindex\tsign\tvalue\n' + ''.join(
                f'{l}\t{i}\t{s}\t{value(s)}\n' for (l, i), s in zip(where, final)),
            'decode.txt': ''.join(
                l + ' ' + ' '.join(value(s) for (m, _), s in zip(where, final) if m == l and value(s)) + '\n'
                for l in dict.fromkeys(l for l, _ in where)),
            'signs-voted.tsv': vote.table(),
            'counts.json': json.dumps(counts, ensure_ascii=False, indent=1) + '\n'}
    for name, body in text.items():
        if '--check' in sys.argv:
            if (HERE / name).read_text() != body:
                raise SystemExit(f'{name} is stale: rerun count.py')
        else:
            (HERE / name).write_text(body)
    print(f"doc. 192, December: {read} of {total} words read ({counts['share']}%); {probable} more are probable")


if __name__ == '__main__':
    main()
