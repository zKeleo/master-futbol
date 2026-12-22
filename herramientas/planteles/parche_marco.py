# En el celular el juego se ve siempre acostado, sin el cartel de "girá el celular": la página es un marco y el juego va adentro, girado si hace falta.
# Va en un marco y no con CSS sobre el body porque así los tamaños, las reglas de pantalla y el desplazamiento son los de un celular acostado de verdad.
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
i=s.index("#girar{display:none}");j=s.index("@keyframes gira{",i);j=s.index("\n}\n",j)+3;s=s[:i]+s[j:]
i=s.index('<div id="girar"');j=s.index("</div>",i)+6;s=s[:i]+s[j:].lstrip("\n")
assert 'girar' not in s.replace('girar el','').replace('girar la',''),re.findall('.{40}girar.{40}',s)[:3]
n=s.count('env(safe-area-inset-')
s=re.sub(r'env\(safe-area-inset-(t|r|b|l)(\w+)\)',r'var(--sa\1,env(safe-area-inset-\1\2))',s);assert n>10
js="""<script>
(function(){
  var chico=Math.min(screen.width,screen.height)<=600;
  if(self!==top||window.MFApp||!chico||!window.matchMedia||!matchMedia('(pointer:coarse)').matches)return;
  // lo que sigue de la página queda como texto que no se usa: el juego se carga una sola vez, en el marco
  document.write('</head><body><div id="marco"></div><plaintext style="display:none">');
  var d=document,h=d.documentElement,b=d.body,m=d.getElementById('marco'),f=d.createElement('iframe'),p=d.createElement('div'),z=d.createElement('div');
  h.style.cssText='background:#0A1329;height:100%;overflow:hidden';b.style.cssText='margin:0;height:100%;overflow:hidden;background:#0A1329';
  p.style.cssText='position:fixed;visibility:hidden;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)';
  f.name='juego';f.title='Master Fútbol';f.setAttribute('allow','fullscreen; clipboard-write; web-share');f.src=location.href;
  // el juego ocupa solo lo que la cámara y las puntas redondeadas dejan libre: del lado de la cámara, todo lo que pide el celular; del otro, un poco
  function mide(){
    var w=innerWidth,a=innerHeight,v=a>w,c=getComputedStyle(p),n=function(x){return parseFloat(c['padding'+x])||0;},gi=screen.orientation?screen.orientation.angle:window.orientation||0,
      iz=v?n('Top'):n('Left'),de=v?n('Bottom'):n('Right'),ab=v?n('Left'):n('Bottom'),W=v?a:w,H=v?w:a;
    if(!v&&Math.abs(iz-de)<2){if(gi===270||gi===-90)iz=Math.min(iz,22);else de=Math.min(de,22);}else if(v)de=Math.min(de,22);
    // detrás de la cámara sigue el estadio, fuera de foco
    z.style.cssText='position:fixed;left:0;top:0;transform-origin:0 0;background:url(estadio.webp) center/cover;filter:blur(9px) brightness(.55);width:'+W+'px;height:'+H+'px;transform:'+(v?'translateX('+w+'px) rotate(90deg)':'none');
    f.style.cssText='position:fixed;border:0;display:block;transform-origin:0 0;width:'+(W-iz-de)+'px;height:'+H+'px;'+(v?'left:0;top:0;transform:translate('+w+'px,'+iz+'px) rotate(90deg)':'left:'+iz+'px;top:0');
    try{var e=f.contentDocument.documentElement;[['t',v?n('Right'):n('Top')],['r',0],['b',ab],['l',0]].forEach(function(x){e.style.setProperty('--sa'+x[0],x[1]+'px');});}catch(x){}
  }
  m.appendChild(z);m.appendChild(p);m.appendChild(f);mide();f.addEventListener('load',function(){mide();try{f.contentWindow.focus();}catch(x){}});
  addEventListener('resize',mide);addEventListener('orientationchange',function(){setTimeout(mide,250);});
  if('serviceWorker' in navigator&&isSecureContext)navigator.serviceWorker.register('sw.js').catch(function(){});
  // como en una app: con el primer toque pasa a pantalla completa y queda trabado en horizontal. Instalado ya abre así (manifest).
  // El iPhone no deja trabarlo desde el navegador: ahí queda girado por el marco.
  var ya=false,puesto=matchMedia('(display-mode:fullscreen)').matches||matchMedia('(display-mode:standalone)').matches||navigator.standalone;
  function traba(){try{var o=screen.orientation;if(o&&o.lock)return o.lock('landscape').catch(function(){});}catch(x){}}
  window.trabar=function(){if(ya)return;ya=true;if(puesto){traba();return;}
    var q=h.requestFullscreen&&h.requestFullscreen({navigationUI:'hide'});if(q&&q.then)q.then(function(){traba();setTimeout(mide,60);},function(){ya=false;});};
  // si salió de la pantalla completa (o volvió de otra aplicación), el próximo toque la pone de nuevo
  d.addEventListener('fullscreenchange',function(){if(!d.fullscreenElement&&!puesto)ya=false;setTimeout(mide,60);});
})();
</script>
"""
i=s.index("<style>");s=s[:i]+js+s[i:]
# adentro del marco girado Chrome no desplaza la página entera con el dedo, pero sí un bloque: el juego se desplaza en #rueda
k='<aside id="panel" aria-label="Detalle"></aside>\n';assert s.count(k)==1
s=s.replace(k,k+"""<script>if(self!==top&&window.name==='juego'){document.documentElement.classList.add('marco');const r=document.createElement('div');r.id='rueda';document.body.insertBefore(r,document.getElementById('top'));r.append(document.getElementById('top'),document.getElementById('tabs'),document.getElementById('vista'));window.scrollTo=(x,y)=>{r.scrollLeft=0;r.scrollTop=y;};addEventListener('click',()=>{try{parent.trabar();}catch(e){}},true);}</script>
""")
assert s.count('scrollY')==1;s=s.replace('window.scrollY','scrollY').replace('scrollY',"((document.getElementById('rueda')||{}).scrollTop||scrollY)")
# el portal abierto frena los resultados de a uno (cada uno redibuja) y conserva por dónde ibas leyendo
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("if(!R||R.pausa||ui.pvf||","if(!R||R.pausa||ui.pvf||ui.portal||")
rep("  $('#vista').innerHTML=tiPant()","  const hj=$('.pt-hoja'),hjS=hj?hj.scrollTop:0;\n  $('#vista').innerHTML=tiPant()")
rep("  if(ui.irCopa){","  if(hjS){const h=$('.pt-hoja');if(h)h.scrollTop=hjS;}\n  if(ui.irCopa){")
i=s.index("</style>");s=s[:i]+"""/* en el marco del celular */
html.marco{--ox:auto}html.marco,html.marco body{height:100%;overflow:hidden}html.marco body{padding:0}
#rueda{position:fixed;inset:0;overflow:hidden auto;overscroll-behavior:none;scrollbar-width:none;padding:var(--sat,0px) var(--sar,0px) var(--sab,0px) var(--sal,0px)}body.fija #rueda{padding:0;overflow:hidden}
.mcw{padding-left:max(3vw,16px,var(--sal,0px));padding-right:max(3vw,16px,var(--sar,0px));padding-bottom:max(10px,var(--sab,0px))}#panel,.pt-hoja{padding-right:max(16px,var(--sar,0px))!important}
/* con el portal o una ficha abiertos, lo de atrás queda quieto y se mueve solo la hoja */
#rueda:has(.pt-hoja),body:has(#panel.ab) #rueda{overflow:hidden}html:has(.pt-hoja):not(.marco){overflow:hidden}.pt-hoja{align-self:auto;height:100%;box-sizing:border-box}.pt-hoja,#panel{overscroll-behavior:contain;-webkit-overflow-scrolling:touch}.pt-velo,#velo{touch-action:none}
"""+s[i:]
# girado, Chrome mira el dedo en la pantalla y no en el juego: un bloque con el costado cerrado (overflow:hidden auto) no se movía
s=s.replace('overflow:hidden auto','overflow:var(--ox,hidden) auto')
open(f,'w').write(s);print('marco ok')
