from base import *
D=open(M+'pru/demo.json').read()
exec(open(M+'pru/fotos.py').read().split('async def foto')[0].split('from base import *')[1])
Q1="""()=>{const o={},t=S.mc.club;
 // plata según la importancia, con la misma suerte
 const base=partidaTxt(),juega=(im)=>{S=normalizar(JSON.parse(base));for(const c of S.comps){if(im)c.imp=im;else delete c.imp;}for(const c of Object.values(S.se.copas))if(im)c.def.imp=im;else delete c.def.imp;__sem(9);while(!S.se.fin)jugarFecha();const u=S.mc.his[S.mc.his.length-1];return{premios:Math.round(S.mcEco[t].an.premios||0),entradas:Math.round(S.mcEco[t].an.entradas),conf:S.mc.conf,cop:u.cop,cf:u.cf,pos:u.pos,hin:+S.mcEco[t].hin.toFixed(3),azar:Math.random()};};
 for(const i of[0,1,3,5])o['imp'+i]=juega(i);S=normalizar(JSON.parse(base));
 o.fechas=Object.entries(S.se.copas).map(([k,c])=>[c.def.name,c.def.tramo,c.fechas,S.se.L]);
 const j=S.jug[t].find(j=>j[14]);o.jug=[ctFin(t,j),ctCl(t,j,1e6),suCobra(t,j),valorJ(j,t),mcJ(jk(j))===j];
 const V=q=>{if(q)S.config.mercado=q;else delete S.config.mercado;return[0,1,5,11,12,20].map(f=>{S.se.fecha=f;const v=mrcVentana();return(v.ab?'A':'-')+v.id+v.cierra;}).join(' ');};o.v={normal:V(),siempre:V('siempre'),inicio:V('inicio')};S=normalizar(JSON.parse(base));
 const r=Object.keys(S.teams).find(x=>S.teams[x].n==='Nube Alta');S.mc.pv=pvNuevo(ligas()[0].id,t,r,0);o.cam=S.mc.pv.cam;o.kits=[mjKit(t,S.mc.pv).kit.a,mjKit(r,S.mc.pv).kit.a,mjKit(t).kit.a,mjKit(r).kit.a];delete S.mc.pv;S=normalizar(JSON.parse(base));
 o.val=[valorDe(75,75,27,{p:S.teams[t].p,lv:75}),valorDe(75,75,27,{p:'URU',lv:75}),contClub(S.teams[t].p),msTal(S.teams[t].p)];return o;}"""
Q2="""async m=>{S.config.ritmo='todos';const E=[],H=[];try{for(let y=0;y<6;y++){let i=0;while(!S.se.fin&&i++<300){if(S.mj&&S.mj.le)mjCura();jugarFecha(true);if(S.mj&&S.mj.sl){H.push(S.year+S.mj.sl.k);if(i%2)slSimula();else{ui.tab='mjConv';vMjConv();slSimula();}}if(S.mj&&S.mj.ver){vMjTor();H.push(S.year+'ver'+S.mj.ver);}}for(const v of[vResumen,vPalmares,vLigas,vCopas,vEquipos])v();if(S.mj)S.mj.of=[];if(S.mc&&!S.mj)S.mc.ofs=[];if(y<5)nuevaTemporada();}}catch(x){E.push(String(x.stack).slice(0,400));}
 const n=Object.values(S.jug).flat(),x=n.filter(j=>j[14]);guardarYa();const t=partidaTxt();const r=await paqDeArchivo(new File([packTexto(exportarPack())],'z.json'));return{E,año:S.year,sel:[...new Set(H)].join(' '),muH:S.mj&&S.mj.muH,conX:x.length,vale:x.map(j=>[j[0],j[5],Math.round(valorJ(j,Object.keys(S.jug).find(k=>S.jug[k].includes(j)))/1e6)]),reimporta:r.mal||r.prev.avisos,usaPaises:[SEL_CONF.MIO,NACION.MIO,SEL_COL.MIO]};}"""
async def main(b):
    pg=await pagina(b);print(await pg.ev(ENTRA,[D,'mc']));r=await pg.ev(Q1);[print(' ',k,json.dumps(v,ensure_ascii=False)) for k,v in r.items()];print(pg.err)
    # cerrar y volver a abrir: las imágenes vuelven; y al pasar a otra partida los países quedan como estaban
    await pg.ev("()=>{guardarYa()}");await pg.wait_for_timeout(1500);await pg.reload();await pg.wait_for_function("()=>window.__t&&__t('()=>!!S&&!!S.se&&Object.keys(ESC).length>0')()",timeout=20000);print('reabre',await pg.ev("()=>[S.pack.nombre,Object.keys(ESC),SEL_CONF.MIO,!!msTela(kitT(S.teams[S.mc.club]))]"))
    print('otra partida',await pg.ev("async()=>{await ptNueva();return[S.gid,SEL_CONF.MIO,NACION.MIO,SEL_COL.MIO,Object.keys(FICHAS),Object.keys(ESC).length]}"),pg.err);await pg.context.close()
    for m in('sim','mc','mj'):
        pg=await pagina(b);await pg.ev(ENTRA,[D,m]);print(m,json.dumps(await pg.ev(Q2,m),ensure_ascii=False)[:1500],pg.err);await pg.context.close()
corre(main)
