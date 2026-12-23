# de una versión a la siguiente, como en el celular: 1) recién abierto se cambia solo; 2) jugando, avisa con un botón; 3) nunca queda una copia vieja
import asyncio,http.server,threading,os,shutil,re,time
from playwright.async_api import async_playwright
D='/tmp/ver';shutil.rmtree(D,ignore_errors=True);shutil.copytree('/home/claude/master-futbol',D,ignore=shutil.ignore_patterns('.git','herramientas','docs','packs'))
def pon(n):
    for f,a in(('sw.js',r'master-futbol-v\d+'),('index.html',r'const JUEGO_V=\d+')):
        s=open(D+'/'+f).read();s=re.sub(a,('master-futbol-v' if f=='sw.js' else 'const JUEGO_V=')+str(n),s);s=s.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;') if '__t=c' not in s else s;open(D+'/'+f,'w').write(s)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=D,**k)
    def end_headers(s):s.send_header('Cache-Control','max-age=600');super().end_headers()  # igual que GitHub Pages
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('',8791),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':852,'height':393},device_scale_factor=1.5);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
        V=lambda:g.evaluate("()=>{const f=document.querySelector('iframe'),w=f?f.contentWindow:window;return w.__t?w.__t('JUEGO_V'):null}")
        pon(100);await g.goto('http://localhost:8791/');await g.wait_for_timeout(4000);print('primera vez',await V())
        pon(101);await g.reload();await g.wait_for_timeout(9000);print('abre de nuevo, sin tocar: queda en',await V())
        await g.reload();[await g.wait_for_timeout(200) or await g.mouse.click(5,200) for _ in range(12)];await g.wait_for_timeout(1500);pon(102);await g.evaluate("()=>navigator.serviceWorker.getRegistration().then(r=>r.update()).then(()=>1)");await g.wait_for_timeout(5000)
        F=lambda:next((f for f in g.frames if f.name=='juego'),g.main_frame)
        print('tocando enseguida: sigue en',await V(),'aviso:',await F().evaluate("()=>document.querySelector('#nueva')?.innerText"));await g.screenshot(path='/home/claude/ref/version.png')
        if await F().query_selector('#nueva button'):await F().click('#nueva button');await g.wait_for_timeout(4000);print('después del botón',await V(),await F().evaluate("()=>!!document.querySelector('#nueva')"))
        print(E);await b.close()
asyncio.run(m())
