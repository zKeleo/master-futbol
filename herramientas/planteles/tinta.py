from PIL import Image,ImageDraw,ImageFilter
import numpy as np
m=Image.open('/mnt/user-data/uploads/1ffbc9e6-image.jpg').convert('RGB')
k=3;x0,y0=600,200;c=m.crop((600,200,820,740)).resize((660,1620),Image.LANCZOS);a=np.asarray(c).astype(float)
def mk(ps):
    i=Image.new('L',c.size,0);d=ImageDraw.Draw(i)
    for p in ps:d.polygon(p,fill=255)
    return np.asarray(i.filter(ImageFilter.GaussianBlur(1.5)))/255.
rem=mk([[(275,312),(370,300),(440,335),(490,372),(512,430),(536,568),(476,584),(474,700),(480,870),(420,884),(250,882),(180,866),(190,740),(214,575),(140,556),(150,480),(166,400),(200,358)]])
sho=mk([[(188,872),(330,886),(472,874),(484,1072),(476,1092),(350,1100),(344,1060),(328,1104),(160,1086),(170,980)]])
med=mk([[(194,1204),(298,1216),(300,1330),(278,1420),(276,1520),(214,1520),(196,1330)],[(390,1190),(486,1180),(494,1290),(478,1470),(430,1470),(396,1300)]])
v=a.mean(2);sat=a.max(2)-a.min(2)
piel=np.clip((sat-42)/20,0,1)
def pinta(c1,c2,cs,cm):
    o=a.copy()
    def ap(o,M,hi,lo):
        t=np.clip((v-70)/90,0,1)[...,None]
        A=np.array(hi)*np.clip(v/236,0,1.04)[...,None]
        lz=np.clip((v-8)/24,0,1)            # el borde negro queda negro
        B=np.array(lo)*(lz*(.86+np.clip(v-30,0,60)/200))[...,None]
        n=np.clip(A*t+B*(1-t),0,255);q=(M*(1-piel))[...,None];return o*(1-q)+n*q
    o=ap(o,rem,c1,c2);o=ap(o,sho,c1,cs);o=ap(o,med,cm,c2);return Image.fromarray(o.astype('uint8'))
L=[c,pinta((248,196,0),(30,30,32),(30,30,32),(30,30,32) if 0 else (248,196,0)),pinta((246,246,248),(200,22,44),(246,246,248),(246,246,248)),pinta((200,28,52),(24,66,150),(24,66,150),(200,28,52))]
o=Image.new('RGB',(4*440+30,1080),(14,26,54))
for i,x in enumerate(L):o.paste(x.resize((440,1080),Image.LANCZOS),(i*450,0))
o.save('/home/claude/ref/un dibujo cuatro clubes.png')
