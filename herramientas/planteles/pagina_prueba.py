# arma la página que se toca: la pantalla exportada (img/n-mj-prueba.html) + el motor, metida en un marco que se agranda solo. Sale en img/prueba.html
import json,re,sys
Q=sys.argv[1] if len(sys.argv)>1 else 'prueba'  # prueba | reales
CAMS={'prueba':'[-46,-52,33],[-16,2,0],1320,741,185','reales':'[-50,-54,37],[-18,1,0],1010,748,196'}
D='/home/claude/scripts/';h=open('/home/claude/img/n-mj-'+Q+'.html').read()
j=open(D+'mj_jugada.js').read()
def trozo(a,b):i=j.index(a);return j[i:j.index(b,i)]
cam=trozo('const R=n','/* --- los futbolistas')
K=open('/home/claude/img/kits.json').read()
leer=lambda f:open(D+f).read()
vivo=';\n'.join(leer(f) for f in('mj_fig3d.js','mj_captura.js','mj_mueve.js','mj_2d.js','mj_guion.js','mj_lienzo.js'))
lic='/* Jugadas basadas en SkillCorner Open Data, github.com/SkillCorner/opendata.\n'+open('/home/claude/mocap/jugadas/datos/LICENSE').read().replace('*/','')+'*/\n' if Q=='reales' else ''
js='<script>'+vivo+';\n(()=>{'+cam+'\nconst P=mira('+CAMS[Q]+');window.mjV={...'+K+',P,red,palos,cancha:cancha(P),W:844,H:390};})();\n'+(lic+'window.mjGuiones='+open('/home/claude/img/guiones_eleg.json').read()+';\n' if Q=='reales' else '')+leer('mj_'+Q+'_vivo.js')+'</script>'
import base64
h=re.sub(r'url\((fuentes/[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+m.group(1),'rb').read()).decode()+')',h)
h=h.replace('</body>',js+'</body>');open('/home/claude/img/'+Q+'-adentro.html','w').write(h)
import os
DES={'prueba':'Prueba animada de una jugada de fútbol para un juego de celular acostado. Se elige entre filtrar un pase, abrir a la banda o pegarle de afuera, y los futbolistas en 3D hacen la jugada en la cancha. Fondo azul oscuro, cancha verde y marcador de TV.','reales':'Nueve jugadas de partidos reales de fútbol, representadas por futbolistas dibujados en 3D sobre una cancha con marcador de TV. Con un botón se repite la jugada y con otro se pasa a la siguiente.'}[Q]
TIT={'prueba':'Prueba de una jugada','reales':'Jugadas de partidos reales'}[Q]
os.makedirs('/home/claude/img/'+Q,exist_ok=True);open('/home/claude/img/'+Q+'/jugada.html','w').write(h)
open('/home/claude/img/'+Q+'/index.html','w').write('''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>''' + TIT + '''</title><meta name="claude:search" content="''' + DES + '''"><style>html,body{margin:0;height:100%;background:#0E1A36;overflow:hidden}#m{position:absolute;left:50%;top:50%;width:844px;height:390px;border:0;border-radius:10px;transform-origin:0 0}</style></head><body><iframe id="m" src="jugada.html" title="Prueba de una jugada"></iframe><script>const m=document.getElementById('m'),a=()=>{const e=Math.min(innerWidth/844,innerHeight/390);m.style.transform='scale('+e+') translate(-50%,-50%)';try{m.contentWindow.postMessage({esc:e},'*');}catch(x){}};a();addEventListener('resize',a);addEventListener('message',a);m.addEventListener('load',a);</script></body></html>''')
