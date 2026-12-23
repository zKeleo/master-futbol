# la página para que el usuario elija de oído el toque de los botones. Deja /home/claude/elige/index.html
import sys,base64,subprocess,json,glob;sys.path.insert(0,'/home/claude/scripts')
from arma_sonidos import *
U=glob.glob(A+'kenney-ui-audio/addons/*/')[0]
L=[('/home/claude/master-futbol/sonidos/toca.mp3',1.12),(U+'rollover5.wav',1),(K+'drop_003.wav',1),(K+'click_003.wav',1),(K+'back_001.wav',1),(K+'toggle_001.wav',1),(U+'click1.wav',1),(U+'switch12.wav',1)]
D=[]
for i,(f,v) in enumerate(L):
    x=borde(lee(f),.001,.01);y=np.concatenate([x,np.zeros(H//5)]);X=np.fft.rfft(y);q=np.fft.rfftfreq(len(y),1/H);y=np.fft.irfft(X/(1+(500/np.maximum(q,1))**4),len(y)) # se empareja por lo que da un parlante de celular
    n=int(.03*H);p=max(np.sqrt((y[k:k+n]**2).mean()) for k in range(0,len(y)-n,200));x=np.concatenate([x*min(.09/p,.95/abs(x).max()),np.zeros(2000)])
    b=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(H),'-ac','1','-i','-','-b:a','96k','-f','mp3','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True).stdout
    D.append([base64.b64encode(b).decode(),v]);print(i+1,f.split('/')[-1],len(b),'pico',round(abs(x).max(),2))
open('/home/claude/elige/index.html','w').write('''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Elegí el toque de los botones</title>
<meta name="claude:search" content="Página para escuchar ocho sonidos cortos de botón del juego Master Fútbol y elegir uno. Cada opción tiene un botón para abrir y otro para volver, sobre fondo azul oscuro con verde lima.">
<style>:root{color-scheme:dark}*{box-sizing:border-box;min-width:0}body{margin:0;background:#0E1A36;color:#F2F4F8;font:16px/1.5 system-ui,sans-serif}
main{max-width:860px;margin:auto;padding:24px 16px 40px}h1{font:800 34px/1.05 "Saira Condensed","Arial Narrow",system-ui,sans-serif;margin:0 0 8px}p{margin:0 0 20px;color:#C3CCDF;max-width:62ch}
ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));column-gap:32px}li{display:grid;grid-template-columns:44px minmax(0,1fr) minmax(0,1fr);gap:10px;align-items:center;padding:10px 0;border-top:1px solid #26355C}
b{font:800 32px/1 "Saira Condensed","Arial Narrow",system-ui,sans-serif}button{min-height:52px;border:1.5px solid #4A62A0;border-radius:8px;background:#2A3F70;color:#F2F4F8;font:600 16px system-ui,sans-serif;cursor:pointer;touch-action:manipulation}
button+button{background:#172548}button:active{transform:scale(.97)}button:focus-visible{outline:2.5px solid #fff;outline-offset:2px}li.u b{color:#C6F04D}</style></head><body><main>
<h1>Elegí el toque de los botones</h1><p>Tocá cada uno varias veces, con el volumen que usás para jugar. Después decime el número en el chat. El 1 es el que quedó puesto ahora.</p><ul id="l"></ul></main>
<script>{const D='''+json.dumps(D)+''';let c=null;const B=[],l=document.getElementById('l');
l.innerHTML=D.map((d,i)=>`<li><b>${i+1}</b><button data-i="${i}" data-v="1" aria-label="Opción ${i+1}, abrir">Abrir</button><button data-i="${i}" data-v=".77" aria-label="Opción ${i+1}, volver">Volver</button></li>`).join('');
const carga=i=>B[i]=B[i]||new Promise((ok,no)=>c.decodeAudioData(Uint8Array.from(atob(D[i][0]),x=>x.charCodeAt(0)).buffer,ok,no));
l.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const i=+b.dataset.i;if(!c)c=new(window.AudioContext||window.webkitAudioContext)();if(c.state!=='running')c.resume();
l.querySelectorAll('li').forEach((x,k)=>x.classList.toggle('u',k===i));const s=c.createBufferSource();s.buffer=await carga(i);s.playbackRate.value=D[i][1]*b.dataset.v;s.connect(c.destination);s.start();});}</script></body></html>''')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':852,'height':393});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto('file:///home/claude/elige/index.html')
    g.evaluate("()=>{window.n=0;const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){n++;return o.apply(this,arguments)}}")
    for x in g.query_selector_all('button'):x.click();g.wait_for_timeout(60)
    g.wait_for_timeout(300);print('sonaron',g.evaluate('n'),E);g.screenshot(path='/tmp/e.png',full_page=True);b.close()
