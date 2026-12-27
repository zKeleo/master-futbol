// Toca todo lo que se ve, primero lo menos tocado, y escribe una marca en cada campo. Devuelve qué pantallas dibujó. No toca: borrar, archivos, bajar, reset.
(async({ms,sem,marca,no,solo})=>{
  let a=sem||7;const R=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
  const NO=new RegExp('^('+(no||'packArchivo|partidaArchivo|packLink|bvBajar|bvCancelar|reset|paBorrar|cfBorra|cfCompras|hastaFin|varias|borrarLiga|borrarCopa|cambiarPack|crEmpezar|crAzar|paNueva|nmModo|bvModo|paAbrir|bvSin|cargar|copiar')+')$');
  const n=window.RC_=window.RC_||{},t0=performance.now(),esp=x=>new Promise(r=>setTimeout(r,x)),ER=window.ER_=window.ER_||[];let toques=0,vacio=0;
  const ve=e=>{const r=e.getBoundingClientRect();return r.width>1&&r.height>1&&getComputedStyle(e).visibility!=='hidden'};
  while(performance.now()-t0<ms){
    const P=document.querySelector('#panel.ab'),raiz=P&&R()<.93?P:document;
    let B=[...raiz.querySelectorAll('[data-act]')].filter(b=>!b.disabled&&!NO.test(b.dataset.act)&&(!solo||new RegExp(solo).test(b.dataset.act))&&ve(b)),C=[...raiz.querySelectorAll('[data-ch]')].filter(b=>!b.disabled&&b.type!=='file'&&ve(b));
    const X=[...B.map(b=>[b,b.dataset.act+'|'+(b.dataset.v&&b.dataset.v.length<9&&!/\d{2}|\|/.test(b.dataset.v)?b.dataset.v:'')]),...C.map(c=>[c,'#'+c.dataset.ch])];
    const otros=[...document.querySelectorAll('#deb button,.tn-z button,.jg button:not([data-act]),.ptd button:not([data-act]),[data-pnl]')].filter(ve);for(const o of otros)X.push([o,'~'+(o.className||'b').slice(0,12)]);
    if(!X.length){vacio++;if(vacio>40){try{__t('()=>{ui.panel=null;ui.tab="inicio";render()}')()}catch(e){}vacio=0;}await esp(60);continue;}vacio=0;
    let m=X[0],mv=1e9;for(const x of X){const v=(n[x[1]]||0)+R()*1.6+(/^(cerrar|paVolver|bvVolver|crSalir|cambiarPais|mcSalir)/.test(x[1])?3:0);if(v<mv){mv=v;m=x;}}
    n[m[1]]=(n[m[1]]||0)+1;const e=m[0];toques++;
    try{
      if(e.dataset.ch){const k=e.dataset.ch;if(e.tagName==='SELECT'){const o=[...e.options].filter(o=>!o.disabled);if(o.length)e.value=o[Math.floor(R()*o.length)].value;}
        else if(e.type==='number'||e.type==='range')e.value=String((+e.min||0)+Math.floor(R()*((+e.max||20)-(+e.min||0)+1)));
        else if(e.type==='color')e.value='#'+Math.floor(R()*0xffffff).toString(16).padStart(6,'0');
        else if(marca){const t=marca[k]||marca['*'];const mx=e.maxLength>0?e.maxLength:99;e.value=(t.length>mx?t.slice(0,mx):('A'+Math.floor(R()*99)+t)).slice(0,mx);}else e.value='Prueba '+Math.floor(R()*999);
        e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}
      else{if(/^(crPegarOk)$/.test(e.dataset.act||'')){const t=document.querySelector('#crTxt');if(t&&marca)t.value='uno'+marca.crTxt+'\ndos'+marca.crTxt+'\ntres\ncuatro';}
        if(e.dataset.act==='crearEq'){const t=document.querySelector('#nuevoNom');if(t&&marca)t.value='Eq'+toques+marca.nuevoNom;}
        e.click();}
    }catch(x){ER.push((e.dataset.act||e.dataset.ch||'')+' '+String(x).slice(0,160));}
    await esp(toques%9?4:26);
  }
  return{toques,claves:Object.keys(n).length};
})
