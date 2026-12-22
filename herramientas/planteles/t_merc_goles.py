# ¿cambian los goleadores de partidos viejos? fecha por fecha, con compras y ventas en la ventana del medio
src=open('/home/claude/scripts/v17.py').read().replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'")
src=src.replace("[data-v=mundo]","[data-v=sudamerica]")
i=src.index("    R=await ev(")
exec(src[:i]+r"""
    r=await ev('''()=>{ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(ligas().find(l=>l.p==='URU').teams[3]);const out=[];
      for(let y=0;y<4;y++){const V={},ca={};let com=0,ven=0;while(!S.se.fin&&S.se.fecha<S.se.total-1){jugarFecha();
        if(S.se.fecha>1&&mrcVentana().ab){S.mc.plata+=3e6;for(const[j,t]of mrcBusca().slice(0,12)){const I=mrcInfo(t,j);if(I.no2)continue;ui.mrcO={t,k:jk(j),m:mrcRed(I.si*1.05)};mrcMandar();if(ui.mrcO.r&&ui.mrcO.r.t==='si'){com++;break;}}ui.mrcO=null;const o=mrcOf()[0];if(o){ui.mrcR={k:o.k};mrcResponder('si');ven++;ui.mrcR=null;}}
        for(const cid of[...Object.keys(S.se.ligas),...Object.keys(S.se.copas)])for(const x of jugadosDe(cid)){const k=mrcCl(cid,...x),g=JSON.stringify(goles(cid,...x).map((g,q)=>g.map(([i,m])=>plantel(x[q+1],S.year)[i].n+m)));if(V[k]&&V[k]!==g)ca[k]=1;V[k]=g;}}
        const cl=k=>{const[c,,a,b,ga,gb]=k.split('|');return mcClave(c,a,b,ga,gb)},n={};for(const cid of[...Object.keys(S.se.ligas),...Object.keys(S.se.copas)])for(const x of jugadosDe(cid)){const c=mcClave(cid,x[1],x[2],x[3],x[4]);n[c]=(n[c]||0)+1;}
        out.push({y:S.year,com,ven,partidos:Object.keys(V).length,cambian:Object.keys(ca).length,ajenos:Object.keys(ca).filter(k=>!k.split('|').includes(S.mc.club)).length,conMismoResultado:Object.keys(ca).filter(k=>n[cl(k)]>1).length});
        while(!S.se.fin)jugarFecha();nuevaTemporada();}return out}''')
    for x in r: print(x)
    print('errores',err);await b.close()
asyncio.run(main())
""")
