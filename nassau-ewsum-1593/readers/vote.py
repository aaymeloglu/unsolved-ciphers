#!/usr/bin/env python3
"""Rebuild the seven transcriptions from the readers' rows by RULE.md and compare them with letters/<id>/transcription.txt.

    python3 nassau-ewsum-1593/readers/vote.py            # exits non-zero if a transcription is not what the vote gives
    python3 nassau-ewsum-1593/readers/vote.py --log      # also print every place the third reader settled

<id>-A.txt and <id>-B.txt are the two readers' rows, third-<set>.txt the third reader's, and third-<set>.key.json says which
row each of its numbers was (letter, line, stretch, whether the first two differed there).
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
def name(d,f):
    """RULE.md 7 and 9: a barred sign with a dot goes by its bars; a described nomenclator sign keeps its December name;
    deletions and stray marks are not signs."""
    m=re.match(r'(N_[A-Z]+)',d)
    if m: return m[1].rstrip('_')
    if 'diagonal' in d: return 'N_BOX_D' if '8927' in str(f) or 'one' in str(f) else 'N_A'
    if 'circle' in d and 'stem' in d: return 'S_CIRCLE_DOWN_STEM'
    if 'tilde' in d or 'wavy stroke above' in d: return 'S_OMEGA_TILDE'
    if 'two cursive characters' in d: return 'S_NUM_96'
    if '8' in d: return 'S_FIGURE_8'
    if 'crossed near' in d or 'tall cross' in d: return 'S_TALL_CROSSED_A'
    if re.search('deletion|scribbled|tick|fleck|slanted stroke|baseline|wavy|pen stroke',d): return ''
    return 'S_OTHER'
def load(f):
    rows=collections.OrderedDict()
    for l in open(f):
        m=re.match(r'\s*(\S+)\s+(\d+)/(\d+)\s*\|(.*)',l)
        if m:
            s=re.sub(r'S_OTHER\(([^)]*)\)',lambda k:name(k[1],f),m[4]); s=re.sub(r'\{\s*([^}]*?)\s*\}',lambda k:'{'+k[1].replace(' ','')+'}',s)
            rows[m[1],int(m[2])]=[t for t in s.split() if t!='[CLEAR]']
    return rows
def lines(rows):
    out=collections.OrderedDict()
    for (l,k),r in rows.items(): out.setdefault(l,[]).extend((t,k) for t in r)
    return out
def al(a,b):
    """global alignment on sign lists"""
    def s(x,y):
        if x==y: return 3
        return 1 if x[:-1]==y[:-1] and x[-1] in '012' else -1
    n,m=len(a),len(b);D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): D[i][0]=-2*i
    for j in range(1,m+1): D[0][j]=-2*j
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=max(D[i-1][j-1]+s(a[i-1],b[j-1]),D[i-1][j]-2,D[i][j-1]-2)
    i,j,o=n,m,[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+s(a[i-1],b[j-1]): i-=1;j-=1;o.append((i,j))
        elif i and D[i][j]==D[i-1][j]-2: i-=1;o.append((i,None))
        else: j-=1;o.append((None,j))
    return o[::-1]
SETS={'one':['8925','8926','8927','8928'],'two':['8929','8930'],'three':['8924']}
first=lambda t:t.strip('{}').split('/')[0]
allr=lambda t:t.strip('{}').split('/')
def fit(cols,row):
    """row (third reader) against columns; free ends on the column side."""
    def s(c,x):
        o=[first(t) for t in c if t]; x=first(x)
        if x in o: return 3
        if any(x in allr(t) for t in c if t): return 2
        return 1 if any(x[:-1]==t[:-1] for t in o) else -1
    n,m=len(cols),len(row);D=[[0]*(m+1) for _ in range(n+1)]
    for j in range(1,m+1): D[0][j]=-2*j
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=max(D[i-1][j-1]+s(cols[i-1],row[j-1]),D[i-1][j]-2,D[i][j-1]-2)
    i=max(range(n+1),key=lambda i:D[i][m]);end=i;j=m;g={}
    while j:
        if i and D[i][j]==D[i-1][j-1]+s(cols[i-1],row[j-1]): i-=1;j-=1;g[i]=row[j]
        elif i and D[i][j]==D[i-1][j]-2: i-=1;g[i]=None
        else: j-=1;g.setdefault(('extra',i),[]).append(row[j])
    return g
def run(tag):
    third=load(HERE/f'third-{tag}.txt');key=json.load(open(HERE/f'third-{tag}.key.json'));T={}
    for n,(L,l,k,bad) in key.items(): T[L,l,k]=third[f'R{int(n):02d}',1]
    ctl=[0,0]
    for L in SETS[tag]:
        A,B=(lines(load(HERE/f'{L}-{r}.txt')) for r in 'AB');out=[];log=[]
        for l in A:
            a,b=A[l],B.get(l,[]);cols=[]
            for i,j in al([t for t,_ in a],[t for t,_ in b]):
                p=a[i] if i is not None else None;q=b[j] if j is not None else None
                cols.append([p and p[0],q and q[0],(p or q)[1],{x[1] for x in (p,q) if x},[]])
            for (L2,l2,k),row in T.items():
                if (L2,l2)!=(L,l): continue
                idx=[i for i,c in enumerate(cols) if k-1<=c[2]<=k+1]
                g=fit([cols[i][:2] for i in idx],row)
                for i,t in g.items():
                    if isinstance(i,tuple): log.append(f'{l} {k}: third has extra {t}')
                    else: cols[idx[i]][4].append(t or '-')
            line=[]
            for n,(p,q,k,ks,t) in enumerate(cols,1):
                sure=p and q and p==q and p[0] not in '{?' and p!='S_OTHER'
                if sure:
                    if t: ctl[1]+=1;ctl[0]+=first(t[0])==p
                    line.append(p);continue
                v=[first(p) if p else '-',first(q) if q else '-']+([first(t[0]) if t[0]!='-' else '-'] if t else [])
                w,c=collections.Counter(v).most_common(1)[0]
                res=w if c>=2 else '?'
                al_=[x for t_ in (p,q,t[0] if t else None) if t_ and t_!='-' for x in allr(t_)]
                dis=[x for x in dict.fromkeys(al_) if x!=res and x!='?' ]
                log.append(f'{l} {k} #{len(line)+1}: {p} | {q} | {t} -> {res}'+('' if t else '   NO THIRD'))
                if res=='-': continue
                line.append('/'.join([res]+dis))
            out.append(f'{l} | '+' '.join(line))
        yield L,[l.split(' | ',1)[1].split() for l in out],log,ctl


def signs(L):
    rows=[]
    for l in (HERE.parent/'letters'/L/'transcription.txt').read_text().splitlines():
        if '|' in l and not l.startswith('#'): rows.append(re.sub(r'\{[^}]*\}','',l.split('|',1)[1]).split())
    return rows

if __name__=='__main__':
    seen=same=0
    for t in SETS:
        for L,out,log,ctl in run(t):
            if out!=signs(L): sys.exit(f'{L}: transcription.txt is not what the vote gives')
            print(L,'rebuilt from the readers,',len(log),'places settled by the third')
            if '--log' in sys.argv: print('\n'.join('   '+x for x in log))
        seen+=ctl[1];same+=ctl[0]
    print(f'the third reader also saw {seen} signs on which the first two agreed, and gave the same sign for {same}')
