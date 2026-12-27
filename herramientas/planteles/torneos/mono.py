# Toques al azar en todas las pantallas de Torneos, con valores imposibles: nunca tiene que colgarse, romperse ni dejar algo que Deshacer no arregle
import sys;from base import corre
N=int(sys.argv[1]) if len(sys.argv)>1 else 40;SEM=int(sys.argv[2]) if len(sys.argv)>2 else 7
M='''async([vueltas,sem])=>{
 let a=sem;const R=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;},al=L=>L[Math.floor(R()*L.length)],or=x=>Array.isArray(x)?x.map(or):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,or(x[k])])):x,foto=()=>JSON.stringify(or([cdpPack(),CDP.p.H.oc]));
 const o={toques:0,lento:0,cual:'',roto:[],undo:[],pasa:0,rech:[],jug:0,mal:0,conErr:0,verr:{}},K=()=>ui.pk;
 for(let v=0;v<vueltas;v++){
  const L=[...CDP.p.C.values()],c=al(L);ui.pk.mas=0;pkTAbre(c.id,al(PKT_S[c.type].map(x=>x[0])));render();const antes=foto(),n0=CDP.p.un.length;const his=[];
  for(let i=0;i<26&&CDP.p.un.length-n0<34;i++){
   const B=[...document.querySelectorAll('[data-act^=pkT],[data-pkt],[data-pktb]')].filter(b=>!b.disabled&&!/^(pkTFoto|pkTDes)$/.test(b.dataset.act||'')&&b.offsetWidth);let e=al(B);if(R()<.75){const q=B.filter(b=>b.closest('.mc-p'));if(q.length)e=al(q);}
   const t=performance.now();let d;
   try{if(e.dataset.act){d='toca '+e.dataset.act+' '+e.dataset.v;e.click();}else{let x;if(e.tagName==='SELECT')x=al([...e.options]).value;else if(e.type==='number')x=al(['0','1','2','3','5','8','16','33','64','99','128','999','-4','1.5','']);else x=al(['Copa <img src=x onerror=alert(1)>','','Ñandú','A'.repeat(90),'san']);d='pone '+(e.dataset.pkt||'busca')+' = '+x;e.value=x;e.dispatchEvent(new Event(e.dataset.pktb?'input':'change',{bubbles:true}));render();pkTTras();}}
   catch(q){o.roto.push([d,q.message,(q.stack||'').split('\\n')[1]]);}
   if(!document.querySelector('.pkc')){o.roto.push([d,'sin pantalla']);break;}
   his.push(d);const ms=performance.now()-t;o.toques++;if(ms>o.lento){o.lento=Math.round(ms);o.cual=d;}if(ui.pk.err){o.conErr++;const z=ui.pk.err.replace(/\\d+/g,'#').replace(/“.*?”/g,'“”');o.verr[z]=(o.verr[z]||0)+1;}
   if(ui.pk.v!=='torneo'&&R()<.6&&CDP.p.C.size){pkTAbre(ui.pk.tor||[...CDP.p.C.keys()][0],'base');render();}
  }
  const mal=(await cdpRevisa()).filter(x=>x.g==='mal'&&!/arquero|Falta|repetid/.test(x.t));
  if(mal.length)o.mal++;else{try{const q=paqLimpia(JSON.parse(JSON.stringify(cdpPack()))).pk,er=validarPack(q);if(er.length)throw new Error(er[0]);paqTopes(q);o.pasa++;
    if(q.equipos.length<400){const S0=S;try{S=estadoDesdePack(clone(q));S.gid='prueba';PLANT.clear();CLAS_DE=null;S.miPais=ligas()[0].p;armarTemporada();if(S.se.total>420)throw new Error('fechas '+S.se.total);let g=0;while(!S.se.fin&&g++<1000)jugarFecha();if(!S.se.fin)throw new Error('no termina');nuevaTemporada();o.jug++;}finally{S=S0;PLANT.clear();CLAS_DE=null;usarPaises(S0?S0.paises:{});}}
   }catch(q){o.rech.push([q.message,(q.stack||'').split('\\n')[1],his.slice(-6)]);}}
  // cada arreglo que se ofrece tiene que arreglar
  for(const cc of [...CDP.p.C.values()])for(const x of pkTMira(cc)){o.avisos=(o.avisos||0)+1;if(!x.a||x.a[1].startsWith('irHist'))continue;const m0=pkTMira(cc).filter(q=>q.g==='mal').length,k0=CDP.p.un.length;if(k0-n0>38)break;pkTAbre(cc.id,x.s);const p=x.a[1].split('|'),r=PKT[p[0]](cc.id,...p.slice(1));PKT_M.k='';o.arr=(o.arr||0)+1;const L=pkTMira(cdpC(cc.id));if(r&&r.mal||L.some(q=>q.t===x.t)||L.filter(q=>q.g==='mal').length>m0)(o.noarr=o.noarr||[]).push([cc.id,x.t,x.a[1],r&&r.mal||L.map(q=>q.g+' '+q.t).join(' / ')]);while(CDP.p.un.length>k0)await cdpDeshacer();PKT_M.k='';}
  let g=0;while(CDP.p.un.length>n0&&g++<60)await cdpDeshacer();pkTOrdena();PKT_M.k='';const de=foto();if(de!==antes){let i=0;while(de[i]===antes[i])i++;o.undo.push([his.slice(-8),antes.slice(i-60,i+60),de.slice(i-60,i+60)]);}
 }
 o.noarr=(o.noarr||[]).slice(0,8);o.rech=o.rech.slice(0,4);o.roto=o.roto.slice(0,6);o.undo=o.undo.slice(0,2);return o;}'''
import json
async def c(x):
    for de,o in (('mundo',"{paises:['URU','ARG','BRA','BOL'],nombre:'Mono'}"),('cero',"{nombre:'Mono',n:4}")):
        assert (await x.crea(de,o)).get('ok')
        if de=='cero': await x.ev("()=>{ui.pk.paisT='MIO';for(const q of ['abajo','abajo','copa','super','repe'])PKT.nuevo(null,q);ui.pk.paisT='INT';PKT.nuevo(null,'grupos');render()}")
        r=await x.ev(M,[N,SEM]);print(de,json.dumps(r,ensure_ascii=False,indent=0)[:5000])
corre(c)
