import json,base64,io,glob
import numpy as np, cv2
from PIL import Image
T='/tmp/claude-tool-results/374f6d83-e1e0-55fd-928b-d61375220296/'
src={'t30':(T+'mcp-remote-browser-blob-1797888009226-fpimg7-9ea9f901.jpg',(354,354,546,546)),
     't168':(T+'mcp-remote-browser-blob-1797888009227-v6tjsh-75027748.jpg',(354,354,546,546)),
     't211':(T+'mcp-remote-browser-blob-1797888009227-23ammk-a5778289.jpg',(47,0,853,898))}
P='/mnt/user-data/uploads/ecfb33c7-sudamerica-con-escudos.json'
d=json.load(open(P)); out={}
sheet=Image.new('RGB',(900,330),'#172548')
for i,(k,(f,b)) in enumerate(src.items()):
    im=np.array(Image.open(f).convert('RGB').crop(b)); h,w=im.shape[:2]
    big=im.copy(); m=np.zeros((h+2,w+2),np.uint8)
    for x,y in [(2,2),(w-3,2),(2,h-3),(w-3,h-3)]:
        cv2.floodFill(big,m,(x,y),0,(14,)*3,(14,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
    bg=m[1:-1,1:-1]>0
    a=np.where(bg,0,255).astype(np.uint8)
    a=cv2.erode(a,np.ones((3,3),np.uint8),iterations=1)       # saca el filo gris
    a=cv2.GaussianBlur(a,(0,0),.7 if h<300 else 1.5)
    if k=='t30':
        yy,xx=np.mgrid[0:h*4,0:w*4]; a=((np.hypot((xx+.5)/4-w/2,(yy+.5)/4-h/2)<91.2)*255).astype(np.uint8); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    im2=Image.fromarray(np.dstack([im,a]))
    im2=im2.crop(im2.getchannel('A').point(lambda v:255*(v>20)).getbbox()); im2.thumbnail((96,96),Image.LANCZOS)
    bf=io.BytesIO(); im2.save(bf,'WEBP',quality=88,method=6); out[k]='data:image/webp;base64,'+base64.b64encode(bf.getvalue()).decode()
    v=im2.resize((im2.width*3,im2.height*3),Image.LANCZOS); sheet.paste(v,(10+i*300,20),v)
for e in d['equipos']:
    if e['id'] in out: e['escudo']=out[e['id']]
assert all(e['escudo'].startswith('data:') for e in d['equipos'])
d['descripcion']='Las ligas de los diez países de Conmebol con los escudos de cada club adentro.'
json.dump(d,open('/home/claude/datos/con-escudos.json','w'),ensure_ascii=False)
sheet.save('/home/claude/img/e3.png')
