# El creador: arma un paquete usando cada función nueva, deshace, exporta, importa por la entrada segura y vuelve a exportar
from base import *
TELA=png(96,84,lambda x,y:(20,60,160,255) if (x//12+y//12)%2 else (240,240,250,255));LOGO=png(64,64,lambda x,y:(230,180,40,255) if (x-32)**2+(y-32)**2<900 else (0,0,0,0));BAN=png(60,40,lambda x,y:(200,30,40,255) if x<20 else (250,250,250,255) if x<40 else (20,120,60,255))
Q="""async([TELA,LOGO,BAN])=>{const R=[],ok=(n,r)=>{if(!r||r.mal)R.push('MAL '+n+': '+JSON.stringify(r));return r;},es=(n,a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))R.push('DISTINTO '+n+': '+JSON.stringify(a).slice(0,300)+' <> '+JSON.stringify(b).slice(0,300));};
 const fi=async s=>new File([await(await fetch(s)).blob()],'x.png',{type:'image/png'});__sem(7);
 ok('nuevo',await cdpNuevo('cero',{liga:'Liga de Tiza',n:10,pais:'Costa de Tiza'}));const k=Object.keys(CDP.p.H.paises)[0],l=cdpLigas()[0].id,T=cdpC(l).teams;
 const cop=ok('copa',cdpCopaMas({name:'Copa del Mar'})).id;const seg=ok('seg',cdpLigaMas({arriba:l,n:8})).id;
 const a=T[0],b=T[1];const antes=JSON.stringify(cdpPack());let n0=CDP.p.un.length;
 ok('club',cdpClub(a,{n:'Puerto Tiza',c1:'#1c3f91',c2:'#ffffff',e:'r',completo:'Club Social Puerto Tiza',dt:'Bruno Tintero',pres:'Marta Acuarela',socios:41000,hin:9000,cap:12000,plata:7500000,loc:1.2,gol:['Beto Goma',187],tit:{liga:4,copa:2,[cop]:3},ins:{pre:5,can:4,med:2,fis:1},ropa:{m:'#ff0000',sh:'#101010',so:'#ffffff'},k2:{c1:'#f2c200',c2:'#111111',e:'x'}}));
 ok('club b',cdpClub(b,{n:'Nube Alta',c1:'#1f41a0',c2:'#ffffff',e:'l',k2:{c1:'#ffffff',c2:'#1f41a0',e:'t',c3:'#d0202e',m:'#1f41a0'},filial:null}));
 ok('tela',await cdpTela(a,await fi(TELA)));ok('tela2',await cdpTela(T[2],await fi(TELA),true));ok('esc',await cdpEscudo(b,await fi(LOGO)));ok('logo',await cdpLogo(l,await fi(LOGO)));ok('logo2',await cdpLogo(cop,await fi(LOGO)));ok('ban',await cdpBandera(k,await fi(BAN)));
 ok('comp',cdpComp(l,{col:'#0b5fa5',imp:5}));ok('comp2',cdpComp(cop,{col:'#7a1e3a',metal:'plata',imp:5,tramo:[0,50]}));
 ok('ficha',cdpPaisFicha(k,{ban:{d:'v',c:['#c81e28','#ffffff','#14783c']},c1:'#ff6600',c2:'#112233',e:'t',c3:'#ffffff',sh:'#112233',nom:'KOR',plata:4,tal:5,conf:'S',nv:82}));
 cdpPlantel(a);ok('jug',cdpJug(a,0,{n:'Kim Tintero',pie:'I',con:CDP.p.H.anio+3,cl:12000000,su:900000,val:8000000,car:7,alt:191,pj:120,go:3}));const nj=ok('jugmas',cdpJugMas(b,{pie:'A',car:1})).i;
 ok('cfg',cdpConfig({cambios:3,mercado:'siempre',sorpresas:'pocas',localia:false}));ok('anio',cdpAnio(1998));ok('camp',cdpCampeones(cop,[[1997,a],[1996,'Un viejo club']]));ok('cont',cdpContinente('Mares',[k]));ok('previa',cdpPrevia(l,1997,a,40,18));
 const mc=cdpMasClub(a),mj=cdpMasJug(a,0),mt=cdpMasTorneo(cop),mp=cdpMasPais(k),md=cdpMasDatos();R.push(JSON.stringify({mc:{...mc,tela:!!mc.tela,kit:{...mc.kit,te:1}},mj,mt:{...mt,logo:!!mt.logo},mp:{...mp,img:!!mp.img,bandera:mp.bandera.slice(0,60)},md},null,0));
 for(const x of[mc.kit.m,mc.kit.sh,mc.kit.so,cdpMasClub(b).kit.m,cdpMasClub(b).kit2.m,cdpMasClub(b).kit2.sh])if(!/^#[0-9a-f]{6}$/.test(x))R.push('MAL color a la vista '+x);if(!(mj.auto.val>0))R.push('MAL val');
 R.push('malos: '+[cdpClub(a,{k2:{c1:'rojo'}}),cdpClub(a,{ropa:{m:'zzz'}}),cdpClub(a,{filial:a}),cdpComp(cop,{tramo:[50,51]}),cdpPaisFicha('ZZZ',{nv:3}),cdpPaisFicha(k,{ban:{d:'h',c:['#fff']}})].map(r=>r.mal||'ENTRÓ').join(' | '));
 R.push('revisa: '+JSON.stringify((await cdpRevisa()).map(x=>x.g+' '+x.t)));
 // deshacer todo y rehacer todo
 const lleno=JSON.stringify(cdpPack());await cdpEspera();let u=0;while(CDP.p.un.length>n0){ok('deshacer',await cdpDeshacer());u++;}es('deshecho',JSON.stringify(cdpPack()),antes);while(CDP.p.re.length)ok('re',cdpRehacer());es('rehecho',JSON.stringify(cdpPack()),lleno);
 await cdpEspera();const id=CDP.p.id;await cdpCierra();ok('abre',await cdpAbre(id));es('reabierto',JSON.stringify(cdpPack()),lleno);
 // archivo, entrada segura, partida, exportar, importar
 ok('prep',await cdpPrepara());const txt=CDP.arch.partes.join(''),e1=ok('entra',await paqDeArchivo(new File([txt],'x.json')));R.push('avisos '+JSON.stringify(e1.prev.avisos));const p1=clone(PAQ.pk.pk);
 const E=ok('empieza',await paqEmpieza(e1.prev));R.push('ESC '+Object.keys(ESC).length+' '+msClaves(S).join(','));const x1=packTexto(exportarPack());const e2=ok('entra2',await paqDeArchivo(new File([x1],'y.json')));PT.l=PT.l.slice(0,1);ok('empieza2',await paqEmpieza(e2.prev));const x2=packTexto(exportarPack());if(x1!==x2){let i=0;while(x1[i]===x2[i])i++;R.push('EXPORTA DISTINTO '+x1.slice(i-120,i+80)+' <> '+x2.slice(i-120,i+80));}else R.push('exportar e importar: igual, '+x1.length+' letras');
 // lo que salió de la partida contra lo que hizo el creador
 const X=JSON.parse(x1),f=(o,q)=>o.equipos.find(t=>t.id===q);for(const q of[a,b,T[2]]){const y=f(p1,q),z=f(X,q);for(const c of['ropa','k2','tela','tela2','escudo','loc'])es(q+'.'+c,y[c],z[c]);es('info '+q,y.info,z.info);es('extra jug '+q,(y.pl||[]).map(j=>[j[0],j[11]]).filter(j=>j[1]),z.pl.filter(j=>j[11]).map(j=>[j[0],j[11]]));}es('fichas',p1.fichas,X.fichas);es('config',p1.config,X.config);p1.competiciones.forEach((c,i)=>{for(const q of['logo','col','metal','imp','tramo'])es(c.id+q,c[q],X.competiciones[i][q]);});
 window.__pk=txt;return R;}"""
async def main(b):
    pg=await pagina(b);r=await pg.ev(Q,[TELA,LOGO,BAN]);print('\n'.join(r));open(M+'pru/tiza.json','w').write(await pg.evaluate('window.__pk'));print('errores',pg.err)
corre(main)
