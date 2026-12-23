import json,base64,io,numpy as np,cv2
from PIL import Image
T='/tmp/claude-tool-results/374f6d83-e1e0-55fd-928b-d61375220296/mcp-remote-browser-blob-1797889742610-';T2=T.replace('742610','742611')
src={'t284':(T+'2jydzm-46c23d23.jpg',(355,355,546,546)),'t258':(T+'mtr45u-aab740ed.jpg',(354,354,546,546)),'t257':(T+'frn0m5-6a256ecd.jpg',(354,354,546,546)),'t327':(T+'5l8t6m-6b94c322.jpg',(354,354,546,546)),'t348':(T2+'pie45g-f1181e02.jpg',(354,354,546,546))}
out={};sheet=Image.new('RGB',(1500,310),'#172548')
for i,(k,(f,b)) in enumerate(src.items()):
    im=np.array(Image.open(f).convert('RGB').crop(b));h,w=im.shape[:2];m=np.zeros((h+2,w+2),np.uint8)
    for x,y in [(2,2),(w-3,2),(2,h-3),(w-3,h-3),(w-3,h//2),(2,h//2)]:
        if abs(int(im[y,x].max())-int(im[y,x].min()))<6 and im[y,x].mean()<222: cv2.floodFill(im.copy(),m,(x,y),0,(12,)*3,(12,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
    a=np.where(m[1:-1,1:-1]>0,0,255).astype(np.uint8);a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));nc,lb,st,_=cv2.connectedComponentsWithStats(a);[a.__setitem__(lb==q,0) for q in range(1,nc) if st[q,4]<60];a=cv2.erode(a,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a,(0,0),.7)
    v=Image.fromarray(np.dstack([im,a]));v=v.crop(v.getchannel('A').point(lambda q:255*(q>20)).getbbox());v.thumbnail((96,96),Image.LANCZOS)
    bf=io.BytesIO();v.save(bf,'WEBP',quality=88,method=6);out[k]='data:image/webp;base64,'+base64.b64encode(bf.getvalue()).decode()
    z=v.resize((v.width*3,v.height*3),Image.LANCZOS);sheet.paste(z,(10+i*300,10),z)
json.dump(out,open('/home/claude/datos/extra-escudos.json','w'));sheet.save('/home/claude/img/extra.png')
