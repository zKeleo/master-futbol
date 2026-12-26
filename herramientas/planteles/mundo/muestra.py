import asyncio,subprocess,time,json
from playwright.async_api import async_playwright
O='/home/claude/mundo-inventado/'
async def main():
  srv=subprocess.Popen(['python3','-m','http.server','8772','-d',O+'juego'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch();pg=await(await b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,service_workers='block')).new_page()
    await pg.goto('http://localhost:8772/index.html');await pg.wait_for_function('()=>window.__t');await pg.wait_for_timeout(800);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    print(await ev("()=>{let mal=0,ig=0;for(let s=1;s<=60;s++){const a=mmArma(s);if(validarPack(a).length)mal++;if(s<9&&JSON.stringify(a)===JSON.stringify(mmArma(s)))ig++;}return{mundos:60,noValidos:mal,igualesConLaMismaSemilla:ig+'/8'}}"))
    m=await ev("""()=>{aplicarPack(mmArma(7));S.sinElegir=false;S.config.ritmo='todos';S.miPais='URU';usarMiPais();
      const NC={r:'rojo',R:'granate',a:'azul',A:'azul marino',c:'celeste',v:'verde',V:'verde oscuro',y:'amarillo',n:'negro',b:'blanco',m:'violeta',o:'naranja',t:'verde agua',p:'rosado'},col=h=>{for(const k in MM_TIN)if(MM_TIN[k].split(' ').includes(h.slice(1)))return NC[k];return h;};
      const cont={URU:'sud',ARG:'sud',BRA:'sud',ESP:'eur',ENG:'eur',ITA:'eur',MEX:'nor',JPN:'asi'};
      return{semilla:7,nota:'Una muestra de un mundo. En otra partida los nombres, los colores y los grandes son otros.',paises:Object.keys(cont).map(p=>{const l=ligas().find(l=>l.p===p&&l.tier===1),T=l.teams.map(t=>S.teams[t]).sort((a,b)=>b.lv-a.lv),ck=S.clasicos.find(k=>l.teams.includes(k[0]));
       return{pais:PAISES[p],liga:l.name,segunda:(ligas().find(l=>l.p===p&&l.tier===2)||{}).name||null,copas:copas().filter(c=>c.p===p&&!c.efecto).map(c=>c.name),copasInternacionales:copas().filter(c=>c.id.startsWith(cont[p])).map(c=>c.name),clasico:ck&&[nombre(ck[0]),nombre(ck[1]),ck[2]],
        clubes:T.slice(0,10).map(t=>({nombre:t.n,sigla:t.s,ciudad:t.info.ciudad,colores:[t.c1,t.c2],coloresNombre:col(t.c1)+' y '+col(t.c2),camiseta:KIT_N[t.k[0]],k:t.k,nivel:Math.round(t.lv)})),jugadores:S.jug[T[0].id].slice(0,5).map(j=>({nombre:j[0],puesto:PUESTO[j[2]],edad:S.year-j[4],nivel:j[5],club:T[0].n}))}})}}""")
    json.dump(m,open(O+'muestra.json','w'),ensure_ascii=False,indent=1)
    for x in m['paises']: print(x['pais'],'|',x['liga'],'|',', '.join(x['copas']),'|',x['clasico'],'\n  ',', '.join(f"{c['nombre']} ({c['sigla']}, {c['coloresNombre']}, {c['camiseta'].lower()}, {c['nivel']})" for c in x['clubes']),'\n  ',', '.join(j['nombre'] for j in x['jugadores']))
    async def foto(n): await pg.wait_for_timeout(500);await pg.screenshot(path=O+n)
    await ev("()=>{for(let i=0;i<14;i++)jugarFecha();ui.tab='ligas';render();document.querySelector('.tp')?.scrollIntoView();scrollBy(0,-70)}");await foto('captura-1-uruguay.png')
    await ev("()=>{while(!S.se.fin)jugarFecha();ui.tab='copas';ui.copa='sud-1';render();const x=[...document.querySelectorAll('#vista *')].find(x=>/^ll/.test(x.className)&&x.clientHeight>150);if(x){x.scrollIntoView();}}");await foto('captura-2-copa.png')
    await ev("()=>{scrollTo(0,0);ui.pais='ENG';ui.liga='eng1';ui.tab='temporada';render();const b=[...document.querySelectorAll('.chip')].find(b=>b.textContent==='Inglaterra');b&&b.click();}");await foto('captura-3-campeon.png');await b.close()
  finally: srv.kill()
asyncio.run(main())
