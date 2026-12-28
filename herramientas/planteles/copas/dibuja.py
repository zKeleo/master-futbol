# Trofeos propios, dibujados con piezas: cuerpo de revolución, asas, adorno y base, con esmaltes de los colores del país. No copian ningún trofeo real.
import math,random,colorsys
def hx(c):c=c.lstrip('#');return [int(c[i:i+2],16) for i in(0,2,4)]
def mez(a,b,k):a,b=hx(a),hx(b);return '#%02x%02x%02x'%tuple(round(x+(y-x)*k) for x,y in zip(a,b))
MET={'oro':['#7A4E0E','#C98F1F','#FFE58A','#F2BE3A','#FFF3BF','#D9982A','#8A5A12','#C4902F'],'plata':['#4A5670','#98A4BA','#F4F7FC','#C3CBDA','#FFFFFF','#A2AEC4','#5A6782','#9AA6BC'],'bronce':['#4F2410','#A5592B','#F3B685','#CF7E45','#FFD9B5','#B0602F','#5E2C14','#A25A30'],'rosa':['#6B3B34','#B97868','#FFDDCF','#E2A48F','#FFF0E8','#C98672','#74423A','#B87F70'],'acero':['#2B3448','#66738F','#CBD5E8','#8C99B4','#EAF0FA','#6E7B97','#323C52','#65728E']}
PO=[0,.1,.24,.36,.44,.66,.9,1];LIN='#1B2338'
class T:
    def __init__(s,k):s.k=k;s.d=[];s.o=[];s.n=0
    def g(s,cols,pos=PO,v=False):
        s.n+=1;i=f'{s.k}{s.n}';s.d.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}">'+''.join(f'<stop offset="{p}" stop-color="{c}"/>' for p,c in zip(pos,cols))+'</linearGradient>');return f'url(#{i})'
    def esm(s,c):a=mez(c,'#000000',.45);return s.g([a,c,mez(c,'#FFFFFF',.5),c,mez(c,'#FFFFFF',.32),c,mez(c,'#000000',.3),mez(c,'#000000',.1)])
    def add(s,x):s.o.append(x)
