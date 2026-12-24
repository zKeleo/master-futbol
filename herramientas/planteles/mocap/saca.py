# saca los movimientos que usa el juego y los pasa al cuerpo de nuestros futbolistas -> mj_captura.js
import sys;sys.path.insert(0,'/home/claude/mocap')
from bvh import *
import json,base64
MU,PI_,PIEB=23,22,3.5            # muslo, pierna y tobillo-suelo de nuestro cuerpo (100 = alto total)
uni=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
VS=['ca','ho','es','md','pd','fd','mi','pi','fi','bd','ad','bi','ai'] # cadera y hombros (der->izq), espalda, muslo/pierna/pie der e izq, brazo/antebrazo der e izq
def girar(J,a):
    c,s=np.cos(-a),np.sin(-a);return{k:np.stack([v[:,0]*c-v[:,1]*s,v[:,0]*s+v[:,1]*c,v[:,2]],1) for k,v in J.items()}
def cuerpo(J):
    """direcciones de cada hueso [n,13,3] y raíz [n,3] en unidades de nuestro cuerpo"""
    m=lambda a,b:J[b]-J[a];cad=(J['LeftUpLeg']+J['RightUpLeg'])/2;hom=(J['LeftArm']+J['RightArm'])/2
    B=dict(ca=m('RightUpLeg','LeftUpLeg'),ho=m('RightArm','LeftArm'),es=hom-cad,md=m('RightUpLeg','RightLeg'),pd=m('RightLeg','RightFoot'),mi=m('LeftUpLeg','LeftLeg'),pi=m('LeftLeg','LeftFoot'),bd=m('RightArm','RightForeArm'),ad=m('RightForeArm','RightHand'),bi=m('LeftArm','LeftForeArm'),ai=m('LeftForeArm','LeftHand'))
    lp=np.median(np.linalg.norm(B['md'],axis=1)+np.linalg.norm(B['pd'],axis=1));e=(MU+PI_)/lp
    suelo=np.percentile(np.minimum(J['LeftToeBase'][:,2],J['RightToeBase'][:,2]),3)
    # el pie: la grabación va del tobillo a la punta, que apunta hacia abajo aun apoyado; se corrige ese ángulo
    for s,k in(('Right','fd'),('Left','fi')):
        v=uni(m(s+'Foot',s+'ToeBase'));z=J[s+'ToeBase'][:,2];ap=z<np.percentile(z,30);p=np.arcsin(v[:,2]);p0=np.median(p[ap]);q=p-p0;h=uni(v*[1,1,0]);B[k]=np.stack([h[:,0]*np.cos(q),h[:,1]*np.cos(q),np.sin(q)],1)
    V=np.stack([uni(B[k]) for k in VS],1)
    alto=lambda s:np.minimum(J[s+'ToeBase'][:,2],J[s+'Foot'][:,2]-np.percentile(J[s+'Foot'][:,2],3)+suelo)-suelo
    real=np.maximum(0,np.minimum(alto('Left'),alto('Right')))*e
    raiz=np.stack([cad[:,0]*e,cad[:,1]*e,0*real],1);b=bajo(V);raiz[:,2]=real-b
    return V,raiz,e,real
def bajo(V):
    """cuánto más abajo que la cadera queda la suela más baja"""
    o=[]
    for a,p,f in((3,4,5),(6,7,8)):
        t=-1.5+V[:,a,2]*MU+V[:,p,2]*PI_;fz=V[:,f,2];dn=-np.sqrt(np.maximum(0,1-fz**2));o+= [t+dn*3.5,t+fz*8.6+dn*2.5-1.7]
    return np.min(o,0)
def suave(x,k=5):
    w=np.hanning(k+2)[1:-1];w/=w.sum();r=k//2;y=np.concatenate([np.repeat(x[:1],r,0),x,np.repeat(x[-1:],r,0)]);return np.stack([np.apply_along_axis(lambda c:np.convolve(c,w,'valid'),0,y.reshape(len(y),-1))]).reshape(x.shape)
def ciclo(k,t0,t1,nf=24,lado=0,dmin=.4,dmax=1.4):
    """busca una vuelta completa del paso entre t0 y t1, la cierra y la remuestrea; empieza cuando el pie derecho va más adelante"""
    J=lee(k);h=J['Hips'];a,b=int(t0*60),min(len(h)-1,int(t1*60));d=h[b]-h[a];g=np.arctan2(d[1],d[0]);J=girar(J,g);q=(J['LeftUpLeg']-J['RightUpLeg'])[a:b].mean(0);J=girar(J,(np.pi/2 if q[0]<0 else -np.pi/2) if lado else 0);V,R,e,_=cuerpo(J);V=suave(V);best=None
    for i in range(a,b-int(dmin*60)):
        for j in range(i+int(dmin*60),min(b,i+int(dmax*60))):
            c=np.linalg.norm(V[i]-V[j]);c+=.6*np.linalg.norm((V[i+1]-V[i-1] if i else V[1]-V[0])-(V[min(j+1,len(V)-1)]-V[j-1]))
            if best is None or c<best[0]:best=(c,i,j)
    c,i,j=best;n=j-i;s=np.linspace(0,1,n+1)[:,None,None];Vc=V[i:j+1]-(V[j]-V[i])*(s-.5);Vc=Vc[:-1];A=(R[j]-R[i]);A[2]=0;Rc=(R[i:j+1]-R[i]-A*s[:,:,0])[:-1];Rc[:,2]=R[i:j,2]-(R[j,2]-R[i,2])*(s[:-1,0,0]-.5)
    x=np.arange(nf)/nf*n;q=np.floor(x).astype(int);u=(x-q);rs=lambda M:M[q%n]*(1-u).reshape(-1,*[1]*(M.ndim-1))+M[(q+1)%n]*u.reshape(-1,*[1]*(M.ndim-1));Vc=uni(rs(Vc));Rc=rs(Rc)
    pie=Vc[:,3,0]*MU+Vc[:,4,0]*PI_-(Vc[:,6,0]*MU+Vc[:,7,0]*PI_) if not lado else Vc[:,3,1]*MU+Vc[:,4,1]*PI_-(Vc[:,6,1]*MU+Vc[:,7,1]*PI_)
    r=int(np.argmax(pie));Vc=np.roll(Vc,-r,0);Rc=np.roll(Rc,-r,0);Rc[:,:2]-=Rc[:,:2].mean(0);sg=float(np.sign(A[1])) if lado else 1
    print(k,'ciclo %.2f-%.2f'%(i/60,j/60),'error %.2f'%c,'avance %.0f'%np.hypot(*A[:2]),'vel %.1f m/s de los nuestros'%(np.hypot(*A[:2])*.025/(n/60)),'cadera',Rc[:,2].min().round(1),Rc[:,2].max().round(1))
    return dict(V=Vc,R=Rc,D=float(np.hypot(*A[:2])),sg=sg,T=n/60)
