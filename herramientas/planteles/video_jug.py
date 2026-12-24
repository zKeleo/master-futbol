# video de jugadas para mostrar. python3 video_jug.py salida.mp4 id:sem:opcion:sale ...
import asyncio,sys,base64,subprocess
from playwright.async_api import async_playwright
from aud_jug import abre
JS="""([id,sem,i,sale])=>{document.querySelector('#zz')?.remove();const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99999';document.body.append(d);const J=__J(id,sem),X=Jugadas.monta(d,J,{quieto:true,suerte:()=>sale});window.__X=X;X.pr.juega(i);window.__c=null;return new Promise(r=>setTimeout(()=>{const J=X.pr.Jv();r([X.pr.F.T,Math.min(J.dura,J.gol?J.gol+1.8:8)])},500))}"""
F="""t=>{const X=__X,J=X.pr.Jv(),j=t<X.pr.F.T?X.pr.base():J,n=Math.min(j.N-1,Math.round(t*60)),b=j.B[n],y=j.A.find(a=>a.yo).T[n],P=Jugadas._P(!X.pr.F.ata),p=P(b.x,b.y),q=P(y.x,y.y),w=[p[0]*.6+q[0]*.4,p[1]*.6+q[1]*.4-14],c=__c=__c?[__c[0]+(w[0]-__c[0])*.07,__c[1]+(w[1]-__c[1])*.07]:w;X.L.pinta(j,t,[c[0],c[1],3.5]);return X.L.g.canvas.toDataURL('image/jpeg',.92)}"""
async def m():
    f=None
    async with async_playwright() as p:
        br,g=await abre(p,844,390,2)
        for q in sys.argv[2:]:
            a=q.split(':');T,D=await g.evaluate(JS,[a[0],int(a[1]),int(a[2]),a[3]=='1']);t=max(0,T-1.2)
            while t<D:
                d=base64.b64decode((await g.evaluate(F,t)).split(',')[1])
                if not f:f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','crop=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
                f.stdin.write(d);t+=1/30
        print(g.E[:2]);await br.close()
    f.stdin.close();f.wait()
asyncio.run(m())
