import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ---- cupos ----
i=s.index("function clasificados(c,modo){");j=s.index("function contar(c,prof=0){")
s=s[:i]+r"""/* quiénes juegan una copa. Cada fuente es una de estas:
   {liga,desde,hasta} o {liga,desde,hasta,abajo}   puestos de una liga
   {copa,desde,hasta,sino:'liga'}                  puestos de otra copa; si ya entró por otro lado, pasa al siguiente de esa liga
   {equipo}                                        siempre el mismo
   {lista:[ids],cuantos}                           algunos de una lista: cada temporada los que lleguen mejor (los países sin liga en el paquete)
   c.sin = copas que se arman antes: el que juega una de esas no juega esta. c.inicio = los de la primera temporada, si se conocen.
   Un filial (equipo.filial) no juega copas ni sube. */
function clasificados(c,modo){
  const out=[],usados=new Set();
  for(const x of c.sin||[]){const k=S.se&&S.se.copas[x],d=comp(x);(k&&k.teams?k.teams:d&&!(d.sin||[]).includes(c.id)?clasificados(d,modo):[]).forEach(t=>usados.add(t));}
  if(modo==='anterior'&&!S.hist.length&&c.inicio&&c.inicio.every(t=>S.teams[t]))return c.inicio.slice();
  const add=(t,pos)=>{if(S.teams[t]&&!usados.has(t)){usados.add(t);out.push({id:t,pos});}};
  for(const f of c.fuentes){
    if(f.equipo){add(f.equipo,99);continue;}
    if(f.lista){f.lista.filter(t=>S.teams[t]&&!usados.has(t)).map(t=>[t,S.teams[t].lv+gauss()*5]).sort((a,b)=>b[1]-a[1]).slice(0,f.cuantos).forEach(([t],k)=>add(t,k+1));continue;}
    let o=[];
    if(f.copa){const cup=S.se&&S.se.copas[f.copa];if(modo==='actual'&&cup)o=rankingCopa(cup);else if(modo==='anterior')o=copaAnterior(f.copa);}
    else o=ordenTabla(f.liga,modo);
    o=o.filter(t=>S.teams[t]&&!S.teams[t].filial);
    const falta=Math.max(0,f.hasta-f.desde+1),idx=[];
    if(f.sino){let n=falta;o.slice(f.desde-1,f.hasta).forEach((t,k)=>{if(!usados.has(t)){add(t,k+1);n--;}});if(n>0)ordenTabla(f.sino,modo).filter(t=>S.teams[t]&&!S.teams[t].filial&&!usados.has(t)).slice(0,n).forEach((t,k)=>add(t,k+1));continue;}
    if(f.abajo){for(let i=o.length-f.desde;i>=0&&idx.length<falta;i--)if(!usados.has(o[i]))idx.push(i);idx.sort((a,b)=>a-b);}
    else for(let i=Math.max(0,f.desde-1);i<o.length&&idx.length<falta;i++)if(!usados.has(o[i]))idx.push(i);
    idx.forEach(i=>add(o[i],i+1));
  }
  if(c.orden==='lista')return out.map(x=>x.id);
  return out.sort((a,b)=>a.pos-b.pos||S.teams[b.id].lv-S.teams[a.id].lv).map(x=>x.id);
}
// campeón y finalista de una copa en la temporada pasada; en la primera, el último campeón que trae el paquete
function copaAnterior(id){
  const h=S.hist[S.hist.length-1];if(h)return h.copas[id]?[h.copas[id].champ,h.copas[id].sub].filter(Boolean):[];
  const l=S.campeones&&S.campeones[id];return l&&l.length?[l[l.length-1][1]]:[];
}
"""+s[j:]
rep("    if(f.equipo){n++;continue;}\n    const tot=f.copa?contar(comp(f.copa),prof+1):ordenTabla(f.liga,'definicion').length;","    if(f.equipo){n++;continue;}if(f.lista){n+=Math.min(f.cuantos|0,f.lista.length);continue;}if(f.sino){n+=f.hasta-f.desde+1;continue;}\n    const tot=f.copa?contar(comp(f.copa),prof+1):ordenTabla(f.liga,'definicion').filter(t=>!(S.teams[t]&&S.teams[t].filial)).length;")
rep("suben=new Set(U?tl.slice(0,U):[]);","suben=new Set(U?tl.filter(t=>!(S.teams[t]&&S.teams[t].filial)).slice(0,U):[]);")
rep("if(e.loc!=null)t.loc=+e.loc;","if(e.loc!=null)t.loc=+e.loc;if(e.filial)t.filial=String(e.filial);")
rep("if(t.loc!=null)e.loc=t.loc;","if(t.loc!=null)e.loc=t.loc;if(t.filial)e.filial=t.filial;")
rep("continue;}\n        if(f.copa!=null){if(cids","continue;}\n        if(f.lista!=null){if(!Array.isArray(f.lista)||!(f.cuantos>=1)||f.lista.some(t=>!ids.has(t)))e(`La copa ${q} tiene una lista de equipos que no cierra.`);continue;}\n        if(f.sino!=null&&cids.get(f.sino)!=='liga')e(`La copa ${q} toma equipos de una liga que no existe (\"${f.sino}\").`);\n        if(f.copa!=null){if(cids")
rep("      if(c.efecto!=null&&(typeof c.efecto!=='object'","      for(const k of['sin','inicio'])if(c[k]!=null&&(!Array.isArray(c[k])||c[k].some(x=>k==='sin'?cids.get(x)!=='copa':!ids.has(x))))e(`La copa ${q} nombra algo que no existe.`);\n      if(c.efecto!=null&&(typeof c.efecto!=='object'")
rep("<button class=\"x\" data-act=\"quitarF\" data-i=\"${i}\" aria-label=\"Quitar\">×</button></div>`;\n    if(f.copa)return`<div","<button class=\"x\" data-act=\"quitarF\" data-i=\"${i}\" aria-label=\"Quitar\">×</button></div>`;\n    if(f.lista)return`<div class=\"fuente\"><span style=\"flex:1 1 auto\">${f.cuantos} de ${f.lista.length} clubes de otros países</span><button class=\"x\" data-act=\"quitarF\" data-i=\"${i}\" aria-label=\"Quitar\">×</button></div>`;\n    if(f.copa)return`<div")
rep("if(c.fuentes.some(f=>f.copa)&&c.cuando==='durante'&&!promo)h+=`<p class=\"aviso\">Los equipos que vienen de otra copa solo se pueden tomar si esta se juega al terminar las ligas.</p>`;","if(c.fuentes.some(f=>f.copa)&&c.cuando==='durante'&&!promo)h+=`<p class=\"nota\">Los que vienen de otra copa son los de la temporada anterior.</p>`;")
# 'entrada': los puestos con que llegan a la copa (para armar un reducido escalonado)
rep("  if(x.e==='anual')return anualDe(L)","  if(x.e==='entrada')return L.teams.slice(a-1,b);\n  if(x.e==='anual')return anualDe(L)")
rep("(x.e!=='anual'&&!vistos.has(x.e))","(x.e!=='anual'&&x.e!=='entrada'&&!vistos.has(x.e))")
rep("vistos.has(e.id)||e.id==='anual')","vistos.has(e.id)||e.id==='anual'||e.id==='entrada')")
rep("const nomEt=(id,ets)=>id==='anual'?'la tabla anual':","const nomEt=(id,ets)=>id==='anual'?'la tabla anual':id==='entrada'?'los clasificados':")
# vitrina: títulos de Europa
rep("intercontinental:'Copa Intercontinental'};","intercontinental:'Copa Intercontinental',champions:'Champions League',europaleague:'Europa League',conference:'Conference League',recopa_europa:'Recopa de Europa',supercopa_europa:'Supercopa de Europa',copaliga:'Copa de la Liga'};")
rep("['liga','copa','libertadores','intercontinental','sudamericana','recopa','segunda'].map","['liga','copa','champions','libertadores','intercontinental','europaleague','sudamericana','conference','recopa_europa','supercopa_europa','recopa','copaliga','segunda'].map")
# goleadores inventados con nombres de cada país
rep("// cuánto pesa cada puesto del plantel","""const NOM_PAIS={
  ENG:['Jack,Harry,Callum,Jamie,Ryan,Luke,Tom,Lewis,Ben,Connor,Joe,Danny,Kieran,Marcus,Alfie,Charlie,Aaron,Nathan,Tyrone,Jordan,Elliot,Sam,Reece,Kyle,Dominic','Walker,Hughes,Bennett,Carter,Turner,Foster,Mitchell,Cooper,Ward,Morgan,Parker,Barnes,Hughes,Palmer,Shaw,Collins,Webb,Harvey,Mills,Reid,Fletcher,Dawson,Marsh,Holmes,Hudson,Barker,Spencer,Lawson,Gibson,Pearce'],
  GER:['Lukas,Jonas,Felix,Maximilian,Leon,Finn,Niklas,Tim,Jan,Moritz,Julian,Florian,Tobias,Fabian,Dennis,Marcel,Kevin,Philipp,Simon,Emre,Robin,Marvin,Nico,Sebastian,Timo','Müller,Schmidt,Schneider,Fischer,Weber,Wagner,Becker,Hoffmann,Koch,Richter,Klein,Wolf,Neumann,Schwarz,Zimmermann,Krüger,Hartmann,Lange,Werner,Krause,Lehmann,Köhler,Maier,Huber,Vogel,Friedrich,Keller,Berger,Winkler,Brandt'],
  FRA:['Lucas,Hugo,Théo,Antoine,Mathis,Enzo,Kylian,Romain,Alexandre,Florian,Jordan,Maxime,Yanis,Karim,Moussa,Ibrahima,Adrien,Valentin,Clément,Rayan,Bryan,Jérémy,Nabil,Corentin,Amine','Martin,Bernard,Dubois,Moreau,Laurent,Lefebvre,Leroy,Roux,Fournier,Girard,Bonnet,Dupont,Lambert,Fontaine,Rousseau,Faure,Mercier,Blanc,Guérin,Diallo,Traoré,Koné,Camara,Diop,Benali,Haddad,Renaud,Perrin,Chevalier,Marchand'],
  ITA:['Marco,Luca,Matteo,Andrea,Lorenzo,Davide,Simone,Federico,Alessandro,Riccardo,Gabriele,Nicolò,Stefano,Antonio,Giacomo,Pietro,Francesco,Daniele,Filippo,Manuel,Roberto,Edoardo,Mattia,Samuele,Leonardo','Rossi,Russo,Ferrari,Esposito,Bianchi,Romano,Colombo,Ricci,Marino,Greco,Bruno,Gallo,Conti,De Luca,Mancini,Costa,Giordano,Rizzo,Lombardi,Moretti,Barbieri,Fontana,Santoro,Mariani,Rinaldi,Caruso,Ferrara,Galli,Martini,Leone'],
  NED:['Daan,Sem,Thijs,Bram,Lars,Jesse,Ruben,Niels,Sven,Joost,Koen,Rick,Wout,Mats,Stijn,Jurriën,Dirk,Teun,Luuk,Bas,Milan,Quinten,Jorrit,Sander,Kees','de Jong,Jansen,de Vries,van den Berg,Bakker,van Dijk,Visser,Smit,Meijer,de Boer,Mulder,de Groot,Bos,Vos,Peters,Hendriks,van Leeuwen,Dekker,Brouwer,de Wit,Dijkstra,Smits,de Graaf,van der Meer,Kok,Jacobs,Vermeulen,van Vliet,Schouten,Kuipers'],
  TUR:['Mehmet,Emre,Burak,Ahmet,Mustafa,Yusuf,Kerem,Can,Hakan,Onur,Serkan,Umut,Cenk,Arda,Ozan,Halil,Oğuz,Barış,Efe,Volkan,Selim,Kaan,Mert,Tolga,Enes','Yılmaz,Kaya,Demir,Şahin,Çelik,Yıldız,Yıldırım,Öztürk,Aydın,Özdemir,Arslan,Doğan,Kılıç,Aslan,Çetin,Kara,Koç,Kurt,Özkan,Şimşek,Polat,Korkmaz,Erdoğan,Güneş,Aksoy,Bulut,Taş,Acar,Tekin,Uçar'],
  GRE:['Giorgos,Dimitris,Kostas,Nikos,Vasilis,Christos,Panagiotis,Thanasis,Alexandros,Stefanos,Petros,Manolis,Andreas,Sotiris,Tasos,Marios,Lefteris,Michalis,Ilias,Fotis','Papadopoulos,Georgiou,Dimitriou,Nikolaidis,Pappas,Vasileiou,Karagiannis,Ioannou,Makris,Oikonomou,Konstantinou,Alexiou,Christou,Antoniou,Angelopoulos,Katsaros,Samaras,Kyriakou,Lazaridis,Michailidis,Petridis,Stavrou,Theodorou,Triantafyllou,Zervas'],
  DEN:['Mikkel,Rasmus,Kasper,Mathias,Frederik,Emil,Magnus,Oliver,Jonas,Christian,Andreas,Anders,Nikolaj,Tobias,Simon,Jeppe,Victor,Lasse,Gustav,Mads','Jensen,Nielsen,Hansen,Pedersen,Andersen,Christensen,Larsen,Sørensen,Rasmussen,Jørgensen,Petersen,Madsen,Kristensen,Olsen,Thomsen,Christiansen,Poulsen,Johansen,Møller,Mortensen,Knudsen,Lund,Holm,Bach,Winther']};
NOM_PAIS.SCO=[NOM_PAIS.ENG[0]+',Callum,Euan,Fraser,Angus,Rory','McDonald,Campbell,Stewart,Robertson,Murray,Ferguson,McKenzie,Cameron,Fraser,Hamilton,Graham,McLean,Kerr,Duncan,Hunter,Paterson,Gordon,Sinclair,Boyd,Craig,McGregor,Burns,Wallace,Douglas,Munro,Ross,Forbes,Crawford,Muir,Baird'];
NOM_PAIS.AUT=NOM_PAIS.GER;NOM_PAIS.POR=[NOM_PT.join(),APE_PT.join()];
NOM_PAIS.SUI=[NOM_PAIS.GER[0]+','+NOM_PAIS.FRA[0],NOM_PAIS.GER[1]+','+NOM_PAIS.FRA[1]];NOM_PAIS.BEL=[NOM_PAIS.NED[0]+','+NOM_PAIS.FRA[0],NOM_PAIS.NED[1]+','+NOM_PAIS.FRA[1]];
for(const k in NOM_PAIS)NOM_PAIS[k]=NOM_PAIS[k].map(x=>x.split(','));
// cuánto pesa cada puesto del plantel""")
rep("br=!!t&&t.p==='BRA',k=tid+'|'+year+(br?'b':'');","br=!!t&&t.p==='BRA',eu=t&&NOM_PAIS[t.p],k=tid+'|'+year+(br?'b':eu?t.p:'');")
rep("const N=br?NOM_PT:NOM_ES,A=br?APE_PT:APE_ES,usados","const N=eu?eu[0]:br?NOM_PT:NOM_ES,A=eu?eu[1]:br?APE_PT:APE_ES,usados")
open(f,'w').write(s)