def toma(k,t0,t1,fwd,fps=30,imp=None):
    """un gesto: fwd = 'viaje' o ángulo en función de la toma"""
    J=lee(k);g=fwd(J);J=girar(J,g);V,R,e,_=cuerpo(J);V=suave(V,5);a,b=int(t0*60),int(t1*60);I=np.arange(a,b+1,60//fps);R=R.copy();o=int((imp if imp is not None else t0)*60);R[:,:2]-=R[o,:2]
    return dict(V=uni(V[I]),R=suave(R)[I],T=(b-a)/60,imp=0 if imp is None else imp-t0,fps=fps)

def espejo(c):
    """la misma toma con la otra pierna: cambia derecha por izquierda"""
    V=c['V'][:,[0,1,2,6,7,8,3,4,5,11,12,9,10]].copy();V[:,:,1]*=-1;V[:,:2]*=-1;R=c['R'].copy();R[:,1]*=-1;return{**c,'V':V,'R':R}
ang=lambda i:(lambda J:(lambda v:np.arctan2(v[1],v[0]))(np.gradient(suave(J['RightToeBase']),axis=0)[int(i*60)]))
def viaje(a,b):return lambda J:(lambda d:np.arctan2(d[1],d[0]))(J['Hips'][int(b*60)]-J['Hips'][int(a*60)])
def frente(t):return lambda J:(lambda q:np.arctan2(-q[0],q[1]))(J['LeftUpLeg'][int(t*60)]-J['RightUpLeg'][int(t*60)])
C=dict(pica=ciclo('102_10',0,1.),corre=ciclo('09_01',0,1.2),trota=ciclo('02_03',0,1.4),camina=ciclo('07_01',.3,2.5),lado=ciclo('102_27',.3,1.42,lado=1,nf=20),
  quieto=toma('77_02',1,5,frente(3),fps=6),pega1=toma('10_05',1.75,3.25,ang(2.47),imp=2.47),pega2=toma('11_01',2.62,4.1,ang(3.37),imp=3.37),pega3=toma('10_03',.35,1.85,ang(1.12),imp=1.12),salto=toma('49_04',.95,1.95,viaje(.9,2.)),pen1=toma('11_01',1.77,4.9,ang(3.37),imp=3.37),pen2=toma('10_06',1.79,4.7,ang(3.39),imp=3.39),pen3=toma('10_05',.87,3.55,ang(2.47),imp=2.47),pen4=toma('10_03',.03,2.95,ang(1.12),imp=1.12),cabezazo=toma('13_11',1.42,2.75,viaje(1.0,2.4),imp=2.10),barrida=toma('90_18',.50,1.12,frente(.3)),sienta=toma('113_08',11.35,13.65,frente(13.4),fps=20),cae=toma('128_09',.44,1.20,viaje(.0,.6)),arriba=toma('139_16',1.40,3.75,frente(3.6),fps=20),frena=toma('127_05',.2,1.9,viaje(.1,.8)))
if __name__=='__main__':
    o={}
    for k,c in C.items():
        V=np.clip(np.round(c['V']*127),-127,127).astype(np.int8);R=np.round(c['R']*10).astype('<i2')
        o[k]=dict(n=len(V),v=base64.b64encode(V.tobytes()).decode(),r=base64.b64encode(R.tobytes()).decode(),**{q:round(c[q],3) for q in('D','T','imp','fps','sg') if q in c})
    t="/* Movimientos de personas reales, grabados con sensores (base de captura de Carnegie Mellon, mocap.cs.cmu.edu, creada con fondos NSF EIA-0196217; uso libre, también comercial).\n   Lo arma herramientas/planteles/mocap/saca.py: 13 direcciones de hueso por cuadro y la posición de la cadera. */\nwindow.mjCap="+json.dumps(o,separators=(',',':'))+";\n"
    open('/home/claude/scripts/mj_captura.js','w').write(t);print(len(t)//1024,'KB',{k:(c['n'],c.get('D')) for k,c in o.items()},o['lado']['sg'])
