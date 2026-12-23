import sys,re,subprocess,json;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
o=subprocess.run(['git','-C','/home/claude/master-futbol','show','4538840:index.html'],capture_output=True,text=True).stdout
def fn(n):
    i=o.index('function '+n+'(');j=o.index('\n',i)
    if n=='mcJugar': j=o.index('\n}',i)+2
    return o[i:j]
V=(fn('mcGoles')+'\n'+fn('mcJugar')).replace('function mcJugar','function viejo')
JS="()=>{"+V+r"""
S.config.ritmo='todos';for(let i=0;i<5;i++)jugarFecha();mcMejores();const out=[],t=S.mc.club,mi=S.teams[t].lv,all=Object.values(S.teams).filter(x=>S.jug[x.id]&&x.id!==t),k=K[S.config.sorpresas]||2;
const N=NN,cerca=d=>all.slice().sort((a,b)=>Math.abs(a.lv-mi-d)-Math.abs(b.lv-mi-d))[0].id;
for(const es of['parejo','presion','cerrojo'])for(const d of[-12,0,12])for(const tac of es==='parejo'?[0,1]:[0]){
 S.mc.dt.es=es;const T=mcTac();T.pg=tac?'cerrojo':'';T.pp=tac?'presion':'';const r=cerca(d),A=[0,0,0,0,0],B=[0,0,0,0,0,0,0,0,0,0,0,0];
 for(let n=0;n<N;n++){const loc=n%2,h=loc?t:r,a=loc?r:t,adv=S.config.localia?LOC_BASE*factorLocal(h):0,x=viejo(h,a,(nvP(h)+adv-nvP(a))/100,k),g=loc?x[0]:x[1],c=loc?x[1]:x[0];A[0]+=g;A[1]+=c;A[g>c?2:g<c?4:3]++;
  const p=pvNuevo('',h,a,0);while(p.st!=='fin')pvMin(p,true);B[0]+=p.gm;B[1]+=p.gr;B[p.gm>p.gr?2:p.gm<p.gr?4:3]++;B[5]+=Object.keys(p.am).length;B[6]+=p.ro.length;B[7]+=Object.keys(p.ra).length;B[8]+=p.rr;B[9]+=p.les.length;B[10]+=p.ti[0]+p.ti[1];B[11]+=p.ar[0]+p.ar[1];}
 out.push([es+(tac?'+plan':''),d,A.map(v=>(v/N).toFixed(2)).join(' '),B.map(v=>(v/N).toFixed(2)).join(' ')].join(' | '));}
T0=performance.now();for(let i=0;i<200;i++){const p=pvNuevo('',t,cerca(0),0);while(p.st!=='fin')pvMin(p,true);}out.push('ms por partido '+((performance.now()-T0)/200).toFixed(2));
// cuánto pesan los cambios y la actitud, desde el minuto 60 con un gol abajo
const r=cerca(0);S.mc.dt.es='parejo';const T=mcTac();T.pg=T.pp='';for(const m of['nada','atacar','defender','cambios'])  {let w=0,g=0,c=0,e=0;for(let n=0;n<N;n++){const p=pvNuevo('',t,r,1);while(p.min<60)pvMin(p,true);p.gm=0;p.gr=1;if(m==='atacar')p.act=1;if(m==='defender')p.act=-1;if(m==='cambios'){const B=pvBanco(p,'M');[5,6,7,8,9].forEach(i=>{const pu=mcSlots(p.fo)[i][0],b=pvBanco(p,pu)[0];if(b&&p.on[i])pvCambia(p,i,jk(b));});}while(p.st!=='fin')pvMin(p,true);g+=p.gm;c+=p.gr;w+=p.gm>=p.gr;}out.push([m,'suma',(w/N).toFixed(3),(g/N).toFixed(2),(c/N).toFixed(2)].join(' '));}
return out}"""
N=sys.argv[1] if len(sys.argv)>1 else '3000'
PVJ=JS.replace('NN',N,1)
exec(arma("    for x in await pg.evaluate('c=>__t(c)','('+PVJ+')()'): print(x)\n",'URU','sudamerica'))
