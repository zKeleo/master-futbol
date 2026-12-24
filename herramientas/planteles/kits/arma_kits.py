# auto.json (los dibujos) + corrige.txt (a ojo) + conocidas.txt (los que no traen dibujo) -> scripts/kits.txt
import json,colorsys,sys
sys.path.insert(0,'/home/claude/kits')
from clasifica import *
PAL=dict(W='ffffff',K='1c1c1c',R='d3202f',B='1f45a8',N='14234f',S='6cb4e4',Y='f5cc1b',G='1d7a3e',D='0f5a34',M='7a1e3a',O='f0701e',V='5b2d8e',P='f4a6c0',A='a0a5ad',U='6b4226',L='9fcf3c',C='c9a24a',T='0f8f8a',E='1f82d2',H='a9dcf5',X='efe3c8',Q='f6e27a')
A=json.load(open('/home/claude/kits/auto.json'))
rg=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4));di=lambda a,b:sum((x-y)**2 for x,y in zip(rg(a),rg(b)))**.5
def suave(h): # los colores puros de las fichas (ff0000, 0000ff, ffff00) encandilan: se bajan apenas
    if not h:return h
    a,s,v=colorsys.rgb_to_hsv(*[c/255 for c in rg(h)])
    if s>.86 and v>.86:
        s=.86;v=min(v,.94)
        if .6<a<.72:a=.632;v=.76;s=.84
        elif a<.03 or a>.97:v=.86
    if v<.1:return '1a1a1c'
    return ''.join(f'{round(c*255):02x}' for c in colorsys.hsv_to_rgb(a,s,v))
def lee(f):
    o={}
    for l in open('/home/claude/kits/'+f):
        if l[0]=='#' or not l.strip():continue
        p,r=l.strip().split(' ',1)
        for x in r.split('|'):n,e,c=x.rsplit(' ',2);o[p+n]=(e,c)
    return o
CO=lee('conocidas.txt');FX=lee('corrige.txt');NO={'l'};O={};st={};EID={e['p']+e['n']:e for e in E};
for k in FX:assert k in EID or k=='ECUAlianza Lima',k
_m=np.stack([np.asarray(camiseta(ficha(e))[1],float) for e in E if ficha(e) and I.get('left arm'+(ficha(e).get('pattern_la1')or'').strip())]);_f=(_m.min(3)<200).mean(0);MZ=(_f>.4)&(_f<.86);MZ[:,29:]=False # la manga, sin el contorno negro ni el fondo blanco
def manga(e,es,a,b):
    f=ficha(e);pl=(f.get('pattern_la1')or'').strip();hay=bool(I.get('left arm'+pl))
    if not hay and (not hx(f.get('leftarm1')) or pl and hx(f.get('leftarm1'))==(255,255,255)):return ''
    _,m=camiseta(f);Q=np.asarray(m,float)[MZ];da=np.sqrt(((Q-rg(a))**2).sum(1))<95;db=np.sqrt(((Q-rg(b))**2).sum(1))<95 if b else da*0
    if es in'mq' or es in'rgfaotc' and da.mean()>.18 and db.mean()>.18:return ''
    c=hexa(moda(Q));return '' if es not in'rgfaotc' and di(c,a)<70 else a if di(c,a)<70 else b if b and di(c,b)<70 else c
for e in E:
    k=e['p']+e['n'];u=A.get(e['id']);K=CO.get(k);c1=(e['c1'] or '').strip('#');c2=(e['c2'] or '').strip('#');pf=(ficha(e) or {}).get('pattern_b1','').strip()
    if u and (not u[8] or pf in('_unknown','_question','_?') or '?' in pf or e['n'] in('Al-Bukiryah','Al-Anwar','ASC HLM')):u=None if not u[8] and K else [*u[:8],False]
    es=a=b=c=m=sh=so=''
    if u and u[8]:
        es,a,b,c,_,sh,so=u[:7];fu='dibujo'
        if es=='t':
            if di(b,c)<150 or di(a,c)<120:es,c='r',''
            elif di(a,b)<120:es,b,c='r',c,''
        if es in'fgr' and c:c=''
        if es=='l' and K and K[0] not in'l' and k not in FX:es=K[0];P_=[PAL.get(x,'') for x in K[1]];a,b,c=[*P_[:3]];fu='dibujo y tabla'
        else:m=manga(e,es,a,b)
        if K:sh=PAL.get(K[1][4],'') or sh;so=PAL.get(K[1][5],'') or so
    elif K:
        es=K[0];a,b,c,m,sh,so=[PAL.get(x,'') for x in K[1]];fu='tabla'
    else:
        es,fu='l','colores';a=c1 or (u[1] if u else '');b=c2 if c2 and c2!=c1 else ''
        if u and u[1] and not c1:a=u[1]
    if k in FX:
        es,cc=FX[k];P_=[PAL[x] for x in cc]+['','']
        nb=[z for z in(u[1:4] if u else []) if z]
        ce=lambda p:min(nb,key=lambda z:di(z,p)) if nb and min(di(z,p) for z in nb)<120 else p # si la computadora encontró casi el mismo tono, ese
        a,b,c=[ce(p) if p else '' for p in P_[:3]];fu='a ojo'
        if b and di(a,b)<60:a,b=P_[0],P_[1]
        m='' if es in'rgfaotcmq' else m if m and di(m,a)>70 else ''
    if not a:O[k]=None;st['sin datos']=st.get('sin datos',0)+1;continue
    if not b or di(a,b)<45: # el segundo color, para vivos y pantalón
        q=[x for x in(m,c2,c1,PAL.get(K[1][1]) if K else '',sh) if x and di(x,a)>90];b=q[0] if q else ('ffffff' if di(a,'ffffff')>200 else '1c2a4a')
    if m==b and es=='l' and di(m,a)<45:m=''
    v=[suave(x) for x in(a,b,c,m,sh,so)];O[k]=(es,*v);st[fu]=st.get(fu,0)+1
R={}
for e in E:
    v=O[e['p']+e['n']]
    if v:R.setdefault(e['p'],[]).append((e['n']+':'+':'.join(v)).rstrip(':'))
t='\n'.join(p+'>'+'|'.join(l) for p,l in R.items());open('/home/claude/scripts/kits.txt','w').write(t)
import collections
json.dump({k:v for k,v in O.items() if v},open('/home/claude/kits/final.json','w'));print(st,len(t),collections.Counter(v[0] for v in O.values() if v))
