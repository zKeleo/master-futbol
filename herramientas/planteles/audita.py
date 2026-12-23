# revisa con números todas las jugadas del guion: saltos de la pelota, velocidades, giros de miembros, choques. Imprime solo lo raro
import asyncio,json,sys
from playwright.async_api import async_playwright
JS="""i=>{const J=mjPr.da?mjPr.da(i):mjPr.J[Object.keys(mjPr.J)[i]],o=[];for(let n=1;n<J.N-1;n++){const a=J.B[n-1],b=J.B[n];if(a.x<0&&b.x>=0&&J.gol==null&&Math.abs(b.y)<4&&b.z<2.7){o.push((n/60).toFixed(2)+' ENTRA AL ARCO Y NO ES GOL y '+b.y.toFixed(2)+' z '+b.z.toFixed(2));}}if(J.gol!=null){const b=J.B[Math.round(J.gol*60)];if(!(b.x>0&&Math.abs(b.y)<3.6&&b.z<2.4))o.push('GOL MAL '+b.x.toFixed(1)+' '+b.y.toFixed(1));}const to=J.pelota.flatMap(s=>[s.t0,s.t1]);
 for(let n=2;n<J.N-1;n++){const t=n/60,b=J.B[n],a=J.B[n-1],v=Math.hypot(b.x-a.x,b.y-a.y)*60,dz=Math.abs(b.z-a.z)*60,c=J.B[n-2],u=Math.hypot(a.x-c.x,a.y-c.y)*60;if(!b.mano&&(v>36||dz>16))o.push(t.toFixed(2)+' pelota a '+v.toFixed(0)+' z '+dz.toFixed(0));else if(!b.mano&&Math.abs(v-u)>4&&!to.some(x=>Math.abs(x-t)<.050))o.push(t.toFixed(2)+' pelota cambia '+u.toFixed(0)+'>'+v.toFixed(0));}
 J.A.forEach((a,k)=>{let mv=0,tv=0,mg=0,tg=0,pv=null,hu=0,th=0;for(let n=0;n<J.N-1;n++){const q=a.T[n],t=n/60;if(q.v>mv){mv=q.v;tv=t;}const p=a.V[n];if(pv){p.v.forEach((d,h)=>{if(h<3)return;const e=Math.acos(Math.max(-1,Math.min(1,d[0]*pv[h][0]+d[1]*pv[h][1]+d[2]*pv[h][2])))*57.3*60;if(e>mg){mg=e;tg=t;}});}pv=p.v;const su=Math.min(mjMueve.punta(p,-1)[2],mjMueve.punta(p,1)[2])-3.6;if(p.v[2][2]>.5&&su<hu){hu=su;th=t;}}if(mv>9.4)o.push('actor '+k+' corre a '+mv.toFixed(1)+' en '+tv.toFixed(2));if(mg>2300)o.push('actor '+k+' miembro a '+Math.round(mg)+' g/s en '+tg.toFixed(2));let tc=0,tt=0;for(let n=0;n<J.N-1;n+=2){const q=a.T[n],t=n/60;if((a.gestos||[]).some(z=>/festeja|lamenta|vuela/.test(z.k)&&t>z.t-.4))break;if((a.agarra||[]).some(z=>t>z[0]-.4)||(a.toca||[]).some(z=>z.que==='manos'&&Math.abs(t-z.t)<.5))continue;const f=mj2d.tapa(mjPr.P,{x:q.x,y:q.y,ya:q.ya*57.29578,po:a.V[n]});if(f>tc){tc=f;tt=t;}}if(tc>.25)o.push('actor '+k+' BRAZO EN LA CARA '+tc.toFixed(2)+' en '+tt.toFixed(2));if(hu<-2.5)o.push('actor '+k+' pie bajo el piso '+hu.toFixed(1)+' en '+th.toFixed(2));});
 return o}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':844,'height':390});E=[];g.on('pageerror',lambda e:E.append(str(e)));await g.goto('file:///home/claude/img/'+(sys.argv[1] if len(sys.argv)>1 else 'reales')+'-adentro.html');await g.wait_for_timeout(900);await g.evaluate('()=>mjPr.para&&mjPr.para()');print(E);n=await g.evaluate('()=>mjPr.G?mjPr.G.length:3');c=0
        for i in range(n):
            try:r=await g.evaluate(JS,i)
            except Exception as e:r=['ERROR '+str(e)[:300]]
            if r:c+=1;print(await g.evaluate('i=>mjPr.G?mjPr.G[i].id:Object.keys(mjPr.J)[i]',i),len(r),'|',' ; '.join(r[:6]))
        print('con algo raro:',c,'de',n);await b.close()
asyncio.run(m())
