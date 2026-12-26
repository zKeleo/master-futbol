// formatos.json -> texto apretado para mimundo.js. Los clubes no van: solo cuántos hay en cada liga, su nivel por puesto y de qué país son
const fs=require('fs'),o=JSON.parse(fs.readFileSync(__dirname+'/formatos.json','utf8')),J=JSON.stringify;
const CL=o.clubes,L=o.competiciones.filter(c=>c.type==='liga'),orden=[],en=new Set();
// slots: primero los de cada liga (los del país de la liga, los de afuera y al final los filiales), después los que no tienen liga
const lig=L.map(c=>{const g={};for(const t of c.teams){const[p,,f]=CL[t];const k=f?'*':p===c.p?'':p;(g[k]=g[k]||[]).push(t);en.add(t);}
  const ks=Object.keys(g).sort((a,b)=>(a==='*')-(b==='*')||a.length-b.length||(a<b?-1:1));ks.forEach(k=>orden.push(...g[k]));
  return[c,ks.map(k=>k+g[k].map(t=>CL[t][1]).sort((a,b)=>b-a).join('')).join(' ')];});
const sin={};for(const t in CL)if(!en.has(t))(sin[CL[t][0]]=sin[CL[t][0]]||[]).push(t);
const sinT=Object.keys(sin).map(p=>{orden.push(...sin[p]);return p+sin[p].map(t=>CL[t][1]).sort((a,b)=>b-a).join('');}).join(' ');
const ix=Object.fromEntries(orden.map((t,i)=>[t,i+1]));
const ran=l=>{const a=l.map(t=>ix[t]).sort((x,y)=>x-y),r=[];for(const x of a){const u=r[r.length-1];if(u&&u[1]===x-1)u[1]=x;else r.push([x,x]);}return r.map(([a,b])=>a===b?a.toString(36):a.toString(36)+'-'+b.toString(36)).join('.');};
const cont=Object.fromEntries(o.continentes.map(([n,p],i)=>[p.join(),i]));
const fu=f=>{const x=(f.desde||'')+(f.hasta!==f.desde?'-'+f.hasta:'');
  if(f.liga)return f.liga+' '+x+(f.abajo?'^':'');if(f.ultimas)return f.copa+' u'+f.ultimas;if(f.copa)return'@'+f.copa+' '+x+(f.sino?' '+f.sino:'');
  if(f.equipo)return'='+ix[f.equipo].toString(36);if(f.lista)return'#'+ran(f.lista)+' '+f.cuantos+(f.sino?' '+f.sino:'');
  const i=cont[f.paises.join()];return'%'+(i!=null?i:f.paises.join('.'))+' '+f.cuantos+' '+f.tope;};
const et=e=>{const x={...e};for(const k of['id','n','tipo','entran'])delete x[k];if(e.tipo==='todos'&&x.vueltas===1)delete x.vueltas;
  if(x.fijos&&/^e\d/.test(x.fijos[0][0]))x.fijos=x.fijos.map(l=>'#'+ran(l));else if(x.fijos)x.fijos=x.fijos.map(l=>l.join('.'));
  if(x.regiones)x.regiones=x.regiones.map(r=>r.p.join('.')+' '+r.z);if(x.puestos)x.puestos=x.puestos.map(p=>p.join('-')).join(' ');
  const en=(e.entran||[]).map(f=>f.e+' '+f.desde+(f.hasta!==f.desde?'-'+f.hasta:'')+(f.mejores?'*'+f.mejores:'')).join(',');
  return[e.id,e.n,(e.tipo==='todos'?'t':'l')+en,...(Object.keys(x).length?[x]:[])];};
const DEF={grupos:8,pasan:2,gruposIV:false,llavesIV:false,finalUnica:true,cruces:'posicion',orden:'puesto',cuando:'durante',formato:'todos',efecto:null};
const nomL=c=>c.tier===1?'Primera':'Segunda';
const out={l:lig.map(([c,nv])=>{const x={...c};for(const k of['id','type','name','p','tier','teams','baja'])delete x[k];if(x.formato==='iv')delete x.formato;if(x.etapas)x.etapas=x.etapas.map(et);
  if(!c.name.startsWith(nomL(c)))throw c.name;return[c.id,nv,c.baja?c.baja.n+'-'+c.baja.up:'',...(Object.keys(x).length?[x]:[])];}),s:sinT,
 c:o.competiciones.filter(c=>c.type==='copa').map(c=>{const x={...c};for(const k of['id','type','name','p','fuentes','inicio'])delete x[k];for(const k in DEF)if(J(x[k])===J(DEF[k]))delete x[k];if(x.etapas)x.etapas=x.etapas.map(et);if(x.efecto)x.efecto=Object.values(x.efecto).join(' ');if(x.sin&&!x.sin.length)delete x.sin;
  // el nombre: en las de un país se arma solo
  const m=/^(copa|copaliga|super)-/.exec(c.id);return[c.id,m||c.efecto?'':c.name,c.p==='INT'?'':c.p,c.fuentes.map(fu).join('|'),...(Object.keys(x).length?[x]:[])];})};
// las etapas repetidas (muchos países juegan igual) van una sola vez, al principio
const cu={},rep=[];for(const c of[...out.l,...out.c]){const x=c[c.length-1];if(x.etapas)for(const e of x.etapas)cu[J(e)]=(cu[J(e)]||0)+1;}
for(const c of[...out.l,...out.c]){const x=c[c.length-1];if(x.etapas)x.etapas=x.etapas.map(e=>{const k=J(e);if(cu[k]<2)return e;let i=rep.indexOf(k);if(i<0)i=rep.push(k)-1;return i;});}
out.e=rep.map(x=>JSON.parse(x));
const pa=Object.entries(o.paises).map(([k,v])=>k+v).join(),co=o.continentes.map(([n,p])=>n+':'+p.join(' ')).join();out.p=pa;out.k=co;
// las claves de adentro sin comillas: es código, no JSON
const js=J(out).replace(/"([A-Za-z_]\w*)":/g,'$1:').replace(/\btrue\b/g,'!0').replace(/\bfalse\b/g,'!1');
fs.writeFileSync(__dirname+'/formatos.min.txt',js);fs.writeFileSync(__dirname+'/orden.json',J(orden));
console.log('texto apretado',js.length,'con gzip',require('zlib').gzipSync(js).length,'clubes',orden.length);
for(const k of'lscepk')console.log(k,J(out[k]).length);
