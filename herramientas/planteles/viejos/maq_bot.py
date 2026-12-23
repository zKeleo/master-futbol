import re,sys,base64
from playwright.sync_api import sync_playwright
from PIL import Image
s=open('/home/claude/img/n-i844.html').read()
s=re.sub(r'url\("?(fuentes/[^)"]+)"?\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+m.group(1),'rb').read()).decode()+')',s)
p1=open('/home/claude/img/n-ipa.html').read();cre=re.search(r'<img src="(data:image[^"]+)"',p1[p1.index('class="pa-esc"'):])[1]
sv=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
PART=sv('<path d="M8 4h11a1 1 0 0 1 1 1v11"/><rect x="4" y="8" width="12" height="12" rx="1.500"/><path d="M7.500 12h5M7.500 16h3"/>')
TI=sv('<path d="M5 8h14l1 12H4z"/><path d="M8.500 10.500V7a3.500 3.500 0 0 1 7 0v3.500"/>')
html=f'''<nav class="in-bt"><button class="bz k"><i class="cel"><img src="{cre}" alt=""></i><span><b>Continuar mi partida</b><small>Boston River, fecha 14 de 58</small></span>{'<svg class="fl" viewBox="0 0 12 14" aria-hidden="true"><path d="M1 1l10 6-10 6z" fill="currentColor"/></svg>'}</button><button class="bz p"><i class="cel">{PART}</i><span><b>Mis partidas</b></span></button><button class="bz t"><i class="cel">{TI}</i><span><b>Tienda</b></span></button></nav>'''
s=re.sub(r'<nav class="in-bt".*?</nav>',lambda m:html,s,flags=re.S)
base='''.in-bt{width:auto!important;align-items:center;margin:auto 0 6px!important;gap:9px!important}
.in-bt .bz{all:unset;box-sizing:border-box;position:relative;display:flex;align-items:center;cursor:pointer;color:#F2F4F8;height:44px;width:270px;isolation:isolate}
.bz::before{content:"";position:absolute;inset:0;z-index:-2}.bz .cel{position:relative;flex:none;display:grid;place-items:center;height:100%;width:54px;color:#0E1A36}.bz .cel::before{content:"";position:absolute;inset:0;z-index:-1}.bz .cel svg{width:23px;height:23px}
.bz span{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}.bz b{font:800 21px/1 "Saira Condensed",var(--tit)}.bz small{font:600 12.5px/1.2 system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.in-bt .k{height:58px;width:320px;color:#0E1A36}.k b{font-size:25px}.k .cel{width:68px}.k .cel img{width:42px;height:44px;object-fit:contain}.k .fl{width:13px;height:15px;margin-right:24px}
'''
V={'a':'''.bz::before{transform:skewX(-14deg);border-radius:7px;border:1.5px solid var(--c);background:linear-gradient(rgba(38,60,112,.86) 50%,rgba(19,32,62,.86) 50%)}
.bz .cel::before{transform:skewX(-14deg);border-radius:7px 0 0 7px;background:linear-gradient(var(--c) 50%,var(--d) 50%)}.bz span{padding-left:16px}
.p{--c:#6CC4F5;--d:#3FA3E2}.t{--c:#F7D259;--d:#E2AE1C}
.k::before{border:0;background:linear-gradient(#D6F970 50%,#B9E63C 50%);box-shadow:0 5px 0 #7C9F22,inset 0 0 0 1.5px #EEFFC0}.k .cel::before{background:linear-gradient(#22345F 50%,#14203C 50%);box-shadow:inset 0 0 0 1.5px #EEFFC0}''',
'b':'''.bz::before{clip-path:polygon(16px 0,calc(100% - 16px) 0,100% 50%,calc(100% - 16px) 100%,16px 100%,0 50%);background:linear-gradient(rgba(38,60,112,.88) 50%,rgba(19,32,62,.88) 50%)}
.bz::after{content:"";position:absolute;left:16px;right:16px;bottom:0;height:3px;background:var(--c)}.bz .cel{color:var(--c)}.bz .cel::before{display:none}.bz .cel svg{width:26px;height:26px;margin-left:10px}.bz span{padding-left:6px}
.p{--c:#6CC4F5}.t{--c:#F7D259}
.k::before{background:linear-gradient(#D6F970 50%,#B9E63C 50%)}.k::after{background:#7C9F22;height:4px}.k .cel{margin-left:8px}''',
'c':'''.bz::before{transform:perspective(420px) rotateX(-22deg);border-radius:8px;border:1.5px solid var(--c);background:linear-gradient(rgba(38,60,112,.86) 50%,rgba(19,32,62,.86) 50%)}
.bz .cel::before{display:none}.bz .cel{color:var(--c);width:58px}.bz span{align-items:center;padding-right:58px}
.p{--c:#6CC4F5}.t{--c:#F7D259}
.k::before{border:0;background:linear-gradient(#D6F970 50%,#B9E63C 50%);box-shadow:0 5px 0 #7C9F22,inset 0 0 0 1.5px #EEFFC0}.k span{padding-right:0;align-items:center}'''}
I=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in V:
        g=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5);g.set_content(s.replace('</head>','<style>'+base+V[k]+'</style></head>'));g.wait_for_timeout(300);f=f'/home/claude/img/bt/{k}.png';g.screenshot(path=f);I.append(Image.open(f).convert('RGB'))
R=Image.new('RGB',(I[0].width*2+20,I[0].height*2+20))
for n,i in enumerate(I):R.paste(i,((n%2)*(i.width+20),(n//2)*(i.height+20)))
R.save('/home/claude/img/bt/j.png')
