# Actualizar sin andar cerrando y abriendo: el juego se fija solo si hay una versión nueva, la baja y ofrece cambiarse. El número lo pone pub.sh.
import re
P='/home/claude/master-futbol/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
rep("if('serviceWorker' in navigator&&isSecureContext){addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));}","""const JUEGO_V=0;
if('serviceWorker' in navigator&&isSecureContext){
  const sw=navigator.serviceWorker,habia=!!sw.controller,t0=performance.now();let reg=null,toco=false,lista=false;
  addEventListener('pointerdown',()=>{toco=true;},{once:true,capture:true});
  const busca=()=>{if(reg&&navigator.onLine!==false)reg.update().catch(()=>{});};
  addEventListener('load',()=>sw.register('sw.js',{updateViaCache:'none'}).then(r=>{reg=r;busca();setInterval(busca,6e5);}).catch(()=>{}));
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)busca();});
  const cambia=async()=>{try{if(!S.sinElegir)guardarYa();for(let i=0;i<40&&PG.escribe;i++)await new Promise(ok=>setTimeout(ok,100));}catch(e){}(window.top||window).location.reload();};
  // recién abierto y sin tocar nada, se cambia solo; si ya estás jugando, avisa y elegís cuándo. Nunca aparece encima de un partido
  const avisa=()=>{const v=document.querySelector('.ptd,.jg'),a=document.getElementById('nueva');if(v||a){if(v&&a)a.remove();return;}document.body.insertAdjacentHTML('beforeend','<div id="nueva" role="status"><span>Hay una versión nueva</span><button class="btn prim">Actualizar</button></div>');document.querySelector('#nueva button').onclick=e=>{e.stopPropagation();e.target.disabled=true;cambia();};};
  sw.addEventListener('controllerchange',()=>{if(!habia||lista)return;lista=true;if(!toco&&performance.now()-t0<15e3)return void cambia();avisa();setInterval(avisa,1500);});
}""")
rep("${fila('Créditos y privacidad','',bot('cfCred','Leer'))}","${fila('Créditos y privacidad',JUEGO_V?'Versión '+JUEGO_V:'',bot('cfCred','Leer'))}")
k=s.index("</style>");s=s[:k]+"#nueva{position:fixed;left:50%;bottom:max(12px,var(--sab,0px));z-index:60;display:flex;align-items:center;gap:14px;transform:translateX(-50%);padding:7px 10px 7px 18px;border:1.5px solid var(--bd2,#4A78C4);border-radius:10px;background:#192950;color:var(--texto);font-weight:600;white-space:nowrap;animation:nuevaEnt .22s var(--salida)}body.en-inicio #nueva{top:max(10px,var(--sat,0px));bottom:auto}#nueva .btn{margin:0!important;min-height:44px;padding:0 20px}@keyframes nuevaEnt{from{opacity:0;transform:translate(-50%,10px)}}\n"+s[k:]
open(P,'w').write(s)
g='/home/claude/master-futbol/sw.js';w=open(g).read()
w=w.replace("c.addAll(ARCHIVOS))","c.addAll(ARCHIVOS.map(a => new Request(a, { cache: 'reload' }))))").replace("const red = fetch(e.request).then(","const red = fetch(e.request.url, { cache: 'no-cache' }).then(").replace("// Con internet, busca la versión nueva en segundo plano y la usa la próxima vez que se abra.","// Con internet, busca la versión nueva en segundo plano; el juego avisa cuando está lista.\n// 'reload' y 'no-cache': si no, el navegador puede dar una copia vieja que guardó hace unos minutos.")
assert "cache: 'reload'" in w and "cache: 'no-cache'" in w
open(g,'w').write(w);print('version ok')
