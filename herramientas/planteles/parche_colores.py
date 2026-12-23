# Los colores de verdad de los clubes sudamericanos que no los tenían (antes salían inventados del nombre). Solo pinta: no toca la simulación.
P='/home/claude/master-futbol/index.html';s=open(P).read()
W,K='ffffff','1c1c1c';R,B,A,G,Y,C,O,V,M,N='d0102e','1f3f91','f2c230','0f7a3d','f2d21b','6cb6e4','ef6c1a','6a2c8f','7a1530','14224d'
T={
'URU':{'Juventud':(B,W),'Deportivo Maldonado':(G,R),'Colón':(R,B),'Atenas':(B,Y),'Uruguay Montevideo':(C,W),'Cerrito':(Y,G),'Huracán':(R,W),'Tacuarembó':(R,W),'La Luz':(C,W),'Oriental':(R,W),'Paysandú':(B,W)},
'ARG':{'Barracas Central':(R,W),'Gimnasia de Mendoza':(W,K),'Estudiantes de Río Cuarto':(C,W),'San Martín de San Juan':(G,K),'Chacarita Juniors':(R,K),'Almirante Brown':(Y,K),'Atlanta':(B,Y),'All Boys':(W,K),'Deportivo Morón':(R,W),'Gimnasia de Jujuy':(C,W),'Agropecuario':(G,R),'Patronato':(R,K),'Temperley':(C,W),'Nueva Chicago':(G,K),'Estudiantes de Caseros':(K,W),'Mitre':(Y,K),'Chaco For Ever':(K,W),'Atlético Rafaela':(C,W)},
'BRA':{'Novorizontino':(Y,K),'Cuiabá':(Y,G),'Atlético Goianiense':(R,K),'Criciúma':(Y,K),'CRB':(R,W),'Avaí':(B,W),'Vila Nova':(R,W),'Operário Ferroviário':(K,W),'Ponte Preta':(K,W),'Náutico':(R,W),'Botafogo-SP':(R,K),'Londrina':(C,W),'Athletic Club':(K,W),'São Bernardo':(Y,K)},
'PAR':{'Nacional':(W,B),'Sportivo Luqueño':(B,Y),'Sportivo Trinidense':(Y,B),'2 de Mayo':(B,W),'Sportivo Ameliano':(C,K),'General Caballero JLM':(R,W),'Recoleta':(Y,K),'Rubio Ñu':(G,W)},
'CHI':{"O'Higgins":(C,W),'Audax Italiano':(G,W),'Palestino':(W,G),'Huachipato':(B,K),'Everton':(B,Y),'Cobresal':(O,G),'Unión La Calera':(R,W),'Ñublense':(R,W),'Deportes La Serena':(M,W),'Deportes Limache':(R,K),'Universidad de Concepción':(Y,B),'Deportes Iquique':(C,W)},
'COL':{'Deportes Tolima':(M,Y),'Atlético Bucaramanga':(Y,G),'Once Caldas':(W,K),'Deportivo Pereira':(R,Y),'Águilas Doradas':(Y,K),'Fortaleza CEIF':(B,R),'Internacional de Bogotá':(K,W),'Envigado':(O,G),'Alianza FC':(Y,K),'Deportivo Pasto':(R,B),'Boyacá Chicó':(B,W),'Llaneros':(Y,K),'Unión Magdalena':(B,R)},
'ECU':{'Universidad Católica':(C,B),'Aucas':(Y,R),'Deportivo Cuenca':(R,K),'Orense':(G,Y),'El Nacional':(R,B),'Macará':(C,W),'Delfín':(Y,B),'Técnico Universitario':(W,R),'Mushuc Runa':(G,R),'Libertad':(O,K),'Manta':(C,W),'Vinotinto':(M,W)},
'PER':{'Cienciano':(R,W),'Cusco FC':(Y,K),'Sport Huancayo':(R,W),'ADT':(C,W),'Deportivo Garcilaso':(C,W),'Alianza Atlético':(W,B),'Atlético Grau':(W,R),'Sport Boys':('f07fb0',K),'Juan Pablo II':(Y,W),'Comerciantes Unidos':(C,Y),'Los Chankas':(R,W),'UTC':(Y,B),'Ayacucho FC':(O,K),'Deportivo Moquegua':(M,W)},
'BOL':{'Always Ready':(R,W),'Blooming':(C,W),'Oriente Petrolero':(G,W),'Wilstermann':(R,B),'Nacional Potosí':(R,W),'Aurora':(C,W),'Independiente Petrolero':(R,W),'Real Tomayapo':(G,W),'GV San José':(B,W),'Guabirá':(R,W),'San Antonio Bulo Bulo':(G,R),'Universitario de Vinto':(R,B),'Real Oruro':(B,W),'ABB':(B,W)},
'VEN':{'Carabobo':(M,W),'Universidad Central':(Y,B),'Academia Puerto Cabello':(B,W),'Monagas':(B,R),'Deportivo La Guaira':(O,K),'Metropolitanos':(V,W),'Zamora':(W,K),'Estudiantes de Mérida':(R,W),'Portuguesa':(R,K),'Anzoátegui':(Y,R),'Mineros de Guayana':(K,B),'Rayo Zuliano':(K,Y)}}
o='function colores(t){if(t.c1)return[t.c1,t.c2||t.c1];'
assert s.count(o)==1
tx=';'.join(p+':'+'|'.join(f'{n}:{a}:{b}' for n,(a,b) in d.items()) for p,d in T.items())
s=s.replace(o,'const COLR={};`'+tx+"`.split(';').forEach(l=>{const i=l.indexOf(':'),p=l.slice(0,i);l.slice(i+1).split('|').forEach(q=>{const[n,a,b]=q.split(':');COLR[p+n]=['#'+a,'#'+b];});});\n"+o+'const cr=COLR[t.p+t.n];if(cr)return cr.slice();')
open(P,'w').write(s);print('colores ok',sum(map(len,T.values())))
