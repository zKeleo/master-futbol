// arma mimundo.js: mete los formatos, los nombres y los números de lo que no se puede usar (se comparan TODOS los nombres posibles, no una muestra)
const fs=require('fs'),D=__dirname+'/',vm=require('vm'),L=f=>fs.readFileSync(D+f,'utf8').trim(),base=L('mimundo_base.js').replace('/*FORMATOS*/',()=>L('formatos.min.txt')).replace('/*NOMBRES*/',()=>L('nombres.txt')).replace('/*JUGADORES*/',()=>L('jugadores.txt')).replace('/*EXTRANJEROS*/',()=>L('extranjeros.txt')).replace('/*TORNEOS*/',()=>L('torneos.txt'));
const JJ=JSON.parse(L('listas_juego.json')); // las listas que ya están en el juego
const carga=no=>{const c={console,mmJuego:p=>JJ[p]||null};vm.createContext(c);vm.runInContext(base.replace('/*NO*/',no)+';globalThis.X={mmArma,mmLim,mmH,mmReal,MM_C,mmLug,mmMol,mmPal,MM_LARGO,MM_JN,mmListas,MM_F,MM_XT,mmNombre,mmArma}',c);return c.X;};
const P='/home/claude/pq/',F=['sudamerica','europa','norteamerica','asia','africa','mundo'].map(f=>JSON.parse(fs.readFileSync(P+f+'.json','utf8'))),E=F.flatMap(d=>d.equipos);
const X=carga(''),lim=X.mmLim,cfg=require('./control.js')(lim);
const REAL=[...new Set([...E.map(t=>t.n),...E.map(t=>t.info&&t.info.completo).filter(Boolean),...L('famosos.txt').replace(/\n/g,',').split(',').map(x=>x.trim()).filter(Boolean)])];
const CIU=[...new Set(E.map(t=>t.info&&t.info.ciudad).filter(Boolean).flatMap(c=>[c,...c.split(/[,(/]/).map(x=>x.trim())]))].filter(x=>x.length>2);
const propio=cfg.propios(E,L('famosos.txt'),L('barrios.txt'));
module.exports={carga,REAL,CIU,E,F,cfg,propio};
if(require.main===module){
  const C=cfg.indice(REAL),V=cfg.indice([...CIU,...REAL.map(cfg.nucleo).filter(x=>x.length>3)]),no=new Set(),malos={lugar:[],nombre:[]};
  // 1. lugares: iguales o casi iguales a una ciudad con club o a la palabra que distingue a un club
  const lug={};for(const p in X.MM_C){const c=X.MM_C[p];if(!c.l)continue;for(const l of X.mmLug(c).flat()){const q=V.busca(l,1)||propio(p,l);if(q){no.add(X.mmH(l));malos.lugar.push(l+' ~ '+q);}}}
  // 2. nombres completos: todos los moldes por todos los lugares y palabras de cada país
  const junta=p=>{const c=X.MM_C[p];if(!c.de)return[[X.mmLug(c).flat(),X.mmMol(c.m).map(x=>x[0]),X.mmPal(c.w)]];return c.de.flatMap(junta).map(([l,m,w])=>[l,[...X.mmMol(c.m.replace('!','')).map(x=>x[0]),...m],[...X.mmPal(c.w),...w]]);};
  let n=0;const vis=new Set();for(const p in X.MM_C)for(const[l,m,w]of junta(p))for(const o of m)for(const q of o.includes('@')?w:[''])for(const g of o.includes('{}')?l:['']){const s=o.replace('@',q).replace('{}',g).replace(/ de El /,' del ');if(s.length>X.MM_LARGO||vis.has(s)||g&&no.has(X.mmH(g)))continue;vis.add(s);n++;const z=C.busca(s,2)||propio(p,s);if(z){no.add(X.mmH(s));malos.nombre.push(p+' '+s+' ~ '+z);}}
  // 3. futbolistas: todos los pares posibles de nombre y apellido de cada lista contra los planteles de los paquetes y una lista de retirados conocidos
  const jug=new Set([...E.flatMap(t=>(t.pl||[]).map(j=>lim(j[0]))),...(L('retirados.txt')+'\n'+L('retirados2.txt')).replace(/\n/g,',').split(',').map(lim)]);let nj=0,cj=0;const ej=[],vj=new Set();
  // los países con club y los que solo aportan extranjeros. Donde el apellido va primero se prueban los dos órdenes
  const PJ=new Set([...X.MM_F.p.split(',').map(x=>x.slice(0,3)),...Object.values(X.MM_XT).flatMap(d=>d.flatMap(x=>x[1].map(y=>y[0])))]),sinL=[];
  for(const k of PJ){const x=X.mmListas(k);if(!x){sinL.push(k);continue;}for(const a of x[0])for(const b of x[1]){const s=lim(a+' '+b),z=lim(b+' '+a);if(vj.has(s))continue;vj.add(s);nj++;const ap=/^(KOR|PRK|CHN|TPE|HKG|VIE)$/.test(k);if(jug.has(s)||ap&&jug.has(z)){cj++;no.add(X.mmH(s));if(ap)no.add(X.mmH(z));if(cj%250===0)ej.push(s);}}}
  if(sinL.length)console.log('PAISES SIN LISTA DE NOMBRES',sinL.join());
  const S=[...no].sort().join(' ');fs.writeFileSync(D+'mimundo.js',base.replace('/*NO*/',S)+'\n');
  fs.writeFileSync(D+'control_malos.json',JSON.stringify(malos,null,1));
  console.log('reales',REAL.length,'ciudades',CIU.length,'| lugares sacados',malos.lugar.length,'| nombres posibles',n,'sacados',malos.nombre.length,'| pares de jugadores',nj,'reales',cj,ej.join(', '));
  const zl=require('zlib'),t=fs.readFileSync(D+'mimundo.js');console.log('mimundo.js',t.length,'con gzip',zl.gzipSync(t).length,'| no',S.length);
}
