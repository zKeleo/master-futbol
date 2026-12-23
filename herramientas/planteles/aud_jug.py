# revisa todas las decisiones: 59 jugadas x 3 opciones x sale/no sale (y varias suertes). python3 aud_jug.py [semillas] [id]
import asyncio,sys,json
from playwright.async_api import async_playwright
V=sys.argv if __name__=="__main__" else [""];SE=int(V[1]) if len(V)>1 else 1;SOLO=V[2] if len(V)>2 else ""
AMB="""()=>{window.__co=[['Ramírez',9,'DC'],['Bonfiglio',11,'EI'],['Boggio',8,'MC'],['Pérez',5,'MCD'],['Lema',2,'DFC'],['Ferro',1,'ARQ']].map(([nom,num,pos])=>({nom,num,pos,nv:62}));window.__ri=[['Suárez',9,'DC'],['Recoba',7,'ED'],['Lodeiro',10,'MCO'],['Coates',3,'DFC'],['Polenta',4,'DFC'],['Mejía',1,'ARQ'],['Cándido',6,'LI']].map(([nom,num,pos])=>({nom,num,pos,nv:62}));
window.__J=(id,sem)=>{const J={id,sem,o:{yo:{nom:'Silvera',num:19,cara:0,q:{vel:71,gam:66,rem:62,fis:58,pas:58,def:60,ref:64,sal:60,jue:50}},mio:{col:['#D3262B','#14182B','#F2F4F8'],pat:'rayas'},riv:{col:['#F2F4F8','#1D4FA3'],pat:'lisa'},comp:__co,rivs:__ri,dif:0,piernas:.9}};J.op=Jugadas._foto(J).op;return J;};}"""
JS="""([id,sem,i,sale,h])=>{const J=__J(id,sem);J.h=h||[];const F=Jugadas._foto(J);if(!F)return{no:1};const x=mjDecide.sigue(F,i,sale,1),K=Jugadas._K(J.o),P=Jugadas._P(!F.ata),j=mjMueve.arma(mjGuion.lista(x.g,K)),T=F.T,n0=Math.round(T*60),o=[],r=x.r,JJ=j;
 const D=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);if(r.gol&&JJ.gol==null)o.push('DICE GOL Y NO ENTRA');if(!r.gol&&JJ.gol!=null)o.push('ENTRA Y NO DICE GOL');
 for(let n=n0;n<j.N-1;n++){const a=j.B[n-1],b=j.B[n];if(a.x<0&&b.x>=0&&j.gol==null&&Math.abs(b.y)<3.7&&b.z<2.5)o.push((n/60).toFixed(2)+' ENTRA AL ARCO');}
 if(j.gol!=null){const b=j.B[Math.round(j.gol*60)];if(!(b.x>0&&Math.abs(b.y)<3.62&&b.z<2.4))o.push('GOL MAL '+b.x.toFixed(1)+' '+b.y.toFixed(1)+' '+b.z.toFixed(1));}
 const to=j.pelota.flatMap(s=>[s.t0,s.t1]);let u0=0;
 for(let n=n0;n<j.N-1;n++){const t=n/60,b=j.B[n],a=j.B[n-1],v=Math.hypot(b.x-a.x,b.y-a.y)*60;if(!b.mano&&v>38)o.push(t.toFixed(2)+' pelota a '+v.toFixed(0));if(b.mano&&v>16)o.push(t.toFixed(2)+' pelota en mano salta '+v.toFixed(0));}
 // cada toque: que el pie esté cerca de la pelota
 for(const s of j.pelota)if(s.pie!=null&&s.t0>=T-.05){const n=Math.min(j.N-1,Math.round(s.t0*60)),d=D(j.A[s.pie].T[n],j.B[n]);if(d>1.35)o.push(s.t0.toFixed(2)+' LE PEGA DE LEJOS '+d.toFixed(2));}
 j.A.forEach((a,k)=>{let mv=0,tv=0,mg=0,tg=0,pv=null,hu=0,th=0,gi=0,ti=0,tc=0,tt=0;for(let n=n0;n<j.N-1;n++){const q=a.T[n],t=n/60,p=a.V[n];if(q.v>mv){mv=q.v;tv=t;}if(pv)p.v.forEach((d,h)=>{if(h<3)return;const e=Math.acos(Math.max(-1,Math.min(1,d[0]*pv[h][0]+d[1]*pv[h][1]+d[2]*pv[h][2])))*3438;if(e>mg){mg=e;tg=t;}});pv=p.v;const g=Math.abs(Math.atan2(Math.sin(q.ya-a.T[n-1].ya),Math.cos(q.ya-a.T[n-1].ya)))*60;if(g>gi){gi=g;ti=t;}
   if(!p.sue){const su=Math.min(mjMueve.punta(p,-1)[2],mjMueve.punta(p,1)[2])-3.6;if(p.v[2][2]>.5&&su<hu){hu=su;th=t;}}
   if(n%3===0&&!(a.gestos||[]).some(z=>/festeja|lamenta|vuela|barre|cae/.test(z.k)&&t>z.t-.4)&&!(a.agarra||[]).some(z=>t>z[0]-.4)&&!(a.toca||[]).some(z=>z.que==='manos'&&Math.abs(t-z.t)<.5)){const f=mj2d.tapa(P,{x:q.x,y:q.y,ya:q.ya*57.29578,po:p});if(f>tc){tc=f;tt=t;}}}
  const Z=F.g.act[k].arq?'arq':F.g.act[k].yo?'yo':k;if(mv>8.6)o.push(Z+' corre a '+mv.toFixed(1)+' en '+tv.toFixed(2));if(mg>2500)o.push(Z+' miembro '+Math.round(mg)+' en '+tg.toFixed(2));if(gi>14)o.push(Z+' gira '+gi.toFixed(0)+' en '+ti.toFixed(2));if(hu<-2.5)o.push(Z+' pie bajo piso '+hu.toFixed(1)+' en '+th.toFixed(2));if(tc>.25)o.push(Z+' BRAZO EN LA CARA '+tc.toFixed(2)+' en '+tt.toFixed(2));});
 let ch=9,cq='';for(let n=n0+20;n<j.N-1;n+=6)for(let a=0;a<j.A.length;a++)for(let b=a+1;b<j.A.length;b++){if(j.gol!=null&&n/60>j.gol+.8)continue;const d=D(j.A[a].T[n],j.A[b].T[n]);if(d<ch){ch=d;cq=a+'-'+b+' en '+(n/60).toFixed(2);}}if(ch<.52)o.push('SE PISAN '+cq+' '+ch.toFixed(2));
 return{cad:!!x.cad,k:F.op[i].k,op:F.op.map(o=>o.k+(o.pica?'!':'')),fin:x.g.fin,d:+j.dura.toFixed(1),tit:r.tit,o};}"""