def curva(P,n=10):
    Q=[P[0]]+P+[P[-1]];R=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(n):
            t=j/n;R.append(tuple(.5*((2*b[k])+(-a[k]+c[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(-a[k]+3*b[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
    return R+[P[-1]]
def rad(C,y):
    for a,b in zip(C,C[1:]):
        if a[1]<=y<=b[1]:return a[0]+(b[0]-a[0])*(y-a[1])/max(1e-6,b[1]-a[1])
    return C[0][0] if y<C[0][1] else C[-1][0]
F=lambda v:f'{v:.1f}'
def cuerpo(t,P,fill,sw=2.2,liso=False,y0=None,y1=None,arco=.13):
    C=P if liso else curva(P)
    if y0 is not None:C=[(rad(C,y0),y0)]+[c for c in C if y0<c[1]<y1]+[(rad(C,y1),y1)]
    a,b=C[0],C[-1];d='M'+' L'.join(f'{F(200-x)} {F(y)}' for x,y in C)+f' A{F(b[0])} {F(b[0]*arco)} 0 0 0 {F(200+b[0])} {F(b[1])} L'+' L'.join(f'{F(200+x)} {F(y)}' for x,y in reversed(C[:-1]))+f' A{F(a[0])} {F(a[0]*arco)} 0 0 1 {F(200-a[0])} {F(a[1])}Z'
    t.add(f'<path d="{d}" fill="{fill}" stroke="{LIN}" stroke-width="{sw}" stroke-linejoin="round"/>');return C
def aro(t,y,r,h,fill,sw=2):cuerpo(t,[(r,y),(r,y+h)],fill,sw,True)
def boca(t,y,r,m,fill):
    M=MET[m];t.add(f'<ellipse cx="200" cy="{y}" rx="{r}" ry="{F(r*.15)}" fill="{fill}" stroke="{LIN}" stroke-width="2.2"/><ellipse cx="200" cy="{y+1}" rx="{F(r*.9)}" ry="{F(r*.105)}" fill="{t.g([mez(M[0],"#000000",.35),M[1],mez(M[0],"#000000",.2)],[0,.7,1])}"/>')
def asas(t,pts,w,m):
    M=MET[m]
    for s in(-1,1):
        q=[(200+s*x,y) for x,y in pts];C=curva(q,12);d='M'+' L'.join(f'{F(x)} {F(y)}' for x,y in C)
        for c,ww in((LIN,w+4.4),(M[1],w),(M[3],w*.66),(M[4],w*.26)):t.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{F(ww)}" stroke-linecap="round" stroke-linejoin="round"/>')
def pelota(t,y,r,m,c=None):
    M=MET[m];t.n+=1;i=f'{t.k}{t.n}';t.d.append(f'<radialGradient id="{i}" cx=".36" cy=".3" r=".8"><stop stop-color="{M[4]}"/><stop offset=".35" stop-color="{M[3]}"/><stop offset=".8" stop-color="{M[1]}"/><stop offset="1" stop-color="{M[0]}"/></radialGradient><clipPath id="{i}c"><circle cx="200" cy="{y}" r="{r}"/></clipPath>')
    t.add(f'<circle cx="200" cy="{y}" r="{r}" fill="url(#{i})" stroke="{LIN}" stroke-width="2.2"/><g clip-path="url(#{i}c)" fill="none" stroke="{mez(M[0],"#000000",.1)}" stroke-width="{F(max(1.4,r*.05))}">')
    p=[(200+r*.36*math.sin(math.radians(72*j)),y-r*.36*math.cos(math.radians(72*j))) for j in range(5)];t.add(f'<path d="M'+' L'.join(f'{F(a)} {F(b)}' for a,b in p)+f'Z" fill="{c or M[1]}" fill-opacity="{.95 if c else .55}"/>')
    for j in range(5):
        an=math.radians(72*j);x1,y1=200+r*.36*math.sin(an),y-r*.36*math.cos(an);x2,y2=200+r*.72*math.sin(an),y-r*.72*math.cos(an);t.add(f'<path d="M{F(x1)} {F(y1)}L{F(x2)} {F(y2)}"/>')
        for g in(-28,28):t.add(f'<path d="M{F(x2)} {F(y2)}L{F(200+r*1.05*math.sin(an+math.radians(g)))} {F(y-r*1.05*math.cos(an+math.radians(g)))}"/>')
    t.add('</g>')
def estrella(t,y,r,fill,n=5,k=.42):
    p=[(200+(r if j%2==0 else r*k)*math.sin(math.pi*j/n),y-(r if j%2==0 else r*k)*math.cos(math.pi*j/n)) for j in range(2*n)];t.add('<path d="M'+' L'.join(f'{F(a)} {F(b)}' for a,b in p)+f'Z" fill="{fill}" stroke="{LIN}" stroke-width="2.2" stroke-linejoin="round"/>')
def base(t,kind,y,r,m,cs):
    met=t.g(MET[m]);osc=t.g(['#0A0D16','#262C3D','#5A6379','#1D2332','#3C4459','#161B28','#070910','#10141F']);mad=t.g(['#2A1208','#5E2C14','#A35F35','#6E3519','#8E4E28','#54260F','#240E05','#48200D'])
    if kind=='escalon':
        aro(t,y,r,22,osc);aro(t,y+22,r*1.18,26,osc);t.add(f'<rect x="{F(200-r*.5)}" y="{y+30}" width="{F(r)}" height="15" rx="2" fill="{met}" stroke="{LIN}" stroke-width="1.4"/>')
    elif kind=='madera':
        aro(t,y,r*1.02,40,mad);aro(t,y+10,r*1.05,14,met,1.6);aro(t,y+40,r*1.2,12,mad)
    elif kind=='metal':
        cuerpo(t,[(r*.8,y),(r*.9,y+16),(r*1.16,y+34)],met);aro(t,y+34,r*1.16,14,met)
    elif kind=='esmalte':
        aro(t,y,r,14,met);aro(t,y+14,r*1.05,20,t.esm(cs[0]));aro(t,y+34,r*1.1,14,t.esm(cs[1]) if len(cs)>1 else met)
    elif kind=='prisma':
        a=r*1.15;t.add(f'<path d="M{F(200-a*.86)} {y}H{F(200+a*.86)}L{F(200+a)} {y+48}H{F(200-a)}Z" fill="{osc}" stroke="{LIN}" stroke-width="2.2" stroke-linejoin="round"/><path d="M{F(200-a*.45)} {y+13}h{F(a*.9)}l{F(a*.05)} 22h{F(-a)}z" fill="{met}" stroke="{LIN}" stroke-width="1.4"/>')
    return y+48
def gajos(t,C,y0,y1,n,m,op=.5):
    # nervios verticales que siguen el cuerpo
    M=MET[m]
    for j in range(-n,n+1):
        k=math.sin(math.pi/2*j/(n+.6));d='M'+' L'.join(f'{F(200+rad(C,y)*k)} {F(y+rad(C,y)*.13*math.sqrt(max(0,1-k*k)))}' for y in[y0+(y1-y0)*i/12 for i in range(13)]);t.add(f'<path d="{d}" fill="none" stroke="{M[0]}" stroke-width="1.7" opacity="{op}"/>');t.add(f'<path d="{d}" transform="translate(1.7 0)" fill="none" stroke="{M[4]}" stroke-width="1.1" opacity="{op}"/>')
def franja(t,P,y0,y1,cs,m):
    h=(y1-y0)/len(cs)
    for i,c in enumerate(cs):cuerpo(t,P,t.esm(c),1.6,False,y0+i*h,y0+(i+1)*h)
    M=t.g(MET[m]);
    for y in(y0-5,y1):cuerpo(t,P,M,1.4,False,y,y+5)
def laurel(t,y,r,m,ab=118):
    M=MET[m]
    for s in(-1,1):
        for j in range(8):
            an=math.radians(180-s*(16+j*ab/8*1.12));x=200+r*math.sin(an)*1;yy=y-r*math.cos(an);g=math.degrees(an)-90*s+(-32*s)
            for q in(-26,26):t.add(f'<path d="M0 0Q8 -9 0 -25Q-8 -9 0 0Z" transform="translate({F(x)} {F(yy)}) rotate({F(math.degrees(an)-90*s*1+q)})" fill="{M[3] if q<0 else M[2]}" stroke="{LIN}" stroke-width="1.5"/>')
# --- las formas ---
def f_clasica(t,m,cs,b,R,c2):
    f=t.g(MET[m]);P=[(84,70),(82,120),(66,180),(34,218),(15,236)];w=R.choice([0,1,2])
    asas(t,[[(80,92),(128,74),(134,120),(98,162),(60,186)],[(80,86),(120,84),(118,128),(84,150),(66,176)],[(80,90),(112,58),(142,92),(118,146),(62,184)]][w],13,m)
    y=base(t,b,322,60,m,cs);cuerpo(t,[(13,232),(12,262),(20,290),(56,318),(60,324)],f);C=cuerpo(t,P,f);gajos(t,C,166,226,4,m);franja(t,P,104,134,cs,m);boca(t,70,84,m,f);aro(t,232,20,9,t.g(MET[c2]));aro(t,262,17,7,t.g(MET[c2]));return y
def f_tapa(t,m,cs,b,R,c2):
    f=t.g(MET[m]);P=[(70,112),(76,150),(62,200),(28,232),(13,244)]
    asas(t,R.choice([[(66,128),(112,106),(122,150),(90,190),(52,206)],[(68,126),(104,132),(108,174),(80,196),(56,204)]]),11,m);y=base(t,b,322,56,m,cs)
    cuerpo(t,[(12,242),(11,272),(18,294),(50,316),(56,324)],f);C=cuerpo(t,P,f);gajos(t,C,196,236,4,m);franja(t,P,146,172,cs,m);cuerpo(t,[(6,52),(12,62),(20,74),(54,92),(73,106),(74,114)],f);aro(t,108,77,10,t.g(MET[c2]));pelota(t,38,20,c2,cs[0]) if R.random()<.55 else estrella(t,36,24,t.g(MET[c2]));aro(t,242,19,8,t.g(MET[c2]));return y
def f_flauta(t,m,cs,b,R,c2):
    f=t.g(MET[m]);P=[(62,66),(56,140),(40,210),(24,262),(20,284),(34,308),(56,324)];y=base(t,b,322,58,m,cs);C=cuerpo(t,P,f);gajos(t,C,78,262,R.choice([3,4,5]),m,.42);franja(t,P,R.choice([182,150]),R.choice([206,212]),cs,m);boca(t,66,62,m,f);aro(t,280,25,9,t.g(MET[c2]));return y
def f_pelota(t,m,cs,b,R,c2):
    f=t.g(MET[m]);n=R.choice([2,3]);y=base(t,b,322,58,m,cs)
    for s in(-1,1):
        d=f'M{200+s*58} 322C{200+s*18} 262 {200+s*30} 214 {200+s*70} 148C{200+s*44} 178 {200+s*8} 214 {200+s*4} 322Z';t.add(f'<path d="{d}" fill="{f}" stroke="{LIN}" stroke-width="2.2" stroke-linejoin="round"/>');t.add(f'<path d="M{200+s*46} 322C{200+s*16} 270 {200+s*22} 224 {200+s*52} 178C{200+s*30} 206 {200+s*12} 240 {200+s*20} 322Z" fill="{t.esm(cs[0 if s<0 else -1])}" stroke="{LIN}" stroke-width="1.4"/>')
    pelota(t,118,R.choice([56,60,64]),c2,cs[0]);aro(t,304,46,18,t.g(MET[c2]));return y
def f_estrella(t,m,cs,b,R,c2):
    f=t.g(MET[m]);P=[(15,150),(12,210),(17,256),(34,296),(56,324)];y=base(t,b,322,58,m,cs);cuerpo(t,P,f);franja(t,P,214,240,cs,m);n=R.choice([5,6,8]);kk=.5 if n<7 else .66;yy=142-72*(kk if n==5 else 1);estrella(t,yy+(-4 if n==5 else 6),74,f,n,kk);estrella(t,yy+(-4 if n==5 else 6),47,t.esm(cs[0]),n,kk);pelota(t,yy+(-4 if n==5 else 6),20,c2);aro(t,146,22,9,t.g(MET[c2]));return y
def f_plato(t,m,cs,b,R,c2):
    M=MET[m];t.n+=1;i=f'{t.k}{t.n}';t.d.append(f'<radialGradient id="{i}" cx=".38" cy=".32" r=".85"><stop stop-color="{M[4]}"/><stop offset=".45" stop-color="{M[3]}"/><stop offset="1" stop-color="{M[1]}"/></radialGradient>');f=t.g(M);n=R.choice([8,10,12]);y=base(t,b,322,54,m,cs);cuerpo(t,[(20,288),(28,304),(50,324)],f)
    t.add(f'<circle cx="200" cy="172" r="122" fill="{f}" stroke="{LIN}" stroke-width="2.4"/><circle cx="200" cy="172" r="108" fill="{t.esm(cs[0])}" stroke="{LIN}" stroke-width="1.5"/>')
    for j in range(n*2):
        an=math.pi*j/n;t.add(f'<circle cx="{F(200+96*math.sin(an))}" cy="{F(172-96*math.cos(an))}" r="{5.4 if j%2==0 else 3}" fill="{M[4]}" stroke="{LIN}" stroke-width="1.2"/>')
    t.add(f'<circle cx="200" cy="172" r="84" fill="url(#{i})" stroke="{LIN}" stroke-width="2"/><circle cx="200" cy="172" r="70" fill="none" stroke="{M[1]}" stroke-width="2"/>');laurel(t,172,56,m);pelota(t,166,27,c2,cs[-1]);return y
def f_escudo(t,m,cs,b,R,c2):
    f=t.g(MET[m]);y=base(t,b,322,60,m,cs);k=R.choice([0,1]);d=lambda r:(f'M{200-88*r} {168-96*r}Q200 {168-(132 if k else 96)*r} {200+88*r} {168-96*r}V{168+16*r}C{200+88*r} {168+90*r} {200+34*r} {168+126*r} 200 {168+150*r}C{200-34*r} {168+126*r} {200-88*r} {168+90*r} {200-88*r} {168+16*r}Z')
    cuerpo(t,[(26,290),(34,308),(56,324)],f);t.add(f'<path d="{d(1)}" fill="{f}" stroke="{LIN}" stroke-width="2.4" stroke-linejoin="round"/>');t.n+=1;i=f'{t.k}{t.n}';t.d.append(f'<clipPath id="{i}"><path d="{d(.86)}"/></clipPath>');n=len(cs);w=160/n;t.add(f'<g clip-path="url(#{i})">'+''.join(f'<rect x="{F(120+w*j)}" y="40" width="{F(w+1)}" height="290" fill="{t.esm(c)}"/>' for j,c in enumerate(cs))+f'</g><path d="{d(.86)}" fill="none" stroke="{LIN}" stroke-width="1.8"/>');pelota(t,160,42,c2,None);laurel(t,164,58,c2);return y
def f_torre(t,m,cs,b,R,c2):
    f=t.g(MET[m]);y=base(t,b,322,60,m,cs);n=R.choice([3,4]);yy=322
    for j in range(n):
        h=(206 if n==4 else 200)/n;r=54-j*(11 if n==4 else 14);yy-=h;cuerpo(t,[(r*.82,yy),(r*.7,yy+h*.5),(r,yy+h)],f);aro(t,yy+h-8,r*1.02,8,t.esm(cs[j%len(cs)]),1.5);gajos(t,[(r*.82,yy),(r*.7,yy+h*.5),(r,yy+h)],yy+4,yy+h-10,2,m,.4)
    pelota(t,yy-30,32,c2,cs[0]);aro(t,yy-3,22,8,t.g(MET[c2]));return y
def f_asta(t,m,cs,b,R,c2):
    f=t.g(MET[m]);y=base(t,b,322,60,m,cs);cuerpo(t,[(12,232),(14,268),(26,300),(58,324)],f);P=[(78,150),(66,190),(34,220),(12,238)];asas(t,[(76,160),(112,140),(122,166),(96,196),(50,206)],11,m);C=cuerpo(t,P,f);franja(t,P,164,184,cs,m);boca(t,150,78,m,f);pelota(t,106,46,c2,cs[0]);aro(t,234,20,8,t.g(MET[c2]));return y
def f_facetas(t,m,cs,b,R,c2):
    M=MET[m];y=base(t,b,322,58,m,cs);X=[-70,-34,6,42,70];Y0=62;g=[M[1],M[4],M[3],M[1]] if R.random()<.5 else [M[3],M[2],M[1],M[3]]
    for j in range(4):t.add(f'<path d="M{200+X[j]} {Y0+(14 if j in(0,) else 0)}L{200+X[j+1]} {Y0+(14 if j==3 else 0)}L{F(200+X[j+1]*.34)} 236L{F(200+X[j]*.34)} 236Z" fill="{t.g([g[j],mez(g[j],M[0],.35)],[0,1],True)}" stroke="{LIN}" stroke-width="1.8" stroke-linejoin="round"/><path d="M{F(200+X[j]*.34)} 236L{F(200+X[j+1]*.34)} 236L{F(200+X[j+1]*.82)} 324L{F(200+X[j]*.82)} 324Z" fill="{t.g([mez(g[j],M[0],.3),g[j]],[0,1],True)}" stroke="{LIN}" stroke-width="1.8" stroke-linejoin="round"/>')
    aro(t,224,29,24,t.esm(cs[0]));
    if len(cs)>1:aro(t,232,30,8,t.esm(cs[1]),1.4)
    estrella(t,128,28,t.g(MET[c2]));return y
FORMAS=[f_clasica,f_tapa,f_flauta,f_pelota,f_estrella,f_plato,f_escudo,f_torre,f_asta,f_facetas];BASES=['escalon','madera','metal','esmalte','prisma']
def f_corona(t,m,cs,b,R,c2):
    f=t.g(MET[m]);P=[(66,96),(72,140),(58,196),(26,230),(13,242)];y=base(t,b,322,58,m,cs);cuerpo(t,[(12,238),(12,268),(24,298),(56,324)],f);p=[(200-70,104)]
    for j in range(5):p+=[(200-66+33*j,46 if j%2==0 else 58)]+([(200-49+33*j,84)] if j<4 else [])
    p.append((270,104));t.add('<path d="M'+' L'.join(f'{a} {q}' for a,q in p)+f'Z" fill="{t.g(MET[c2])}" stroke="{LIN}" stroke-width="2.2" stroke-linejoin="round"/>')
    for j in range(5):t.add(f'<circle cx="{134+33*j}" cy="{42 if j%2==0 else 54}" r="6.5" fill="{MET[c2][4]}" stroke="{LIN}" stroke-width="1.8"/>')
    C=cuerpo(t,P,f);gajos(t,C,176,234,4,m);franja(t,P,128,156,cs,m);aro(t,94,73,12,t.g(MET[c2]));aro(t,240,20,8,t.g(MET[c2]));return y
FORMAS.append(f_corona)
def dibuja(id,cs,m,forma=None,b=None,c2=None):
    R=random.Random(id);t=T('t');fn=FORMAS[forma] if forma is not None else R.choice(FORMAS);b=b or R.choice(BASES);c2=c2 or (m if R.random()<.4 else 'oro' if m!='oro' else 'plata');fn(t,m,cs,b,R,c2)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400"><defs>{"".join(t.d)}</defs>{"".join(t.o)}</svg>'
