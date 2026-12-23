# compara el dibujo web con el del lienzo, en las mismas poses -> img/tira.png
import asyncio
from playwright.async_api import async_playwright
D='/home/claude/scripts/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':1266,'height':900},device_scale_factor=1);E=[];g.on('pageerror',lambda e:E.append(str(e)))
        h=open('/home/claude/img/reales-adentro.html').read();import re
        fo=re.findall(r'@font-face\{[^}]*\}',h);await g.set_content('<style>'+''.join(fo)+'body{margin:0;background:#1F6B45}</style><div id=a></div><canvas id=c width=1266 height=440></canvas>')
        for f in('mj_fig3d.js','mj_captura.js','mj_mueve.js','mj_2d.js'):await g.add_script_tag(content=open(D+f).read())
        await g.evaluate("""async()=>{await document.fonts.load('800 17px "Saira Condensed"');
 const cam=(C,T,F,cx,cy)=>{const res=(a,b)=>a.map((v,i)=>v-b[i]),pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],uni=a=>{const l=Math.hypot(...a);return a.map(v=>v/l);};const f=uni(res(T,C)),r=uni([f[1],-f[0],0]),u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]];return(x,y,z=0)=>{const p=res([x,y,z],C),d=pun(p,f);return[cx+F*pun(p,r)/d,cy-F*pun(p,u)/d,F/d];};};
 const BR={a:'#1E7A38',b:'#C8102E',fr:1,sh:'#14263A',me:'#C8102E',mv:'#1E7A38',bo:'#F2F4F8'},NA={a:'#F4F6FA',b:'#2A4FA8',sh:'#2A4FA8',me:'#2A4FA8',mv:'#E2483F',bo:'#1B2230'},AR={a:'#E79A45',b:'#A8641C',sh:'#26324A',me:'#E79A45',mv:'#A8641C',bo:'#F2F4F8',gu:'#F2F4F8'};
 const TO=[{piel:'#E2AD86',som:'#C68B66',pelo:'#3B271D'},{piel:'#8A5A3C',som:'#6F452C',pelo:'#17120F'},{piel:'#F0C3A0',som:'#DDA47F',pelo:'#8A5227'},{piel:'#C48A62',som:'#A87049',pelo:'#120E0C',cor:1}];
 const M=mjMueve,l=[[M.paso(6.5,.1),BR,-20],[M.paso(6.5,.4),NA,200],[M.paso(3.6,.7),BR,60],[M.paso(5,.2),NA,120],['marca',NA,-55],['ataja',AR,-150],['festeja',BR,-80],['lamenta',NA,-110],['estira',AR,-100],['lleva',BR,10],[M.paso(1.9,.3),NA,-70],['parado',BR,-60]];
 let s='';const c=document.getElementById('c').getContext('2d');c.fillStyle='#1F6B45';c.fillRect(0,0,1266,440);
 l.forEach(([po,k,ya],i)=>{const x=(i%6)*205+95,y=i<6?200:415,P=cam([0,-52,27],[0,0,0],3700,x,y),j={x:0,y:0,ya,po,k,num:9,mi:[5,-9],...TO[(i*3+1)%4]};s+=mj3d.pone(P,j);mj2d.sombra(c,P,j);mj2d.futbolista(c,P,j);if(i===2||i===9){const b={x:1.2,y:.1,z:0,M:[[1,0,0],[0,1,0],[0,0,1]]};s+=mj3d.pelota(P,b.x,b.y,0,1,b.M);mj2d.sombraP(c,P,b);mj2d.pelota(c,P,b);}});
 document.getElementById('a').innerHTML='<svg width=1266 height=440 style="display:block;font-family:Saira Condensed">'+s+'</svg>';}""")
        print(E);await g.wait_for_timeout(200);await g.screenshot(path='/home/claude/img/tira.png');await b.close()
asyncio.run(m())
