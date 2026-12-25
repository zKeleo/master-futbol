# Los buenos que no juegan. Usa t_banco_base.py (puerto 8775, /tmp/banco/juego con parche_banco.py puesto).
#   python3 t_banco.py mide "Manchester City" ENG nada|compra|junta 5     cuántos quieren jugar más, piden irse y se van por temporada
#   python3 t_banco.py fotos                                              reglas, partida vieja y fotos en /tmp/banco/f-*.png
import sys,asyncio,re;sys.path.insert(0,'/home/claude/scripts')
import t_banco_base as B
from playwright.async_api import async_playwright
F='/tmp/banco/juego/index.html'
MERC=re.search(r'MERC=r"""(.*?)"""',open('/home/claude/scripts/mide_plata.py').read(),re.S).group(1)
# junta: se queda con 16 de los que tienen 90 o más, sin mirar la plata (un club imposible, para ver que se quejan)
JUNTA=r"""()=>{const M=S.mc,R=[],me={P:2,D:5,M:6,A:6},C=[];mrcEstado();for(const t in S.jug)if(S.teams[t]&&t!==M.club)for(const j of S.jug[t])if(j[5]>=89&&edadJ(j)<=32)C.push([j,t]);C.sort((a,b)=>b[0][5]-a[0][5]);
 for(const[j,t]of C){const de=mcL().filter(x=>x[2]===j[2]).sort((a,b)=>b[5]-a[5]);if(de.length>=me[j[2]]&&de[me[j[2]]-1][5]>=j[5]||S.jug[t].length<=18)continue;const p=de[de.length-1],t2=Object.keys(S.jug).find(q=>S.teams[q]&&q!==M.club&&S.jug[q].length<25);if(mcL().length>=27)mrcMover(p,M.club,t2,1e5);M.plata=5e9;mrcMover(j,t,M.club,1e6);R.push(['c',j[0],j[5],edadJ(j),0]);}
 return R}"""
ANIO=r"""()=>{const M=S.mc,o={y:S.year,ido:(M.bqs||[]).map(x=>x[0]+' '+(x[2]/1e6).toFixed(0)+'M a '+S.teams[x[1]].n),q:{},p:{},v:[],pasa:0,ofs:(M.of||[]).filter(x=>x.bq).length,filas:0,max:0,lv:S.teams[M.club].lv,n90:mcL().filter(j=>j[5]>=90).length,deb:mcL().filter(j=>bqDebe(j,jk(j))).length};let n=0;
 while(!S.se.fin&&n++<400){if(M.dec)decElige('mala');mcMejores();const a=Object.fromEntries(Object.keys(M.bq||{}).map(k=>[k,bqEs(k)]));jugarFecha();
  for(const k in M.bq){const s=bqEs(k);if(s===1&&!a[k])o.q[k]=[mcJ(k)[5],S.se.fecha];if(s===2&&a[k]!==2)o.p[k]=[mcJ(k)[5],S.se.fecha];if(a[k]&&!s)o.pasa++;}
  o.max=Math.max(o.max,Object.keys(M.bq).filter(k=>bqEs(k)).length);
  if(!S.se.fin){const h=vMcSem();if((h.match(/pid(ió|ieron) irse|quieren? jugar/g)||[]).length)o.filas++;}
  for(const x of M.of.filter(x=>x.bq))if(!x.visto){x.visto=1;o.ofs++;o.v.push((x.m/valorJ(mcJ(x.k),M.club)).toFixed(2)+(x.m/valorJ(mcJ(x.k),M.club)<.74?"("+x.m+" de "+valorJ(mcJ(x.k),M.club)+")":""));}}
 o.tot=S.se.total;o.part=M.bal[0];return o}"""
async def abre(p,W=844,H=390):
    html=open(F).read();b,pg,err=await B.abre(p,W,H)
    async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
    await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
    await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk[data-v=mundo]');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]')
    for _ in range(120):
        await pg.wait_for_timeout(500)
        if await pg.evaluate("()=>{try{return __t('!!(S&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}"):break
    ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
    await pg.wait_for_timeout(1200);await ev("async()=>{await datosPone()}");return b,pg,err,ev
