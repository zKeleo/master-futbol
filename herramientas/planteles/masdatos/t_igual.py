# Misma suerte, mismo mundo, antes y después de parche_mas: mundo inventado y un paquete importado, en los tres modos, dos temporadas. También las camisetas, los colores y los números de las pantallas
from base import *
Q="""async([que,modo,txt])=>{const h=x=>{const s=JSON.stringify(x)||'';let q=0;for(let i=0;i<s.length;i++)q=q*31+s.charCodeAt(i)|0;return s.length+':'+q;};__sem(11);let e='';try{
 if(que==='mundo'){const x=aplicarPack(mmArma(5));if(x.length)throw x;}else{const r=await paqDeArchivo(new File([txt],'x.json'));if(r.mal)throw r.mal;__sem(12);const x=aplicarPack(clone(PAQ.pk.pk));if(x.length)throw x;}
 bvTermina();__sem(13);S.config.ritmo='todos';const L=ligas()[0];S.miPais=L.p;usarMiPais();const O=[];
 if(modo==='mc'){ui.mcn={paso:'dt',dt:{n:'Prueba',p:L.p,e:38,o:'futbolista',es:'parejo',c:0}};mcFirmar(L.teams[2]);}if(modo==='mj'){mjBorr();Object.assign(S.mjN,{n:'Prueba Uno',p:que==='mundo'?'URU':L.p,pu:9,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);}
 for(let y=0;y<2;y++){let i=0;while(!S.se.fin&&i++<300){if(S.mj&&S.mj.le)mjCura();jugarFecha(true);if(S.mc&&!S.mj&&i%9===0)O.push(h([vMcSem(),vEcClub(),vMercado()]));if(S.mj&&S.mj.sl&&i%2)O.push(h(S.mj.sl.L));}if(S.mj)S.mj.of=[];O.push(h([vResumen(),vPalmares(),vLigas(),vCopas()]));if(y<1)nuevaTemporada();}
 O.push(h(Object.values(S.teams).map(kitT)),h(Object.keys(S.teams).slice(0,40).map(pEquipo)));
 return[S.year,h(S.teams),h(S.comps),h(S.jug),h(S.hist),h(S.se),h(S.mc),h(S.mj),h(S.mcEco),h(exportarPack()),h(O),Math.random()];}catch(x){return['ERROR',String(x&&x.stack||x).slice(0,300)];}}"""
async def main(b):
    ch=open('/home/claude/importa/pru/chico.json').read()
    for que in('mundo','chico'):
        for modo in('sim','mc','mj'):
            R=[]
            for h in('antes.html','index.html'):
                pg=await pagina(b,h);R.append(await pg.ev(Q,[que,modo,ch]));
                if pg.err:print('  errores',h,pg.err[:3])
                await pg.context.close()
            n='año clubes torneos jugadores historia temporada miclub mijug eco exportar pantallas azar'.split();print('IGUAL' if R[0]==R[1] else 'DISTINTO',que,modo,R[0][:2],'' if R[0]==R[1] else [n[i] for i in range(len(R[0])) if R[0][i]!=R[1][i]] if len(R[0])==len(R[1]) else R,flush=True)
corre(main)
