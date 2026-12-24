# Los estilos de camiseta (mikit.js) en todas las pantallas. Los datos salen de kits.txt (arma_kits.py)
import re,os
f='/home/claude/master-futbol/index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def fun(n,b): # cambia una función entera, contando llaves
    global s
    assert s.count(n)==1,(s.count(n),n);i=s.index(n);j=i+len(n)-1;assert s[j]=='{';k=0;q=j
    while True:
        c=s[q]
        if c=='{':k+=1
        elif c=='}':
            k-=1
            if not k:break
        q+=1
    s=s[:i]+b+s[q+1:]
T=open(R+'kits.txt').read().strip() if os.path.exists(R+'kits.txt') else ''
rep("const FRANJAS=new Set(",open(R+'mikit.js').read().replace('/*KITS*/',T)+"const FRANJAS=new Set(")
fun("function camiseta(tid,num,arq,w=44){","""function camiseta(tid,num,arq,w=44){return kitCam(arq?KIT_ARQ:kitT(S.teams[tid]),{w,num:num||''});}""")
# los personajes de frente
fun("function figCuerpo(cara,ropa,tr,a,b,fr,extra='',es=''){","""function figCuerpo(cara,ropa,tr,a,b,k,extra='',es=''){const id='fg'+(++figN);return`<defs><clipPath id="${id}"><path d="${FIG_T[tr]}" clip-rule="evenodd"/></clipPath></defs><path d="${FIG_T[tr]}" fill="${a}" fill-rule="evenodd"/>${extra}${tr==='camiseta'?`<g clip-path="url(#${id})">${kitFrente(k||{e:'l',a,b,c:b})}</g>`:''}${es}${figI(ropa)}${figI(cara)}`;}""")
i=s.index("const t=tid&&S.teams[tid],[a,b]=arq&&t?['#2E9E6B','#14402F']:t?colores(t):col||['#F2F4F8','#8FA3C9'],fr=");j=s.index("X=figVb(vb),es=t&&mjSrc(tid);",i)
s=s[:i]+"const t=tid&&S.teams[tid],k=arq&&t?KIT_ARQ:t?kitT(t):null,[a,b]=k?[k.a,k.b]:col||['#F2F4F8','#8FA3C9'],"+s[j:]
rep("figCuerpo('f'+(i%FIG_N),'ropa','camiseta',a,b,fr,''","figCuerpo('f'+(i%FIG_N),'ropa','camiseta',a,b,k,''")
rep("figCuerpo('f'+cara%FIG_N,'ropa','camiseta',a,b,FRANJAS.has(T.n),''","figCuerpo('f'+cara%FIG_N,'ropa','camiseta',kitT(T).a,kitT(T).b,kitT(T),''")
# el debut, de espaldas
i=s.index("const t=S.teams[tid],[a,b]=colores(t),fr=FRANJAS.has(t.n),k='fd'+(++figN)");j=s.index("luz=sale==null?FIG_LED",i)
s=s[:i]+"""const t=S.teams[tid],K=kitT(t),a=K.a,b=K.b,bo='hixzvwkjdn'.includes(K.e),fr=!'lys'.includes(K.e)&&!bo&&K.e!=='u',k='fd'+(++figN),sh=K.sh,la=figLum(a),lb=figLum(b),vivo=kitViv(K,a),
    pañ=fr?(la<lb||K.e==='m'||K.e==='q'?(la<lb?a:b):b):a,tin=bo?'#fff':figLum(pañ)>.62?(lb<.5&&pañ!==b?b:figLum(K.c)<.4?K.c:'#16244A'):Math.abs(figLum(pañ)-lb)>.45&&pañ!==b?b:'#fff',
    """+s[j:]
i=s.index("const cuerpo=fr?`<path d=\"${[-60.75");j=s.index("return`<svg class=\"esc-f\"",i)
s=s[:i]+"""const es=(u,v)=>FIG_ESP(Math.max(-74,Math.min(47,(u>0?u-180:u+180)*1.125)),288+v*232),cuerpo=kitSvg(K,es,100,181,24,8)+kitSvg(K,es,-181,-100,24,8)+FIG_MAN.map(([m,A,B],i)=>kitManga(K,1-i,m,A,B,k+'m'+i,30)).join('')+(fr?`<path d="${paño(-33.75,33.75,342.5,441)}" fill="${pañ}"/>`:'');
  """+s[j:]
