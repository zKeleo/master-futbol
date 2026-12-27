# imágenes de prueba, dibujadas acá: una tela, un logo de liga, uno de copa y una bandera
from PIL import Image,ImageDraw
import io,base64
def d(i):
    b=io.BytesIO();i.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def tela(a,b,c):
    i=Image.new('RGB',(480,420),a);g=ImageDraw.Draw(i)
    for k in range(-8,16):g.polygon([(k*60,0),(k*60+26,0),(k*60+240+26,420),(k*60+240,420)],fill=b)
    g.rectangle([0,150,480,176],fill=c);g.rectangle([0,184,480,190],fill=c);return d(i.resize((240,210),Image.LANCZOS))
def logo(a,b,forma):
    i=Image.new('RGBA',(512,512),(0,0,0,0));g=ImageDraw.Draw(i)
    if forma=='liga':
        g.rounded_rectangle([40,40,472,472],90,fill=a);g.polygon([(256,110),(300,220),(415,225),(325,297),(356,408),(256,345),(156,408),(187,297),(97,225),(212,220)],fill=b)
    else:
        g.ellipse([20,20,492,492],fill=a);g.ellipse([56,56,456,456],fill=b);g.polygon([(150,130),(362,130),(340,290),(280,330),(280,370),(330,400),(182,400),(232,370),(232,330),(172,290)],fill=a)
    return d(i.resize((200,200),Image.LANCZOS))
def bandera():
    i=Image.new('RGB',(480,360),'#0b5fa5');g=ImageDraw.Draw(i);g.rectangle([0,150,480,210],fill='white');g.rectangle([130,0,190,360],fill='white');g.ellipse([300,40,390,130],fill='#f2c200');return d(i.resize((160,120),Image.LANCZOS))
TELA=tela('#12305e','#1c4a8c','#f2c230');TELA2=tela('#f4f4f2','#dfe5ee','#c8262b');LIGA=logo('#f2c230','#12305e','liga');COPA=logo('#7a1e3a','#f4e3b0','copa');BAN=bandera()
