# El paquete de muestra: un país inventado con selección, dos divisiones, copa, suplentes que chocan. Queda en pru/demo.json
from base import *;import imgs
Q="""async([TELA,TELA2,LIGA,COPA,BAN])=>{const E=[],ok=r=>{if(!r||r.mal)E.push(r);return r;},fi=async s=>new File([await(await fetch(s)).blob()],'x.png',{type:'image/png'});__sem(21);
 ok(await cdpNuevo('cero',{liga:'Primera de Tiza',n:12,pais:'Costa de Tiza'}));const k=Object.keys(CDP.p.H.paises)[0],l=cdpLigas()[0].id,T=cdpC(l).teams;ok(cdpLigaMas({arriba:l,n:10,name:'Segunda de Tiza'}));const c=ok(cdpCopaMas({name:'Copa del Mar',n:8})).id,c2=ok(cdpCopaMas({name:'Copa Faro',n:8})).id;
 ok(cdpPaisFicha(k,{ban:{d:'v',c:['#0b5fa5','#ffffff','#f2c200']},c1:'#0b5fa5',c2:'#ffffff',e:'g',sh:'#ffffff',conf:'S',nv:80,nom:'ITA',plata:4,tal:4}));
 const N=['Puerto Tiza','Nube Alta','Bahía Lápiz','Faro Viejo','Real Acuarela','Tinta y Papel','Unión Borrador','Sacapuntas','Deportivo Crayón','Los Pinceles','Goma FC','Atlético Regla'];
 T.forEach((t,i)=>ok(cdpClub(t,{n:N[i],lv:78-i*2,c1:['#12305e','#1c3f91','#d0202e','#14803c'][i%4],c2:'#ffffff',e:'lrlx'[i%4],info:0,ciudad:N[i],estadio:'Muelle Blanco',cap:22000})));
 ok(cdpClub(T[0],{dt:'Bruno Tintero',pres:'Marta Acuarela',socios:41000,apodo:'Los tizeros',fund:1931,hin:18000,plata:32500000,gol:['Beto Goma',187],tit:{liga:14,copa:2,[c]:6,[c2]:1},ins:{pre:5,can:4,med:4,fis:3},ropa:{sh:'#0b1530',so:'#f2c230'},k2:{c1:'#f4f4f2',c2:'#c8262b',e:'l'}}));
 ok(await cdpTela(T[0],await fi(TELA)));ok(await cdpTela(T[0],await fi(TELA2),true));
 ok(cdpClub(T[1],{pres:'Ramón Papelón de los Santos Mar',k2:{c1:'#f2c200',c2:'#1c3f91',e:'x',sh:'#1c3f91'}}));
 ok(await cdpLogo(l,await fi(LIGA)));ok(await cdpLogo(c,await fi(COPA)));ok(cdpComp(l,{col:'#1c4a8c',imp:4}));ok(cdpComp(c,{col:'#a5283f',imp:5}));ok(cdpComp(c2,{metal:'plata',imp:1,tramo:[0,40]}));
 for(const t of T)cdpPlantel(t);ok(cdpJug(T[0],0,{pie:'I',con:2027,cl:25000000,su:2100000,val:19000000,car:7}));ok(cdpConfig({cambios:3}));ok(cdpDatos({nombre:'Costa de Tiza',autor:'Tinta',descripcion:'Un país inventado'}));ok(await cdpPrepara());return[E,CDP.arch.partes.join('')];}"""
async def main(b):
    pg=await pagina(b);e,t=await pg.ev(Q,[imgs.TELA,imgs.TELA2,imgs.LIGA,imgs.COPA,imgs.BAN]);print(e,len(t),pg.err);open(M+'pru/demo.json','w').write(t)
corre(main)
