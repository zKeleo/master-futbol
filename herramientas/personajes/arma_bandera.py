# Todas las banderas en una imagen (per/banderas.webp) y su orden (BAN). Dibujos: flag-icons (licencia MIT). python3 arma_bandera.py
import json,re,base64,asyncio
from playwright.async_api import async_playwright
P='/home/claude/band/';s=open('/home/claude/scripts/misel_col.js').read();C=re.search(r"fromEntries\('([^']+)'",s).group(1);K=[x.split()[0] for x in C.split(',')]
W=json.load(open(P+'x_world-countries/package/countries.json'));M={}
for w in W:
    for q in (w['cca3'],w.get('cioc')):
        if q:M.setdefault(q,w['cca2'].lower())
for w in W:
    if w.get('cioc'):M[w['cioc']]=w['cca2'].lower()
M.update({'TRI':'tt','ENG':'gb-eng','SCO':'gb-sct','WAL':'gb-wls','NIR':'gb-nir','KOS':'xk','CTA':'cf','CGO':'cg','COD':'cd','EQG':'gq','GNB':'gw','GUI':'gn','TPE':'tw','MKD':'mk','IRL':'ie','ANG':'ao','BRB':'bb','BAN':'bd','BHR':'bh','CPV':'cv','VIN':'vc','SKN':'kn','LCA':'lc','ATG':'ag','CUW':'cw','MAD':'mg','MTN':'mr','TAH':'pf','NCL':'nc','PLE':'ps','SUR':'sr','GRN':'gd','FRO':'fo','GIB':'gi','BER':'bm','PUR':'pr','ARU':'aw','VGB':'vg','VIR':'vi','CAY':'ky','MSR':'ms','AIA':'ai','TCA':'tc','SMN':'ws','TGA':'to','SOL':'sb','VAN':'vu','MAC':'mo','HKG':'hk'})
falta=[k for k in K if k not in M];print(len(K),'faltan',falta);K=[k for k in K if k in M]
F=lambda k:'data:image/svg+xml;base64,'+base64.b64encode(open(P+f'x_flag-icons/package/flags/4x3/{M[k]}.svg','rb').read()).decode()
N=16;h='<body style="margin:0;background:#000;width:896px;font-size:0;line-height:0">'+''.join(f'<img src="{F(k)}" style="width:56px;height:42px;object-fit:fill">' for k in K)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':896,'height':42*((len(K)+N-1)//N)});await g.set_content(h);await g.wait_for_timeout(1500);await g.screenshot(path=P+'b.png');await b.close()
asyncio.run(m())
from PIL import Image
Image.open(P+'b.png').convert('RGB').save('/home/claude/per/out/banderas.webp',quality=82,method=6)
open('/home/claude/scripts/miban.js','w').write(f"/* banderas: per/banderas.webp, de a {N} por fila (arma_bandera.py) */\nconst BAN='{' '.join(K)}'.split(' '),bandera=(p,k='')=>{{const i=BAN.indexOf(p);return i<0?`<i class=\"bd ${{k}}\"></i>`:`<i class=\"bd ${{k}}\" style=\"background-position:${{(i%{N}/{N-1}*100).toFixed(2)}}% ${{(Math.floor(i/{N})/{(len(K)+N-1)//N-1}*100).toFixed(2)}}%\"></i>`;}};\n")
