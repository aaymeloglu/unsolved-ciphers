import sys,json
from PIL import Image
S=sys.argv[1]
def rows16(b0,n): return [b0+247.5*i for i in range(n)]
P={ # page: station, x0,x1, up, down, tiles, [(label, y, kind)]
 'p118':('s16',330,5000,215,80,2,[(l,y,k) for (l,k),y in zip([('h1','clear'),('h2','clear'),('h3','clear'),(1,'c'),(2,'c'),(3,'c'),(4,'c'),('h4','clear')]+[(5+i,'c') for i in range(11)],rows16(1740,19))]),
 'p119':('s16',300,5000,215,80,2,[(l,y,k) for (l,k),y in zip([(1+i,'c') for i in range(13)]+[(14,'c'),('f2','clear'),('f3','clear')],rows16(1945,16))]),
 'p047':('s9',380,5100,255,235,3,[('h1',1930,'clear')]+[(1+i,2360+491*i,'c') for i in range(9)]),
 'p048':('s9',350,5080,255,235,3,[(1+i,2400+491*i,'c') for i in range(8)]+[('f1',6328,'clear'),('f2',6660,'clear')]),
 'p016':('s9',310,5050,255,235,3,[('h1',1930,'clear')]+[(1+i,2400+491*i,'c') for i in range(5)]),
}
man={}
for pg,(st,x0,x1,up,dn,nt,rows) in P.items():
    im=Image.open(S+'/wbh/hi/rot-'+pg[1:]+'.png').convert('L'); board=[]
    for lab,y,kind in rows:
        xa,xb=(x0,x1) if lab!='f2' or st!='s9' else (120,im.width-20)
        row=im.crop((xa,int(y-up),xb,min(im.height,int(y+dn))))
        name=f"{pg}-{'L%02d'%lab if isinstance(lab,int) else lab}"
        r2=row.copy(); r2.thumbnail((2200,500)); r2.save(f"{S}/r316/{st}/lines/{name}.png"); board.append(r2)
        if kind=='c':
            w=row.width; tw=w/nt; ov=tw*0.1
            for t in range(nt):
                a=max(0,int(t*tw-ov)); b=min(w,int((t+1)*tw+ov)); row.crop((a,0,b,row.height)).save(f"{S}/r316/{st}/strips/{name}-t{t+1}.png")
        man.setdefault(st,[]).append((name,kind))
    o=Image.new('L',(max(b.width for b in board),sum(b.height+8 for b in board)),90); y=0
    for b in board: o.paste(b,(0,y)); y+=b.height+8
    o.thumbnail((1500,2600)); o.save(f"{S}/r316/board_{pg}.png")
json.dump(man,open(S+'/r316/manifest.json','w'),indent=0)
