import asyncio,json,sys,subprocess,time
from playwright.async_api import async_playwright
D='/home/claude/pq/';N=int(sys.argv[1]) if len(sys.argv)>1 else 3;SE=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '1').split(',')]
JS="""async([pk,N])=>__t('('+(async(pk,N)=>{
 const err=aplicarPack(pk);if(err.length)return{err};S.sinElegir=false;S.config.ritmo='todos';S.config.evolucion='real';
 const out={lv0:{},n:Object.keys(S.teams).length,copas:{},an:[]};for(const l of ligas())out.lv0[l.id]=l.teams.map(t=>S.teams[t].lv).sort((a,b)=>b-a);
 for(const c in S.se.copas)out.copas[c]=(S.se.copas[c].teams||[]).length;
 for(let y=0;y<N;y++){const t0=performance.now();while(!S.se.fin)jugarFecha();const h=S.hist[S.hist.length-1],a={ms:Math.round(performance.now()-t0),y:S.year,L:{},C:{}};
  for(const id in h.ligas){const T=h.ligas[id].tabla;let pj=0,g=0;for(const r of T){pj+=r[2]+r[3]+r[4];g+=r[5];}const mx=Math.max(...T.map(r=>r[1]/Math.max(1,r[2]+r[3]+r[4])));a.L[id]=[+mx.toFixed(3),+(2*g/pj).toFixed(3),T.length,(campeonesDe(h.ligas[id])||[]).filter(Boolean).length,(h.ligas[id].asc||[]).length,(h.ligas[id].desc||[]).length,pj/T.length];}
  for(const id in h.copas)a.C[id]=h.copas[id].champ?1:0;
  a.fil=Object.values(S.teams).filter(t=>t.filial&&ligaDe(t.id)&&ligaDe(t.id).tier===1).length;
  out.an.push(a);if(y<N-1)nuevaTemporada();}
 out.mb=JSON.stringify(S).length/1e6;ui.tab='inicio';render();return out;}).toString()+')')(pk,N)"""
async def main():
  srv=subprocess.Popen(['python3','-m','http.server','8772','-d','/home/claude/mundo-inventado/juego'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},service_workers='block');pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    await pg.goto('http://localhost:8772/index.html');await pg.wait_for_function('()=>window.__t')
    R={}
    F=[json.load(open(D+f+'.json')) for f in('sudamerica','europa','norteamerica','asia','africa','mundo')];M=F[-1]
    real={**M,'equipos':[{k:v for k,v in t.items() if k!='escudo'} for d in F for t in d['equipos']],'competiciones':[c for d in F for c in d['competiciones']],'clasicos':[k for d in F for k in d['clasicos']],'paises':{k:v for d in F for k,v in d['paises'].items()},'campeones':{k:v for d in F for k,v in d.get('campeones',{}).items()}};real.pop('une',None)
    for s in SE:
        for nom in(['real'] if '--real' in sys.argv else [])+['inv']:
            pk=real if nom=='real' else await pg.evaluate("s=>__t('mmArma('+s+')')",s);t=time.time();r=await pg.evaluate(JS,[pk,N]);R[f'{nom}{s}']=r
            print(nom,s,r.get('err'),r.get('n'),[a['ms'] for a in r.get('an',[])],round(r.get('mb',0),2),'MB',round(time.time()-t,1),'s errores',E[:4],flush=True);json.dump(R,open('/home/claude/mundo-inventado/sim.json','w'))
    await b.close()
  finally: srv.kill()
asyncio.run(main())
