# arma la página que se toca: la pantalla exportada (img/n-mj-prueba.html) + el motor, metida en un marco que se agranda solo. Sale en img/prueba.html
import json,re,asyncio
D='/home/claude/scripts/';h=open('/home/claude/img/n-mj-prueba.html').read()
j=open(D+'mj_jugada.js').read()
def trozo(a,b):i=j.index(a);return j[i:j.index(b,i)]
cam=trozo('const R=n','// la cámara')+trozo('const mira=','const CAM=')+trozo('const pol=','const arco=')+trozo('const G=','function palos')
K=open('/home/claude/img/kits.json').read()
js='<script>'+open(D+'mj_fig3d.js').read()+';\n'+open(D+'mj_captura.js').read()+';\n'+open(D+'mj_mueve.js').read()+';\n(()=>{'+cam+'\nwindow.mjV={...'+K+',P:mira([-46,-52,33],[-16,2,0],1320,741,185),red,W:844,H:390};})();\n'+open(D+'mj_prueba_vivo.js').read()+'</script>'
import base64
h=re.sub(r'url\((fuentes/[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+m.group(1),'rb').read()).decode()+')',h)
h=h.replace('</body>',js+'</body>');open('/home/claude/img/prueba-adentro.html','w').write(h)
import os
os.makedirs('/home/claude/img/prueba',exist_ok=True);open('/home/claude/img/prueba/jugada.html','w').write(h)
open('/home/claude/img/prueba/index.html','w').write('''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prueba de una jugada</title><meta name="claude:search" content="Prueba animada de una jugada de fútbol para un juego de celular acostado. Se elige entre filtrar un pase, abrir a la banda o pegarle de afuera, y los futbolistas en 3D hacen la jugada en la cancha. Fondo azul oscuro, cancha verde y marcador de TV."><style>html,body{margin:0;height:100%;background:#0E1A36;overflow:hidden}#m{position:absolute;left:50%;top:50%;width:844px;height:390px;border:0;border-radius:10px;transform-origin:0 0}</style></head><body><iframe id="m" src="jugada.html" title="Prueba de una jugada"></iframe><script>const m=document.getElementById('m'),a=()=>{const e=Math.min(innerWidth/844,innerHeight/390);m.style.transform='scale('+e+') translate(-50%,-50%)';};a();addEventListener('resize',a);</script></body></html>''')
