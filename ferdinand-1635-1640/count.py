#!/usr/bin/env python3
"""Count the cipher words the key gives in the 1635 and 1640 letters (CONVENTIONS.md, section 7).

    python3 ferdinand-1635-1640/count.py

The words of 1635 are in words-1635.txt; those of 1640 are the enciphered part of READING-1640.md. Each word is laid
against the literal key output. A word is read when the output spells it exactly (u/v/w and i/j alike). The script fails
if a bracket stands on a word that the output spells, or if any other word has none. A word is probable, not read, when
one of its signs was chosen between two options of DECODE's transcriber (R1890-review.tsv) and a person's blind check
(sign-check.tsv) did not settle that sign.
"""
import csv
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = {'gi', 'tos', 'uu', 'mu', 'ot', 'et', 'hu'}  # seen once, but in a syllable series of KEY.md


EITHER = {'quatinus'}  # the other option gives quatenus, the same word


def norm(s):
    return re.sub('[^a-z#]', '', s.lower()).replace('v', 'u').replace('w', 'u').replace('j', 'i')


def signs(record):
    doubted = set()
    if record == 'R1890':
        with open(HERE / 'transcriptions' / 'R1890-review.tsv') as f:
            doubted = {(r['row'], int(r['source_position'])) for r in csv.DictReader(f, delimiter='\t') if '/' in r['before']}
        with open(HERE / 'sign-check.tsv') as f:
            doubted -= {(r['row'], int(r['source_position'])) for r in csv.DictReader((l for l in f if l[0] != '#'), delimiter='\t')
                        if r['result'] == 'settled'}
    with open(HERE / 'results' / f'{record}-token-grades.tsv') as f:
        return [(r['symbol'], '#' if r['literal'].startswith('⟦') else norm(r['literal']), r['grade'],
                 r['grade'] == 'I' and (r['row'], int(r['cipher_position'])) in doubted)
                for r in csv.DictReader(f, delimiter='\t')]


def align(stream, words):
    """Cheapest division of the letter stream into the words, by edit distance."""
    def lev(a, b):
        p = list(range(len(b) + 1))
        for i, x in enumerate(a, 1):
            c = [i]
            for j, y in enumerate(b, 1):
                c.append(min(p[j] + 1, c[-1] + 1, p[j - 1] + (x != y)))
            p = c
        return p[-1]
    layers = [{0: (0, None)}]
    for w in words:
        step = {}
        for i, (c, _) in layers[-1].items():
            for n in range(max(0, len(w) - 3), len(w) + 4):
                if i + n <= len(stream):
                    t = c + lev(stream[i:i + n], w)
                    if i + n not in step or t < step[i + n][0]:
                        step[i + n] = (t, i)
        low = min(c for c, _ in step.values())
        layers.append({k: v for k, v in step.items() if v[0] <= low + 6})
    i, spans = len(stream), []
    for layer in layers[:0:-1]:
        j = layer[i][1]
        spans.append((j, i))
        i = j
    return spans[::-1]


def count(record, marked):
    table = signs(record)
    stream = ''.join(v for _, v, _, _ in table)
    owner = [k for k, (_, v, _, _) in enumerate(table) for _ in v]
    seen = Counter(s for s, _, _, _ in table)
    holes, probable, lone = [], [], []
    for word, (a, b) in zip(marked, align(stream, [norm(w) for w in marked])):
        read = stream[a:b] == norm(word)
        if read == ('[' in word):
            raise SystemExit(f'{record}: bracket and key output disagree at {word}: {stream[a:b]}')
        if not read:
            holes.append(word)
        elif any(table[k][3] for k in owner[a:b]) and word not in EITHER:
            probable.append(word)
        elif any(seen[table[k][0]] == 1 and table[k][2] != 'C' and table[k][0] not in SERIES for k in owner[a:b]):
            lone.append(word)
    n, h = len(marked), len(holes) + len(probable)
    print(f'{record}: {n - h} of {n} words read ({100 * (n - h) / n:.1f}%); holes: {" ".join(holes)}; '
          f'probable: {" ".join(probable) or "none"}')
    return n, h, lone


def main():
    w35 = [w for l in (HERE / 'words-1635.txt').read_text().splitlines() if l[0] != '#' for w in l.split()]
    text = (HERE / 'READING-1640.md').read_text().split('## Readable Latin')[1].split('## English')[0]
    text = ' '.join(l[2:] for l in text.splitlines() if l.startswith('> '))
    w40 = re.findall(r'[\w\[\]]+', text[text.index('Comunicabit'):text.index('De caetero')])
    a = count('R1889', w35)
    b = count('R1890', w40)
    print(f'  read, with a sign seen once and in no series: {" ".join(b[2])}')
    readme = (HERE / 'README.md').read_text()
    for n, h, _ in (a, b):
        if f'| {n} | {n - h} ({100 * (n - h) / n:.1f}%)' not in readme:
            raise SystemExit('README.md has another count')


if __name__ == '__main__':
    main()
