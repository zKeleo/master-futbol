import json,base64,io,re,sys
from PIL import Image,ImageDraw
from fichas import E
D=json.load(open('/home/claude/kits/camisetas.json'));F=D['fichas'];I=D['dibujos']
hx=lambda c:(lambda m:tuple(int(m[1][i:i+2],16) for i in(0,2,4)) if m else None)(re.match(r'^#?([0-9a-fA-F]{6})',(c or '').strip()))
def anio(p):
    m=re.findall(r'(\d{2,4})',p or '')
    if not m:return 0
    x=m[-1];y=int(x[-2:]) if len(x)!=4 or not x.startswith('20') else int(x[2:]);
    if len(x)==4 and not x.startswith('20'):y=int(x[:2])
    if len(x)==4 and x.startswith('20') and int(x[2:])==int(x[:2])+1:y=20
    return y if y<=27 else 0
def ficha(e):
    v=[x for x in F.get(e['id'],{}).values() if x.get('pattern_b1') or x.get('body1')]
    return max(v,key=lambda x:(bool(I.get('body'+(x.get('pattern_b1')or'').strip())),anio(x.get('pattern_b1')))) if v else None
def pinta(p,col,sz):
    a=Image.new('RGBA',sz,(col or (255,255,255))+(255,));d=I.get(p)
    if d:a.alpha_composite(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').resize(sz))
    return a.convert('RGB')
def camiseta(x):
    c=hx(x.get('body1'));return pinta('body'+(x.get('pattern_b1')or'').strip(),c,(38,59)),pinta('left arm'+(x.get('pattern_la1')or'').strip(),hx(x.get('leftarm1')) or c,(31,59))
def hoja(L,f,cols=30,extra=None):
    W,H=62,92;o=Image.new('RGB',(cols*W,((len(L)+cols-1)//cols)*H),(60,60,70));d=ImageDraw.Draw(o)
    for i,e in enumerate(L):
        x=ficha(e);X,Y=i%cols*W,i//cols*H
        if x:
            b,a=camiseta(x);o.paste(b.resize((48,74)),(X+13,Y));o.paste(a.resize((20,38)).crop((6,0,20,38)),(X,Y))
        d.text((X+1,Y+75),(extra(e)+' ' if extra else '')+e['n'][:10],fill=(255,255,255))
    o.save(f)