async def abre(p,W=844,H=390,esc=1):
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=esc,service_workers='block');g=await c.new_page();g.E=[];g.on('pageerror',lambda e:g.E.append(str(e)))
    await g.route('**/jugadas.json',lambda r:r.fulfill(path='/home/claude/jug/jugadas.json'));await g.goto('http://localhost:8765/index.html');await g.wait_for_timeout(700)
    await g.add_script_tag(path='/home/claude/jug/jugadas.js');await g.evaluate(AMB);await g.evaluate('()=>Jugadas.lista()');return b,g
async def m():
    async with async_playwright() as p:
        b,g=await abre(p);print(g.E[:3]);ids=await g.evaluate('()=>Jugadas._G().map(g=>g.id)');n=c=0;import collections;cu=collections.Counter();et=collections.Counter();ks=collections.Counter()
        for id in ids:
            if SOLO and id not in SOLO.split(',') and not(SOLO=='orig' and len(id)==3) and not(SOLO=='giro' and len(id)>3):continue
            for s in range(1,SE+1):
                cola=[[]]
                while cola:
                    h=cola.pop(0)
                    for i in range(3):
                        for sale in(True,False):
                            n+=1
                            try:r=await g.evaluate(JS,[id,s,i,sale,h])
                            except Exception as e:r={'k':'?','fin':'','d':0,'tit':'','cad':0,'op':[],'o':['ERROR '+str(e)[:260]]}
                            if r.get('no'):continue
                            et[len(h)]+=1;ks[len(h),r['k']]+=1
                            if r['cad']:cola.append(h+[[i,1]])
                            for q in r['o']:cu[' '.join(w for w in q.split() if not any(ch.isdigit() for ch in w))]+=1
                            if r['o']:c+=1;print(id,s,json.dumps(h),i,'sale' if sale else 'no',r['k'],r['fin'],r['d'],'|',' ; '.join(r['o'][:5]))
        print('pasos',dict(et));print(sorted(ks.items()))
        print('con algo:',c,'de',n);print(cu.most_common(30));print(g.E[:3]);await b.close()
if __name__=='__main__':asyncio.run(m())