FIRMA="([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);S.mc.hasta=2099;ui.elige=null}"
async def mide(cl,pa,mo,N):
    async with async_playwright() as p:
        b,pg,err,ev=await abre(p);await ev(FIRMA,[cl,pa]);print('==',cl,mo,flush=True)
        for i in range(N):
            t=[] if mo=='nada' else await ev(JUNTA if mo=='junta' else MERC);x=await ev(ANIO);f=lambda q:', '.join(f"{k.split('|')[0]} {v[0]} (f{v[1]})" for k,v in q.items())
            print(f"{x['y']} nivel {x['lv']} n90 {x['n90']} deben {x['deb']} compras {sum(m[0]=='c' for m in t)} partidos {x['part']} | quieren {len(x['q'])}: {f(x['q'])} | piden {len(x['p'])}: {f(x['p'])} | se les pasa {x['pasa']} | ofertas {x['ofs']} {' '.join(x['v'][:9])} | se fueron al empezar {len(x['ido'])}: {', '.join(x['ido'])} | a la vez {x['max']} | con fila {x['filas']} de {x['tot']}",flush=True)
            await ev("()=>{S.mc.hasta=2099;S.mc.conf=80;S.mc.fuera=false;nuevaTemporada();ui.rev=null}")
        print('errores',err[:3]);await b.close()
# una sola temporada, muchas veces, desde el arranque: quiénes se quejan y qué hay en su línea
async def veces(cl,pa,N):
    async with async_playwright() as p:
        b,pg,err,ev=await abre(p);s0=await ev("()=>JSON.stringify(S)")
        for i in range(N):
            await ev("t=>{S=JSON.parse(t);PLANT.clear();S.jugN=(S.jugN||0)+1+Math.floor(Math.random()*1e6)}",s0);await ev(FIRMA,[cl,pa]);x=await ev(ANIO)
            print(cl,'quieren',{k.split('|')[0]:v for k,v in x['q'].items()},'piden',{k.split('|')[0]:v for k,v in x['p'].items()},'ofertas',x['v'],'fila',x['filas'],flush=True)
        print(await ev("()=>S.teams[S.mc.club].lv+' '+['P','D','M','A'].map(p=>p+': '+mcL().filter(j=>j[2]===p).sort((a,b)=>b[5]-a[5]).map(j=>j[0].split(' ').pop()+' '+puDe(j)+' '+j[5]+(bqDebe(j,jk(j))?'*':'')+' '+edadJ(j)+'a '+(S.mc.pj[jk(j)]||0)+'pj').join(', ')).join(' || ')"))
        print('errores',err[:3]);await b.close()
if len(sys.argv)>2 and sys.argv[1]=='veces':asyncio.run(veces(sys.argv[2],sys.argv[3],int(sys.argv[4])))
if len(sys.argv)>2 and sys.argv[1]=='mide':asyncio.run(mide(sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5])))

