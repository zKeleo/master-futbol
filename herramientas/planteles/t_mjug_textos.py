# Todos los textos y los nombres más largos, en los cuatro tamaños: nada cortado ni encimado
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre,MIRA
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Maximiliano Echeverría');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]');await ev("async()=>{await mjCarga()}")
    async def ver(q):
        await pg.wait_for_timeout(60);x=await pg.evaluate(MIRA);x=[y for y in x if 'cortado' not in y or 'mj-' in y or 'La ' in y or 'El ' in y]
        if x: print('MIRAR',q,x[:4])
    for W,H in [(740,360),(844,390),(932,430),(1180,820)]:
        await pg.set_viewport_size({'width':W,'height':H});print(W,H)
        for n in ['Montevideo City Torque','Independiente del Valle','Central Córdoba','Atlético Mineiro','Academia Puerto Cabello']:
            ok=await ev("()=>{const q=Object.values(S.teams).find(t=>t.n.startsWith('"+n+"'));if(!q)return 0;const L=S.se.ligas[mcLiga().id],t=S.mc.club;window.N0=window.N0||S.teams[t].n;S.teams[t].n=q.n;for(const m of L.rounds[S.se.fecha])if(m[0]===t||m[1]===t){const r=m[0]===t?m[1]:m[0];S.teams[r].n=q.n;}ui.tab='mcSem';S.mj.pl=null;render();return q.n}")
            await ver('semana '+n)
            if n[:3] in('Mon','Ind'): await foto(f'largo-{W}-'+n[:3],False)
        for v in [0,10,24,30,40,46,58,66,70,76,87,95]:
            await ev(f"()=>{{S.mj.tec={v};S.mj.hin={v};S.mc.en[mjK()]={v};S.mj.pl=null;ui.tab='mcSem';render()}}");await ver(f'medidores {v}')
        for pu in range(10):
            await ev(f"()=>{{S.mj.pu={pu};S.mj.q=mjNace({pu},0,60);S.mj.q0={{...S.mj.q}};mjPone();ui.tab='mjYo';render()}}");await ver(f'ficha {pu}')
            await ev(f"()=>{{ui.tab='mcSem';S.mj.pl=null;render()}}");await ver(f'semana puesto {pu}')
        # la carrera, con pocos y con muchos años
        for k in range(4):
            await ev("()=>{const k="+str(k)+",T=ligas().filter(l=>l.tier===1).flatMap(l=>l.teams),n=[2,6,13,21][k],cl=[1,3,5,9][k];S.mj.his=Array.from({length:n},(_,i)=>({y:S.year-n+i,t:T[(Math.floor(i/n*cl)*17)%T.length],l:'Primera División',tier:1,pos:1,camp:i%4===2,cop:i%5===3?['Copa Libertadores','Recopa Sudamericana']:[],pj:40,g:12,a:5,no:6.7,nv:50+Math.round(35*Math.sin(Math.min(1,(i+1)/12)*1.5)-Math.max(0,i-15)*2)}));ui.tab='mjCar';render()}");await ver(f'carrera {k}')
            if W in(740,844): await foto(f'largo-{W}-carrera{k}',False)
        await ev("()=>{S.mj.his=[];S.mj.pu=7;S.mj.q=mjNace(7,0,60);S.mj.q0={...S.mj.q}}")
corre(c)
