# La pantalla de carga: la imagen del estadio con la barra que se llena. Se corre último.
R='/home/claude/'
f=R+'master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep('<title>Master Fútbol</title>\n','<title>Master Fútbol</title>\n<link rel="preload" as="image" href="carga.webp">\n')
rep('<body>\n','''<body>
<div id="carga" aria-hidden="true"><i></i><div><img src="carga.webp" alt="" width="1344" height="756"><b></b></div></div>
<script>try{if(sessionStorage.getItem('mf-carga'))document.getElementById('carga').remove();}catch(e){}</script>
''')
css="""/* la pantalla de carga: la imagen entera, y a los costados la misma imagen borrosa. La barra va en porcentajes de la imagen */
#carga{position:fixed;inset:0;z-index:200;display:grid;place-items:center;overflow:hidden;background:#0A1428}#carga>i{position:absolute;inset:-40px;background:url(carga.webp) center/cover;filter:blur(22px) brightness(.62)}
#carga>div{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(100vw,calc(100vh*16/9));width:min(100vw,calc(100dvh*16/9));aspect-ratio:16/9}#carga img{display:block;width:100%;height:100%}#carga b{position:absolute;left:34.55%;top:92.1%;width:30.95%;height:2.35%;clip-path:polygon(1.9% 0,98.1% 0,100% 50%,98.1% 100%,1.9% 100%,0 50%);overflow:hidden}#carga b::before{content:'';position:absolute;inset:0;background:var(--lima);transform-origin:0 50%;transform:scaleX(.03);animation:cargaBarra 1.1s cubic-bezier(.3,.6,.4,1) forwards}#carga.lista b::before{animation:none;transform:none;transition:transform 160ms ease-out}
@keyframes cargaBarra{to{transform:scaleX(.88)}}#carga.lista{opacity:0;transition:opacity 220ms ease-in 160ms}
@media(min-aspect-ratio:17/9){#carga img{-webkit-mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent)}}
@media(max-aspect-ratio:16/9) and (min-aspect-ratio:6/5){#carga>div{width:calc(100vh*16/9);width:calc(100dvh*16/9)}}
@media(prefers-reduced-motion:reduce){#carga b::before{transform:scaleX(.88)}}
"""
i=s.index("/* Mi club: los retos */");s=s[:i]+css+s[i:]
rep("  render();escCargar();\n}\nlet grande=false;","""  render();escCargar();cargaLista();
}
// la pantalla de carga se va cuando la partida ya está abierta. Se ve una sola vez por cada vez que se abre el juego, y tocándola se saltea
function cargaLista(ya){
  const c=document.getElementById('carga');if(!c||c.classList.contains('lista'))return;const fin=()=>{c.classList.add('lista');setTimeout(()=>c.remove(),420);};
  try{sessionStorage.setItem('mf-carga','1');}catch(e){}if(ya)fin();else setTimeout(fin,Math.max(0,1350-performance.now()));
}
{const c=document.getElementById('carga');if(c){c.addEventListener('click',()=>cargaLista(true));setTimeout(()=>cargaLista(true),8000);}}
let grande=false;""")
open(f,'w').write(s);print('carga ok')
