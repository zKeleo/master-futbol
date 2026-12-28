# todos los torneos sin dibujo libre: uno propio, distinto dentro de cada pais, con sus colores
import json,random,asyncio,io,base64,os
from dibuja import *
from PIL import Image
from playwright.async_api import async_playwright
FOTO=['libertadores','bel1','copa-bel','super-bel','copa-can','copa-tur','copa-uru','sui1','super-chi','chi1','copa-chi','copa-ukr'];SILU=['uru1','mex1','bol1','copa-usa','ita1','copa-kor','afc_elite']
X=json.load(open('/home/claude/mundo-completo/mundo-completo.json'))['extra'];COL=X['selecciones']['SEL_COL'];T=json.load(open('torneos.json'));S=json.load(open('trofeos.json'))
MIO=[t for t in T if t['id'] not in S or t['id'] in FOTO+SILU]
INT={'afc_elite':['#1D8AC9','#FFFFFF','#F2C230'],'libertadores':['#C8202F','#F2C230'],'caribe':['#1BA6A6','#F2CF55'],'afc_two':['#1D8AC9','#F2C230'],'afc_challenge':['#E8792B','#FFFFFF'],'ofc_pro':['#1F6FD0','#7FD1C7'],'caf_confed':['#2A8F4E','#F2C230'],'caf_supercopa':['#D9342B','#F2C230','#2A8F4E'],'intercontinental-fifa':['#2456C8','#FFFFFF']}
FIJO={'afc_elite':(5,'oro','escalon','plata'),'libertadores':(0,'oro','madera','plata'),'uru1':(8,'oro','esmalte','oro'),'copa-uru':(2,'plata','escalon','oro'),'super-uru':(6,'oro','madera','oro'),'uru2':(9,'plata','prisma','oro'),'reducido':(4,'acero','escalon','plata'),'intercontinental-fifa':(3,'oro','prisma','oro'),'mex1':(10,'oro','madera','oro'),'bol1':(1,'oro','madera','oro'),'copa-usa':(0,'plata','esmalte','oro'),'ita1':(5,'oro','escalon','oro'),'copa-kor':(8,'plata','escalon','oro'),'copa-can':(1,'plata','madera','oro'),'copa-tur':(10,'plata','prisma','oro'),'caf_supercopa':(4,'oro','esmalte','oro'),'copa-ita':None}
def plan():
    us={};R=random.Random(70);P={}
    for t in MIO:
        i,p=t['id'],t['p'];u=us.setdefault(p,[])
        if FIJO.get(i):f,m,b,c2=FIJO[i]
        else:
            L=[k for k in range(len(FORMAS)) if k not in u and not(k==10 and p=='ENG')] or list(range(len(FORMAS)));f=R.choice(L);k='promo' if i.startswith(('promo','reducido')) else 'super' if i.startswith('super') else 'liga' if t['type']=='liga' else 'copa';tr=t['tier'] or 0
            m='acero' if k=='promo' else R.choice(['oro','rosa']) if k=='super' else ('oro' if tr==1 else 'bronce') if k=='liga' else R.choice(['plata','plata','oro']);b=R.choice(BASES);c2=None
        u.append(f);P[i]=(INT.get(i) or COL[p],m,f,b,c2)
    return P
async def main():
    P=plan();os.makedirs('mios',exist_ok=True);sal={k:v for k,v in S.items() if k not in P}
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':512,'height':512})
        for i,(cs,m,f,ba,c2) in P.items():
            v=dibuja(i,cs,m,f,ba,c2);open(f'mios/{i}.svg','w').write(v);await g.set_content('<body style="margin:0;background:transparent;line-height:0">'+v.replace('width="400" height="400"','width="512" height="512"'));im=Image.open(io.BytesIO(await g.screenshot(omit_background=True))).convert('RGBA');im=im.crop(im.getbbox());k=256/max(im.size);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS);im.save(f'mios/{i}.png');q=io.BytesIO();im.save(q,'WEBP',quality=78,method=6);sal[i]='data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode()
        await b.close()
    json.dump(sal,open('trofeos2.json','w'));json.dump(sorted(P),open('mios.json','w'));print(len(P),'propios',len(sal),'en total',sum(map(len,sal.values()))//1024,'KB')
    L=[t for t in T if t['id'] in P];n=15;o=Image.new('RGB',(n*120,-(-len(L)//n)*140),'#172548')
    for j,t in enumerate(L):
        im=Image.open(f'mios/{t["id"]}.png');im.thumbnail((112,130));o.paste(im,((j%n)*120+60-im.width//2,(j//n)*140+136-im.height),im)
    o.save('mios.jpg',quality=90)
asyncio.run(main())
