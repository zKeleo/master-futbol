# misma suerte, antes (v69) y ahora: misma historia. python3 igual.py
import asyncio,json,base
OLD=open('/home/claude/r68/index.html').read();R={}
async def m(cual,modo):
    async def f(pg,ev):
        R[cual,modo]=await ev("""async()=>{let a=777;Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};S.config.ritmo='todos';
        for(let i=0;i<4;i++){if(S.se.fin){if(S.mj){const M=S.mj;if(M.of&&M.of.length)mjFirma(M.of[0]);else mjSigue();}else{const m=S.mc;if(m.ofs&&m.ofs.length){mcFirmar(m.ofs[0].t);nuevaTemporada();}else{m.hasta=S.year+2;nuevaTemporada();}}}
          let n=0;while(!S.se.fin&&n++<400){await jugarFecha(true);if(S.mj){S.mj.sl=null;S.mj.ver=null;S.mj.le=null;}}await new Promise(r=>setTimeout(r,300));}
        const s=JSON.stringify([S.se,S.mc,S.mj,S.jug,S.hist,S.teams]);let h=0;for(let i=0;i<s.length;i++)h=h*31+s.charCodeAt(i)|0;return[S.year,s.length,h,a]}""")
    import builtins
    ab=builtins.open
    def o(p,*k,**q):
        return ab('/home/claude/r68/index.html',*k,**q) if cual=='v' and str(p).endswith('juego/index.html') else ab(p,*k,**q)
    base.open=o;await base.corre(modo,f)
for modo in('mc','mj'):
    for c in 'vn':asyncio.run(m(c,modo));print(c,modo,R[c,modo])
    print(modo,'IGUAL' if R['v',modo]==R['n',modo] else 'DISTINTO')
