# Arma los sonidos del juego con grabaciones reales y libres (CC0). python3 arma_sonidos.py  (los originales van en /home/claude/snd)
import numpy as np,subprocess,glob
A='/home/claude/snd/';C=A+'godot-crowd-sound/addons/crowd_sound/samples/';K=A+'kenney-interface-sounds/addons/kenney_interface_sounds/';S='/home/claude/master-futbol/sonidos/';H=44100
def lee(f,fil='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',fil,'-ac','1','-ar',str(H),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
def rms(x):return np.sqrt((x*x).mean())
def guarda(n,x,pico=.8,kb=64,sr=H):
    x=x/abs(x).max()*pico;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(H),'-ac','1','-i','-','-ar',str(sr),'-b:a',f'{kb}k','-map_metadata','-1',S+n+'.mp3'],input=x.astype('<f4').tobytes(),check=True);print(n,round(len(x)/H,2),'s')
def borde(x,a=.004,b=.03):
    x=x.copy();n,m=int(a*H),min(len(x),int(b*H));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m)**2;return x
def nivela(x,s=1.2,f=.75): # las subidas y bajadas grandes se achican, así el fondo queda parejo
    e=np.sqrt(np.convolve(x*x,np.hanning(int(s*H))/np.hanning(int(s*H)).sum(),'same'))+1e-4;return x*(rms(x)/e)**f
# la tribuna: pedazos de partidos reales encadenados, y el final se funde con el principio
def tribuna():
    fil='highpass=f=90,lowpass=f=6500';c=lee(C+'cheer_loop.ogg',fil);h4=lee(C+'chant_4.ogg',fil);h2=lee(C+'chant_2.ogg',fil);q=lambda x,a,b:nivela(x[int(a*H):int(b*H)])
    L=[q(c,.1,5),q(h4,1.2,14.2),q(c,6.8,11.9),q(h2,1.5,16)];L=[x/rms(x) for x in L];F=int(1.6*H);w=np.sin(np.linspace(0,np.pi/2,F));o=L[0].copy()
    for x in L[1:]:o=np.concatenate([o[:-F],o[-F:]*w[::-1]+x[:F]*w,x[F:]])
    o[:F]=o[:F]*w+o[-F:]*w[::-1];o=o[:-F];T=len(o)
    print('vuelta exacta:',T/H);guarda('tribuna',np.concatenate([o,o[:H]]),.7,72,32000);return T/H
def pito():
    p=lee(A+'p1.ogg');i=np.argmax(abs(p)>.05*abs(p).max());p=p[max(0,i-60):]
    eco=lambda x:(lambda y:sum((np.concatenate([np.zeros(int(d*H)),x*g,np.zeros(len(y)-len(x)-int(d*H))]) for d,g in((0,1),(.061,.2),(.137,.13),(.23,.08),(.34,.04)))))(np.zeros(len(x)+int(.36*H)))
    junta=lambda l:(lambda o:[o.__setitem__(slice(int(t*H),int(t*H)+len(x)),o[int(t*H):int(t*H)+len(x)]+x) for t,x in l] and o)(np.zeros(max(int(t*H)+len(x) for t,x in l)))
    co=borde(p[:int(.2*H)],.002,.04)
    guarda('pito',borde(eco(p)),.75);guarda('pito2',borde(eco(junta([(0,co),(.3,p)]))),.75);guarda('pito3',borde(eco(junta([(0,co),(.32,co),(.64,p)]))),.75)
if __name__=='__main__':
    tribuna();pito()
    guarda('uh',borde(lee(C+'ooh_1.ogg')[int(.25*H):int(3.6*H)],.02,.9),.8)
    guarda('contra',borde(lee(C+'goal_2.ogg','lowpass=f=4800')[:int(4.6*H)],.05,1.8),.7) # el gol del rival en su cancha
    r,k=lee(C+'goal_3.ogg'),lee(C+'chant_4.ogg');n=int(2.5*H);w=np.linspace(0,1,n);r=r[:int(7.5*H)];r=r/rms(r);k=k[int(5*H):int(12*H)];k=k/rms(k)
    guarda('campeon',borde(np.concatenate([r[:-n],r[-n:]*(1-w)+k[:n]*w,k[n:]]),.02,2.2),.8,80)
    guarda('abre',np.concatenate([borde(lee(glob.glob(A+'kenney-ui-audio/addons/*/click1.wav')[0]),.001,.01),np.zeros(2000)]),.95,96) # el 7 de elige_toque.py, lo eligió el usuario
    guarda('patea',borde(lee(A+'Unmatch/public/sfx/kick-2.mp3')),.8);guarda('toca',borde(lee(A+'Unmatch/public/sfx/touch-1.mp3'),.002,.02),.6)
