# De la lámina de 12 trofeos (4 columnas, 3 filas, fondo verde #00FF00) a lo que usa el juego:
#   python3 recorta_copas.py LAMINA.png CARPETA_PER [--metal oro,plata,...] [--deja 5,11] [--mira HOJA.png]
# Deja en CARPETA_PER copas.webp (12 cuadros de 256 en fila, transparente, todo en dorado) y copas-m.webp (los mismos, de 72, para los tamaños chicos).
# --metal: de qué metal es cada uno, si la cuenta sola se equivoca. --deja: los que no hay que pasar a dorado. --mira: una hoja para revisar, sobre el azul del juego, en los tres metales.
# El orden es el de la lámina, de izquierda a derecha y de arriba abajo: es el número que guarda cada paquete, así que una vez publicado no se cambia.
import sys,argparse,numpy as np
from PIL import Image
from scipy import ndimage as N
p=argparse.ArgumentParser();p.add_argument('lamina');p.add_argument('per');p.add_argument('--metal',default='');p.add_argument('--deja',default='');p.add_argument('--mira',default='');o=p.parse_args()
LADO,CHICO,AIRE=256,72,6
I=np.asarray(Image.open(o.lamina).convert('RGB')).astype(np.float32)/255;H,W,_=I.shape
# --- 1. sacar el verde. El verde de verdad se mide en el borde de la lámina (nunca llega justo #00FF00)
bo=np.concatenate([I[:6].reshape(-1,3),I[-6:].reshape(-1,3),I[:,:6].reshape(-1,3),I[:,-6:].reshape(-1,3)]);V=np.median(bo,0)
assert V[1]>.6 and V[1]-max(V[0],V[2])>.4,f'el fondo no es verde: {(V*255).round()}'
R,G,B=I[...,0],I[...,1],I[...,2];ex=np.clip((G-np.maximum(R,B))/(V[1]-max(V[0],V[2])),0,1) # cuánto verde de fondo hay en cada punto
a=1-ex;a=np.clip((a-.07)/(.93-.07),0,1)
C=np.where(a[...,None]>.02,(I-(1-a[...,None])*V)/np.maximum(a[...,None],.02),0);C=np.clip(C,0,1);C[...,1]=np.minimum(C[...,1],np.maximum(C[...,0],C[...,2])*1.0) # lo que queda de verde en el borde, afuera
# un hilo del borde se come el color del de adentro: ahí es donde quedan los halos
ad=a>.985;ix=N.distance_transform_edt(~ad,return_distances=False,return_indices=True);d=N.distance_transform_edt(~ad);z=(a>0)&(a<=.985)&(d<4);C[z]=C[ix[0][z],ix[1][z]]
# --- 2. qué manchas son de cada trofeo: por la celda donde cae su centro, aunque se pasen un poco del renglón
L,n=N.label(a>.12);q=N.sum(np.ones_like(a),L,range(1,n+1)) if n else [];cm=N.center_of_mass(a,L,range(1,n+1)) if n else [];min_=W*H/12*.0006;de=np.full(n+1,-1)
for i in range(n):
    if q[i]>=min_:de[i+1]=min(2,int(cm[i][0]/H*3))*4+min(3,int(cm[i][1]/W*4))
