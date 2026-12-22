# ¿hacen algo las instalaciones? El mismo club con todo en nivel 1 y con todo en nivel 5
import asyncio,sys
PTO=sys.argv[1] if len(sys.argv)>1 else '8765'
src=open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace("data-v=mundo","data-v=sudamerica").replace('8765',PTO)
exec(src+"""
    r=await ev('''()=>{S.config.ritmo='todos';const t0=JSON.stringify(S),out=[];const Q={est:3,pre:3,can:3,med:3,fis:3};
     for(const club of['Danubio','Cerro Largo'])for(const n of[1,5]){let les=0,dias=0,en=0,ne=0,lv0=0,lv1=0,pos=0,k=0,ju=[],pj=0;for(let rr=0;rr<14;rr++){S=normalizar(JSON.parse(t0));PLANT.clear();S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};const id=Object.values(S.teams).find(t=>t.n===club&&t.p==='URU').id;mcFirmar(id);for(const q in Q)ec().ins[q]=n;ec().in0={...ec().ins};lv0+=nivelJ(id);
       for(let y=0;y<4;y++){while(!S.se.fin){jugarFecha();for(const x of S.mc.nov)if(x.k==='les'){les++;dias+=x.d;}for(const q of S.mc.on)if(q){en+=mcEn(q);ne++;}}pos+=S.mc.his[S.mc.his.length-1].pos;k++;pj+=S.mc.bal[0];nuevaTemporada();ju.push(...S.jug[id].filter(j=>edadJ(j)<20&&!j[7]).map(j=>j[6]));}lv1+=nivelJ(id);}
      out.push([club,'nivel '+n,'lesiones por año '+(les/k).toFixed(1),'fechas afuera por año '+(dias/k).toFixed(0),'energía media '+(en/ne).toFixed(1),'nivel del equipo '+(lv0/14).toFixed(1)+' -> '+(lv1/14).toFixed(1),'puesto medio '+(pos/k).toFixed(1),'techo medio de los juveniles '+(ju.reduce((a,b)=>a+b,0)/ju.length).toFixed(1)]);}return out}''')
    for x in r:print('  '.join(x))
    print('errores',err);await b.close()
asyncio.run(main())
""")