async def fotos():
    async with async_playwright() as p:
        b,pg,err,ev=await abre(p);await ev(FIRMA,['Manchester City','ENG']);await ev("()=>{ui.tab='mcSem';render()}")
        async def foto(n):
            await pg.wait_for_timeout(500);await pg.screenshot(path=f'/tmp/banco/f-{n}.png');x=await pg.evaluate(B.MIRA);print(n,'MIRAR '+str(x) if x else 'limpia')
        # la regla sola, con partidos inventados: qué pasa según lo que juega
        R=await ev("""()=>{const M=S.mc,j=mcL().filter(x=>x[2]!=='P'&&bqDebe(x,jk(x)))[0],k=jk(j),T=mcL().find(x=>edadJ(x)>34||x[5]<80),o={};const corre=(pat,n,pre)=>{M.bq={};M.vt=[];const h=[];for(let i=0;i<n;i++){if(pre)pre(i);const mi=pat(i);bqPartido('x',{en:mi?{[k]:90-mi}:{},sa:{},min:90});h.push(bqEs(k));}M.les={};return h.join('');};
          o.nunca=corre(()=>0,20);o.alterna=corre(i=>i%2?90:0,40);o.unoDeTres=corre(i=>i%3?0:90,40);o.ratos=corre(()=>20,40);o.ratoSiNo=corre(i=>i%2?20:0,20);o.lesionado=corre(()=>0,30,()=>{M.les={[k]:S.se.fecha+3}});o.vuelve=corre(i=>i<20?0:90,26);o.vt=M.vt.includes(k);corre(()=>0,20);o.vt2=M.vt.includes(k);M.bq={};M.vt=[];return o}""")
        for k,v in R.items():print(' ',k,v)
        # la semana con uno, con varios, la ficha, la lista y los que se fueron
        PON="""L=>{const M=S.mc;M.bq={};M.vt=[];M.bqs=null;S.se.fecha=20;const Q=mcL().filter(j=>j[5]>=84&&edadJ(j)<35).sort((a,b)=>a[5]-b[5]);L.forEach(([s,h],i)=>{const j=Q[i];M.bq[jk(j)]={h,s,d:0,f:-9,y:S.year};});bqVenta();ui.panel=null;ui.mrcV=false;ui.tab='mcSem';render();}"""
        await ev(PON,[[1,'0020010000']]);await foto('sem-1');await ev(PON,[[2,'0020000000'],[2,'0000000000'],[2,'1020000000'],[1,'0000001000']]);await foto('sem-varios')
        await pg.click('.mc-f [data-act=mrcVender]');await foto('lista')
        await ev(PON,[[2,'0020010001'],[1,'0000000000']]);await foto('sem-pidio');await pg.click('.mc-f [data-act=jugador]');await pg.wait_for_timeout(500);await foto('ficha')
        await ev("()=>{ui.panel=null;S.se.fecha=0;const T=Object.keys(S.teams);S.mc.bqs=[['Rayan Cherki',T.find(t=>S.teams[t].n==='Real Madrid'),9.6e7]];render()}");await foto('sem-fue')
        # partida vieja sin nada, cambio de club, vender al que pidió irse, y se va a la segunda temporada
        print(await ev("""()=>{const M=S.mc,o={};S.se.fecha=0;delete M.bqs;delete M.bq;M.vt=[];o.vieja=[bqFila(),bqFicha(M.club,mcL()[0]),(bqFecha(),bqNueva(),'ok')];jugarFecha();o.arma=Object.keys(M.bq).length;
          const j=mcL().filter(x=>x[2]!=='P').sort((a,b)=>b[5]-a[5])[3],k=jk(j);M.bq[k]={h:'0000000000',s:2,y:S.year-1};M.bq['Nadie|1990']={h:'',s:2,y:1};S.year++;j[11]=0;const v=valorJ(j,M.club),p=M.plata,n=mcL().length;S.mc.mr=null;bqNueva();o.sefue=[j[0],j[5],M.bqs&&[S.teams[M.bqs[0][1]].n,(M.bqs[0][2]/v).toFixed(2)],n-mcL().length,(M.plata-p)===M.bqs[0][2],Object.keys(M.bq).length,M.vt.includes(k)];S.year--;return JSON.stringify(o)}"""))
        print('errores',err[:4]);await b.close()
# con el mismo azar, los partidos dan igual con el parche y sin él mientras nadie pida irse
async def igual():
    global F;H=[];s0=None
    for f in['/tmp/banco/base.html','/tmp/banco/base.html','/tmp/banco/juego/index.html']:
        F=f
        async with async_playwright() as p:
            b,pg,err,ev=await abre(p);s0=s0 or await ev("()=>JSON.stringify(S)");H.append(await ev("""s0=>{S=JSON.parse(s0);PLANT.clear();S.jugN=(S.jugN||0)+1e6;let a=7;Math.random=()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
              S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n==='Montevideo Wanderers').id);const o=[];while(S.se.fecha<17){mcMejores();jugarFecha();o.push(hash(JSON.stringify([S.se.ligas,S.se.copas,S.mc.en,S.mc.pj,S.mc.plata])));}return[o,Object.values(S.mc.bq||{}).map(b=>b.s||0).join('')]}""",s0));await b.close()
    for n,h in(('control',H[1]),('parche',H[2])):print(n,'iguales' if H[0][0]==h[0] else 'DISTINTOS',len(h[0]),'fechas',h[1],[i for i,(x,y) in enumerate(zip(H[0][0],h[0])) if x!=y][:3])
if sys.argv[1:]==['fotos']:asyncio.run(fotos())
if sys.argv[1:]==['igual']:asyncio.run(igual())
