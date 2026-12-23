#!/usr/bin/env python3
"""Count the words of the Ottobon readings that the key gives (CONVENTIONS.md, section 7).

    python3 ottobon-1589/count.py

A word with a supplied or restored part, a question mark or a [sic] form is a hole. The same count as Cyphersolver's.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARTS = {'covering dispatch, ff. 35r-36v': ('35r', '35v', '36r', '36v'), 'reply to Gondi, ff. 37r-38r': ('37r', '37v', '38r')}


def main():
    folios = {f['folio']: f['rows'] for f in json.loads((HERE / 'transcription.json').read_text())['folios']}
    readme = (HERE / 'README.md').read_text()
    words = lost = 0
    for name, faces in PARTS.items():
        n, holes = 0, []
        for row in (r for f in faces for r in folios[f]):
            s = re.sub(r'(\S+)\s+\[(sic[^\]]*|ricevemmo\?)\]', r'?\1', row['reading'])
            s = s.replace('[unresolved ending]', '[...]').replace('[null]', '')
            for w in s.split():
                if re.search(r'[\w.]', w):
                    n += 1
                    if re.search(r'[\[\]?]', w):
                        holes.append(w)
        words, lost = words + n, lost + len(holes)
        print(f'{name}: {n - len(holes)} of {n} ({100 * (n - len(holes)) / n:.1f}%); holes: {" ".join(holes)}')
        if f'{n - len(holes)} of {n} ({100 * (n - len(holes)) / n:.1f}%)' not in readme:
            raise SystemExit('README.md has another count')
    print(f'both: {words - lost} of {words} ({100 * (words - lost) / words:.1f}%)')


if __name__ == '__main__':
    main()
