"""Combine the blind passes of doc. 192 by RULE.md, one vote per witness.

    python3 amiens-1513/december/vote.py

Writes signs-voted.tsv: line, index, sign, branch of the rule that decided it, and what each witness has.
A sign written {a/b} is doubtful under the rule. Reader B gives the row; a sign that B skipped is not added.
"""
import re
from collections import Counter
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parent
def first(tok):
    m=re.match(r'\{([^}]*)\}(.*)$',tok)
    if m: tok=m.group(1).split('/')[0]+m.group(2)
    m=re.match(r'(.*)\^\{([^}]*)\}$',tok)
    if m: tok=m.group(1)+'^'+m.group(2).split('/')[0]
    return tok
def alt(tok): return '{' in tok
def tokens(line):
    out=[];d=0;cur=''
    for ch in line.strip():
        if ch in '({': d+=1
        if ch in ')}': d-=1
        if ch==' ' and d==0:
            if cur: out.append(cur)
            cur=''
        else: cur+=ch
    if cur: out.append(cur)
    return out
def load(p,cont=False):
    rows={}
    for l in Path(p).read_text().splitlines():
        m=re.match(r'([RV]\d\d):?\s+(.*)$',l)
        if m: rows.setdefault(m.group(1),tokens(m.group(2)))
    return rows
def canon(tok,old):
    """to the legend of the December readers; old=True for November witnesses"""
    t=first(tok)
    t=re.sub(r'new\((small closed 4|4)\)','4',t)
    t=re.sub(r'new\((r-with-foot-bar|r with a flat foot)\)','rf',t)
    t=re.sub(r'new\((large-z|very large z)\)','z',t)
    t=re.sub(r'new\(8-with[^)]*\)','E',t); t=re.sub(r'new\(two-uprights[^)]*\)','K',t)
    t=re.sub(r'new\(two-short[^)]*\)','11',t)
    t=re.sub(r'new\(3[^)]*\)','3',t)
    t=re.sub(r'new\([^)]*\)','?',t)
    m=re.match(r'^\.(\d+)\.$',t)
    if m: t=m.group(1)
    if t.startswith('='): t=t[1:]
    b,_,s=t.partition('^')
    if old:
        b={'α':'a','alpha':'a','qu':'Qu','H':'L','J':'ss','X':'phix','phi':'phix','Ø':'Oslash','slash0':'Oslash','s6':'s','[del]':'del'}.get(b,b)
    return b+('^'+s if s else '')
def expand(toks,old):
    out=[]
    for t in toks:
        c=canon(t,old)
        if re.match(r'^\d\d$',c): out+= [(c[0],t),(c[1],t)]
        else: out.append((c,t))
    return out
EQ=[{'2','z'},{'Oslash','phix'},{'s','6','0','d'},{'T','r','rf','x','7'},{'h','3','T'},{'9','g','4'},{'O','7'},{'G','d'},{'L','t#','4'},{'ss','F'},{'Y','8','V'},{'W','6'},{'n#','n'}]
def sim(a,b):
    if a==b: return 0
    (x,_,s),(y,_,u)=a.partition('^'),b.partition('^')
    c=0 if x==y else .5 if any(x in e and y in e for e in EQ) else 1.1
    return min(1.6,c+(0 if s==u else .3))
def align(a,b):
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i*.8
    for j in range(m+1): D[0][j]=j*.8
    for i in range(1,n+1):
        for j in range(1,m+1):
            D[i][j]=min(D[i-1][j-1]+sim(a[i-1],b[j-1]),D[i-1][j]+.8,D[i][j-1]+.8)
    i,j=n,m; res=[None]*n
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-sim(a[i-1],b[j-1]))<1e-9: res[i-1]=j-1;i-=1;j-=1
        elif i and abs(D[i][j]-D[i-1][j]-.8)<1e-9: i-=1
        else: j-=1
    return res
W={'A':(load(H/'reader-A-verso.txt'),0),'B':(load(H/'reader-B-verso.txt')|load(H/'reader-B-recto.txt'),0),
   'A2':(load(H/'reader-A-recto.txt'),0),'P':(load(R/'blind/recto-pass.txt')|load(R/'blind/verso-pass.txt'),1),
   'Qa':(load(R/'blind2/passA.txt'),1),'Qb':(load(R/'blind2/passB.txt'),1),'T':(load(R/'192-transcription.txt'),1)}
def merge(x): # classes the November witnesses cannot split
    b,_,s=x.partition('^'); b={'z':'2','Oslash':'phix','rf':'r'}.get(b,b)
    if b=='6' and not s: b='s'
    return b+('^'+s if s else '')
def vote():
    out=[]
    for lab in [f'R{i:02}' for i in range(1,23)]+[f'V{i:02}' for i in range(1,20)]:
        base='B'
        rows={k:expand(v[0][lab],v[1]) for k,v in W.items() if lab in v[0]}
        b=[c for c,_ in rows['B']]
        col={}
        for k in rows:
            if k=='B': continue
            res=align(b,[c for c,_ in rows[k]]); col[k]=[rows[k][j][0] if j is not None else None for j in res]
        for i,c in enumerate(b):
            vote={k:col[k][i] for k in col}
            old=[k for k in ('P','Qa','Qb') if k in vote]
            sup=lambda x:[k for k in old if vote[k] and merge(vote[k])==merge(x)]
            Tt=vote.get('T')
            if lab[0]=='V':
                a=vote['A']
                if a==c: f,why=c,'1'
                else:
                    sa=len(sup(a)) if a else 0; sb=len(sup(c))
                    if sa!=sb: f,why=(a,'2A') if sa>sb else (c,'2B')
                    elif Tt and a and merge(Tt)==merge(a)!=merge(c): f,why=a,'2T'
                    elif Tt and merge(Tt)==merge(c) and (a is None or merge(c)!=merge(a)): f,why=c,'2T'
                    else: f,why='{%s/%s}'%(a,c),'2?'
            else:
                s=sup(c)+([k for k in ('A2','T') if vote.get(k) and merge(vote[k])==merge(c)])
                if s: f,why=c,'3'
                elif Tt and sup(Tt): f,why=Tt,'3T'
                else: f,why='{%s/%s}'%(c,Tt),'3?'
            out.append((lab,i+1,f,why,{'B':c,**vote}))
    return out
def table():
    rows=['line\tindex\tsign\tbranch\twitnesses']
    for lab,i,f,why,w in vote(): rows.append(f"{lab}\t{i}\t{f}\t{why}\t"+' '.join(f'{k}:{x}' for k,x in w.items() if x))
    return '\n'.join(rows)+'\n'
if __name__=='__main__':
    (H/'signs-voted.tsv').write_text(table())
    print(Counter(r[3] for r in vote()))