i=s.index('<path d="${FIG_T.dBan}" fill="${a}"');j=s.index("</svg>",i);k=s[i:j];assert k.count('fill="${base}"')==1 and k.count('d="${FIG_T.dMed}" fill="${a}"')==1
s=s[:i]+k.replace('<g fill="${tin}">','<g fill="${tin}"${bo?` stroke="#0B1530" stroke-width="2.4" stroke-linejoin="round" paint-order="stroke"`:""}>').replace('fill="${base}"','fill="${a}"').replace('d="${FIG_T.dMed}" fill="${a}"','d="${FIG_T.dMed}" fill="${K.so}"')+s[j:]
# el vestuario
i=s.index("function figVFran(k,a,b){");j=s.index("function figVest(tid){",i);js=s[i:j]
s=s[:i]+"""function figVKit(id,K){
  const en=(Y,V,y)=>{let q=0;while(q<Y.length-2&&y>Y[q+1])q++;const n=Y.length-1,t=(y-Y[q])/(Y[q+1]-Y[q]);return figCr(q?V[q-1]:2*V[0]-V[1],V[q],V[q+1],q+2>n?2*V[n]-V[n-1]:V[q+2],t);},G=Math.PI/180,S7=Math.sin(70*G);
  return FIG_VT.map((v,n)=>{const X=(g,y)=>{const c=en(v.y,v.c,y),o=en(v.y,g<0?v.i:v.d,y),q=Math.abs(g);return q<=70?c+(o-c)*Math.sin(q*G)/S7:Math.sign(g)===v.l?o+(en(v.y,v.e,y)-o)*Math.sin(Math.min(90,(q-70)*1.5)*G):o+(o-c)*(q-70)/140;},y0=v.y[0]-(v.y.length>4?-2:4),y1=v.y[v.y.length-1]+(v.y.length>4?-4:14);
    return kitSvg(K,(u,z)=>{const y=y0+z*(y1-y0);return[X(u,y),y+6*Math.cos(Math.min(90,Math.abs(u))*G)];},-130,130,24,14)+v.m.map(([p,A,B],m)=>kitManga(K,v.l>0?1-m:m,'M'+p+'Z',A,B,id+n+m)).join('');}).join('');
}
"""+s[j:]
i=s.index("  const T=S.teams[tid],[a,b]=colores(T),fr=FRANJAS.has(T.n),k='fv'");j=s.index("os=A?a:b",i);s=s[:i]+"  const T=S.teams[tid],K=kitT(T),a=K.a,b=K.b,k='fv'+(++figN),A=figLum(a)<figLum(b),"+s[j:]
i=s.index("${pl(a,'vCam')}${fr?");j=s.index("${pl(osc,'vBuz')}",i);s=s[:i]+"${pl(a,'vCam')}<g clip-path=\"url(#${k})\">${figVKit(k,K)}</g>${pl(K.sh,'vSho')}${pl(K.so,'vMed')}"+s[j:]
# las jugadas: van los mismos paños, y el motor los apoya sobre el cuerpo
fun("const mjKit=t=>{","const mjKit=t=>{const k=kitT(S.teams[t]);return{col:[k.a,k.b,k.c],pat:k.e==='l'?'lisa':'rayas',kit:{...k,ma:[kitMan(k,0),kitMan(k,1)],pa:kitPan(k.e,51.4)}};}")
# las selecciones
fun("function sCam(p){","function sCam(p){const[a,b]=SEL_COL[p]||['#7DB9E8','#fff'];return kitCam({e:SEL_KIT[p]||'l',a,b,c:b,m:null},{w:0,cls:'s-cam',vb:'4 4 52 44',borde:0});}")
i=s.index("D='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z',ar=!M.pu;");j=s.index("const n=slN(M.p);return`<div class=\"ca-u ca-sl\"",i)
s=s[:i]+"cam=kitCam(!M.pu?KIT_ARQ:{e:SEL_KIT[M.p]||'l',a,b,c:b,m:null},{w:50,num:e.nu});"+s[j:]
# si el usuario le cambia los colores a un club, mandan los suyos
rep("case'tC1':S.teams[id].c1=v;","case'tC1':S.teams[id].ck=1;S.teams[id].c1=v;");rep("case'tC2':S.teams[id].c2=v;","case'tC2':S.teams[id].ck=1;S.teams[id].c2=v;")
open(f,'w').write(s);print('camisetas ok',s.count('FRANJAS.has'),len(T))
