# La pantalla de carga: la imagen del estadio con la barra que se llena. Se corre último.
R='/home/claude/'
f=R+'master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep('<title>Master Fútbol</title>\n','<title>Master Fútbol</title>\n<link rel="preload" as="image" href="estadio.webp">\n<link rel="preload" as="image" href="escudo.webp">\n')
rep('<body>\n','''<body>
<div id="carga" aria-hidden="true"><img src="escudo.webp" alt="" width="517" height="638"><b></b></div>
<script>try{if(sessionStorage.getItem('mf-carga'))document.getElementById('carga').remove();}catch(e){}</script>
''')
css="""/* la pantalla de carga: el mismo estadio del inicio, con el escudo. Al terminar se va el escudo y quedan los botones */
#carga{position:fixed;inset:0;z-index:200;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3.5vh;overflow:hidden;background:#0A1428 url(estadio.webp) center/cover}#carga img{display:block;height:72vh;height:72dvh;width:auto}
#carga b{position:relative;box-sizing:border-box;width:min(300px,42vw);height:16px;transform:skewX(-14deg);border-radius:5px;border:1.5px solid #EEFFC0;background:rgba(14,26,54,.85);overflow:hidden}#carga b::before{content:'';position:absolute;inset:2px;border-radius:2px;background:linear-gradient(#D3F768 50%,#B9E63C 50%);transform-origin:0 50%;transform:scaleX(.03);animation:cargaBarra 1.1s cubic-bezier(.3,.6,.4,1) forwards}#carga.lista b::before{animation:none;transform:none;transition:transform 160ms ease-out}
@media(min-width:1000px) and (min-height:600px){#carga img{height:60vh}#carga b{width:420px;height:22px}}
@keyframes cargaBarra{to{transform:scaleX(.88)}}#carga.lista{opacity:0;transition:opacity 220ms ease-in 160ms}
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
