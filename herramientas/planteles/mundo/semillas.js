// muchos mundos enteros: node semillas.js cuántos
const A=require('./arma_mimundo.js'),fs=require('fs'),vm=require('vm'),c={console};vm.createContext(c);vm.runInContext(fs.readFileSync(__dirname+'/mimundo.js','utf8')+';globalThis.X={mmArma,mmLim,MM_LARGO}',c);
const{mmArma,mmLim}=c.X,cfg=require('./control.js')(mmLim),C=cfg.indice(A.REAL),exact=new Set(A.REAL.map(mmLim)),suf=new Set(A.REAL.map(cfg.suf)),N=+process.argv[2]||200;
let tot=0,ch={igual:0,sufijo:0,cerca:0},rep=0,fea=0,lar=0,sinN=0,dif=new Set(),t0=Date.now(),mx=0,ms=0,sr=0,pe={},top={},est={},igu=[],mc=new Map(),der=0,clT=0,nivOk=0;const F=JSON.parse(fs.readFileSync(__dirname+'/formatos.json')),nivF=JSON.stringify(F.competiciones.filter(c=>c.type==='liga').map(c=>c.teams.map(t=>F.clubes[t][1]).sort()));
for(let s=1;s<=N;s++){const t=Date.now(),p=mmArma(s);ms=Math.max(ms,Date.now()-t);const v=new Set(),T=Object.fromEntries(p.equipos.map(t=>[t.id,t])),sg=new Set();
  for(const t of p.equipos){tot++;const k=mmLim(t.n);if(v.has(k))rep++;v.add(k);dif.add(t.n);if(/ \d+$/.test(t.n))sinN++;mx=Math.max(mx,t.n.length);if(sg.has(t.p+t.s))sr++;sg.add(t.p+t.s);if(!/^[A-Z]{3}$/.test(t.s))fea++;est[t.k[0]]=(est[t.k[0]]||0)+1;
    let q=mc.get(t.n);if(q===undefined){q=exact.has(k)?1:suf.has(cfg.suf(t.n))?2:C.busca(t.filial?t.n.replace(/ (B|II)$/,''):t.n,2)?3:0;mc.set(t.n,q);}if(q){ch[['','igual','sufijo','cerca'][q]]++;if(igu.length<20)igu.push(t.p+' '+t.n+' ~ '+C.busca(t.n,2));}}
  if(JSON.stringify(p.competiciones.filter(c=>c.type==='liga').map(c=>c.teams.map(t=>T[t].lv).sort()))===nivF)nivOk++;
  for(const[a,b]of p.clasicos){clT++;if(T[a].info.ciudad===T[b].info.ciudad&&T[a].p===T[b].p)der++;}
  const l=p.competiciones.find(c=>c.id==='uru1');top[T[l.teams.slice().sort((a,b)=>T[b].lv-T[a].lv)[0]].n]=1;}
console.log({mundos:N,clubes:tot,nombresDistintos:dif.size,choques:ch,ejemplos:igu,repetidosEnUnMundo:rep,siglasRepetidasEnUnPaís:sr,siglasMal:fea,sinNombre:sinN,largoMax:mx,msMax:ms,msMedio:(Date.now()-t0)/N,nivelesIguales:nivOk,clasicosMismaCiudad:der+'/'+clT,campeonesDistintosURU:Object.keys(top).length});
const z=Object.values(est).reduce((a,b)=>a+b);console.log('estilos',Object.entries(est).sort((a,b)=>b[1]-a[1]).map(([k,v])=>k+' '+(100*v/z).toFixed(1)).join(', '));