due=de[L];me=[x for x in o.metal.split(',') if x];deja={int(x) for x in o.deja.split(',') if x};assert not me or len(me)==12,'--metal lleva 12'
hsv=np.asarray(Image.fromarray((C*255).round().astype('uint8')).convert('HSV')).astype(np.float32);tono=hsv[...,0]*360/255;sat=hsv[...,1]/255;val=hsv[...,2]/255
lum=C@np.array([.299,.587,.114],np.float32)
DOR=np.array([[.0,.18,.10,.01],[.22,.40,.24,.04],[.45,.70,.47,.10],[.62,.88,.67,.18],[.78,.97,.82,.35],[.92,1,.94,.68],[1,1,.99,.90]],np.float32) # del más oscuro al más claro, los dorados del juego
def dora(l):return np.stack([np.interp(l,DOR[:,0],DOR[:,k]) for k in(1,2,3)],-1)
sal=[];gr=Image.new('RGBA',(LADO*12,LADO));ch=Image.new('RGBA',(CHICO*12,CHICO))
for t in range(12):
    m=due==t;assert m.any(),f'no encontré el trofeo {t+1} (fila {t//4+1}, columna {t%4+1})';ys,xs=np.where(N.binary_dilation(m,iterations=2));y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    if min(y0,x0)<=1 or y1>=H-1 or x1>=W-1:print(f'OJO: el trofeo {t+1} toca el borde de la lámina')
    s=np.s_[y0:y1,x0:x1];ot=(due[s]>=0)&(due[s]!=t);A=np.where(ot,0,a[s]);c=C[s].copy();f=A>.6;cl=f&(val[s]>.5)
    co=cl&(sat[s]>.3);frio=(cl&(sat[s]<.25)).sum()/max(1,cl.sum());ho=np.median(tono[s][co]) if co.any() else 0
    x=me[t] if me else 'plata' if frio>.6 else 'bronce' if ho<33 else 'oro'
    if t+1 not in deja and x!='oro':
        l=lum[s];lo,hi=np.percentile(l[f],[1,99]);u=np.clip((l-lo)/max(.05,hi-lo),0,1);g=dora(u**(.95 if x=='plata' else 1))
        # solo el metal: lo que tiene otro color (madera, cintas, vidrio de color) queda igual
        k=np.clip((.34-sat[s])/.1,0,1) if x=='plata' else np.clip((40-np.abs(tono[s]-24))/8,0,1)*np.clip((sat[s]-.12)/.1,0,1);k[A<.6]=np.where(A[A<.6]>0,k[A<.6],0)
        c=c*(1-k[...,None])+g*k[...,None]
    # --- 3. al cuadro: el mismo alto para todos; los anchos, hasta el borde
    pm=np.concatenate([c*A[...,None],A[...,None]],-1);h,w=A.shape;e=(LADO-AIRE*2)/max(h,w);
    im=[Image.fromarray(pm[...,k].astype(np.float32),'F') for k in range(4)]
    for D,Z in((gr,LADO),(ch,CHICO)):
        k=e*Z/LADO;tw,th=max(1,round(w*k)),max(1,round(h*k));r=np.stack([np.asarray(i.resize((tw,th),Image.LANCZOS)) for i in im],-1);al=np.clip(r[...,3:],0,1);rgb=np.where(al>.004,r[...,:3]/np.maximum(al,.004),0);D.paste(Image.fromarray((np.clip(np.concatenate([rgb,al],-1),0,1)*255).round().astype('uint8'),'RGBA'),(t*Z+(Z-tw)//2,Z-th-round(AIRE*Z/LADO)))
    # verde que haya quedado, para avisar
    ver=((c[...,1]>c[...,0]+.06)&(c[...,1]>c[...,2]+.06)&(A>.3)).sum();sal.append((t+1,x,f'{w}x{h}',int(ver)))
gr.save(o.per+'/copas.webp',quality=86,method=6,alpha_quality=92);ch.save(o.per+'/copas-m.webp',quality=88,method=6,alpha_quality=95)
import os;print('número, metal en la lámina, medida, puntos verdosos');[print(' ',*x) for x in sal];print('copas.webp',os.path.getsize(o.per+'/copas.webp')//1024,'KB, copas-m.webp',os.path.getsize(o.per+'/copas-m.webp')//1024,'KB')
if o.mira:
    M=Image.new('RGB',(12*130,3*150+90),'#172548')
    def mt(im,x):
        # los mismos filtros que usa el juego (mitrofeo.css)
        z=np.asarray(im).astype(np.float32)/255;c=z[...,:3]
        def sa(c,s):K=np.array([[.213+.787*s,.715-.715*s,.072-.072*s],[.213-.213*s,.715+.285*s,.072-.072*s],[.213-.213*s,.715-.715*s,.072+.928*s]]);return np.clip(c@K.T,0,1)
        def hu(c,g):
            q=np.deg2rad(g);x,y=np.cos(q),np.sin(q);K=np.array([[.213+x*.787-y*.213,.715-x*.715-y*.715,.072-x*.072+y*.928],[.213-x*.213+y*.143,.715+x*.285+y*.140,.072-x*.072-y*.283],[.213-x*.213-y*.787,.715-x*.715+y*.715,.072+x*.928+y*.072]]);return np.clip(c@K.T,0,1)
        c=np.clip(sa(hu(c,175),.16)*1.06,0,1) if x==1 else np.clip(sa(hu(c,-17),1.1)*.82,0,1) if x==2 else c;return Image.fromarray((np.concatenate([c,z[...,3:]],-1)*255).astype('uint8'),'RGBA')
    for t in range(12):
        c=gr.crop((t*LADO,0,(t+1)*LADO,LADO))
        for x in range(3):q=mt(c,x).resize((124,124),Image.LANCZOS);M.paste(q,(t*130+3,x*150+10),q)
        q=ch.crop((t*CHICO,0,(t+1)*CHICO,CHICO)).resize((36,36),Image.LANCZOS);M.paste(q,(t*130+20,470),q);q=q.resize((24,24),Image.LANCZOS);M.paste(q,(t*130+76,478),q)
    M.save(o.mira)
