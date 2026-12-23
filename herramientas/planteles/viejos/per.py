from common import *
def com(n): return commons(n)
def en(p): return 'https://upload.wikimedia.org/wikipedia/en/'+p
comp=[
{"nombre":"Liga 1","tipo":"liga","division":1,"equipos":18,"formato":"Dos torneos, Apertura y Clausura, cada uno a una rueda (17 fechas; 34 en total, ida y vuelta entre ambos). Si un mismo club gana los dos es campeón directo; si no, juegan playoffs los ganadores de cada torneo y los dos mejores de la tabla acumulada (semifinales y final), y un ganador de torneo que además esté entre los dos primeros del acumulado pasa directo a la final (si los dos lo están, se juega solo la final). Desempate por diferencia de gol, goles a favor, fair play y sorteo.","ascensos":"Suben 2 desde Liga 2","descensos":"Los 2 últimos de la tabla acumulada (17.º y 18.º) a Liga 2","cupos":"Libertadores: 4 (Perú 1 el campeón; 2, 3 y 4 según definición entre los siguientes y el acumulado). Sudamericana: 4 siguientes del acumulado","campeon_2026":"Alianza Lima","fuente":W('Liga1 2026 (Perú)')},
{"nombre":"Liga 2","tipo":"liga","division":2,"equipos":18,"formato":"Fase regional con dos grupos de 9 a ida y vuelta (18 fechas). Los 6 mejores de cada grupo pasan a una fase final en tres grupos de 4, con puntos de bonificación; los 7.º-9.º juegan dos triangulares de descenso (el último de cada uno baja). Los tres ganadores de grupo y el mejor segundo juegan semifinales ida y vuelta; el ganador de la final es campeón y asciende, y el perdedor de la final juega un partido único contra el ganador del repechaje por el segundo ascenso.","ascensos":"2 a Liga 1","descensos":"2 a Liga 3","cupos":"Sin cupos internacionales","campeon_2026":"Universidad San Martín","fuente":W('Liga2 2026 (Perú)')},
{"nombre":"Copa de la Liga","tipo":"copa","equipos":34,"formato":"Primera edición en 2026 con los 18 de Liga 1 y 16 de Liga 2. Fase de grupos a una rueda: 4 grupos de 4 y 6 grupos de 3. A octavos pasan los dos primeros de los grupos de 4, los líderes de los grupos de 3 y los dos mejores segundos de estos. Eliminación a partido único salvo semifinales a ida y vuelta; final en sede neutral (Trujillo).","ascensos":None,"descensos":None,"cupos":"Sin cupo continental; el campeón suma 2 puntos en el acumulado 2027 y juega la Recopa","campeon_2026":"Sporting Cristal","fuente":W('Copa de la Liga 2026 (Perú)')},
{"nombre":"Supercopa","tipo":"supercopa","equipos":2,"formato":"No se disputó en 2026 (la última Supercopa Peruana fue en 2020). Desde 2027 se jugará la Recopa de la Liga entre el campeón de Liga 1 y el de la Copa de la Liga del año anterior (Alianza Lima vs Sporting Cristal).","ascensos":None,"descensos":None,"cupos":None,"campeon_2026":None,"fuente":W('Copas nacionales del fútbol peruano')},
]
cl={}
cl['t185']=C('Club Universitario de Deportes','La U','Lima','Monumental U Marathon',80093,1924,29,copa=1,ult=2025)
cl['t186']=C('Club Alianza Lima','Blanquiazules','Lima','Alejandro Villanueva',33938,1901,26,1,2,ult=2026)
cl['t187']=C('Club Sporting Cristal','La Máquina Celeste','Lima','Alberto Gallardo',11500,1955,20,0,2,ult=2020)
cl['t188']=C('Foot Ball Club Melgar','Dominó','Arequipa','Monumental de la UNSA',40307,1915,2,ult=2015)
cl['t189']=C('Club Cienciano','El Papá de América','Cusco','Inca Garcilaso de la Vega',45065,1901,0,1,sud=1,rec=1)
cl['t190']=C('Cusco Fútbol Club','Guerreros Dorados','Cusco','Inca Garcilaso de la Vega',45065,2009,0,1)
cl['t191']=C('Club Sport Huancayo','Rojo Matador','Huancayo','Huancayo',20000,2007)
cl['t192']=C('Asociación Deportiva Tarma','El Vendaval Celeste','Tarma','Unión Tarma',6000,1929)
cl['t193']=C('Club Deportivo Garcilaso','La G','Cusco','Inca Garcilaso de la Vega',45065,1957)
cl['t194']=C('Asociación Deportiva Club Alianza Atlético de Sullana','El Vendaval','Sullana','Campeones del 36',12000,1920,0,1)
cl['t195']=C('Club Atlético Grau','Los Albos','Piura','Miguel Grau',25000,1919,0,1,1)
cl['t196']=C('Club Sport Boys Association','La Misilera','Callao','Miguel Grau',17000,1927,6,3,ult=1984)
cl['t197']=C('Asociación Club Deportivo Juan Pablo II College','JuanPablinos','Chongoyape','Complejo Deportivo Juan Pablo II',3000,2015)
cl['t198']=C('Asociación Social, Deportiva y Cultural Comerciantes Unidos','Las Águilas Cutervinas','Cutervo','Juan Maldonado Gamarra',13000,2002,0,2)
cl['t199']=C('Club Deportivo Los Chankas CYC','Guerreros Chankas','Andahuaylas','Los Chankas',10000,1989)
cl['t200']=C('Club Cultural y Deportivo Universidad Técnica de Cajamarca','El Gavilán del Norte','Cajamarca','Héroes de San Ramón',10495,1964)
cl['t201']=C('Ayacucho Fútbol Club','Los Zorros','Ayacucho','Las Américas',7000,2008)
cl['t202']=C('Club Deportivo Moquegua','La Fuerza del Sur','Moquegua','25 de Noviembre',21073,2021)
nv=[
N('FC Cajamarca',1,57,'#1014c5','#ffef2f',com('f/fc/FC_Cajamarca.svg'),C('Fútbol Club Cajamarca','Azul y Oro','Cajamarca','Héroes de San Ramón',10495,2023,0,1)),
N('Universidad San Martín',2,51,'#ffffff','#0c1732',com('4/40/Club_USMP.png'),C('Club Deportivo Universidad de San Martín de Porres','Los Santos','Lima','Villa Deportiva USMP',1217,2004,3,1,ult=2010)),
N('Carlos A. Mannucci',2,51,'#1014c5','#ffffff',en('f/fb/Carlos_A._Mannucci.svg'),C('Club Social y Deportivo Carlos A. Mannucci','La Tricolor','Trujillo','Mansiche',25036,1959)),
N('ADA Jaén',2,50,'#004a2f','#fff700',com('c/cd/Logo_del_Club_ADA_Ja%C3%A9n_Sociedad_An%C3%B3nima.svg'),C('Asociación Deportiva Agropecuaria','Auriverdes','Jaén','Víctor Montoya Segura',9000,1953)),
N('Unión Comercio',2,49,'#ff0000','#ffffff',com('b/b8/Union_Comercio.svg'),C('Club Deportivo Unión Comercio','El Poderoso del Altomayo','Tarapoto','Carlos Vidaurre García',8000,2002)),
N('Deportivo Llacuabamba',2,49,'#ffffff','#28d3ff',en('c/c0/DeportivoLlacuabamba.png'),C('Club Social Cultural Deportivo Llacuabamba','Mineros','Huamachuco','Municipal de Huamachuco',8000,2011)),
N('Pirata FC',2,48,'#006f45','#000000',en('b/b7/PirataFCLogo.png'),C('Pirata Fútbol Club','Piratas del Norte','Chiclayo','Complejo Deportivo 9 de Octubre',None,2015)),
N('Unión Minas',2,48,'#ffe42b','#0052b5',com('d/db/Union_Minas_Centromin_Logo.png'),C('Club Deportivo Unión Minas Centromin Pasco','Rodillo Minero','Cerro de Pasco','Daniel Alcides Carrión',12000,1974)),
N('Universidad César Vallejo',2,47,'#ff5500','#001a4c',com('1/1b/Escudo_UCV.png'),C('Club Deportivo Universidad César Vallejo','Los Poetas','Trujillo','César Acuña Peralta',2000,1996,0,2,1)),
N('Sport Huancayo II',2,46,'#e00013','#edbe52',com('9/9c/Logo_del_club_Sport_Huancayo.png'),C('Club Sport Huancayo (reserva)',None,'Huancayo','Huancayo',20000,2007)),
N('Bentín Tacna Heroica',2,46,'#0038bb','#ffffff',com('6/64/Escudo_subido_ilson.png'),C('Club Deportivo Esther Grande de Bentín Tacna Heroica','Vendaval Azul','Tacna','Jorge Basadre',20000,2014)),
N('Santos de Nasca',2,46,'#0000ff','#ffffff',en('f/fe/Santos_de_Nasca_logo.png'),C('Club Social Santos Fútbol Club','La Máquina Azul','Nasca','Pedro Huamán Román',10000,1976)),
N('Comerciantes FC',2,45,'#00aa2b','#0c3eb4',com('a/ac/Comerciantes_FC_2025_logo.png'),C('Asociación Deportiva Comerciantes Fútbol Club','La Fuerza Emprendedora','Iquitos','Max Augustín',24576,2017)),
N('Alianza Universidad',2,45,'#0043bf','#ffffff',en('b/b8/Alianza_Universidad.png'),C('Club Social Deportivo y Cultural Alianza Universidad','La UDH','Huánuco','Heraclio Tapia',25000,1939,0,1)),
N('CNI',2,44,'#ffffff','#032da7',com('1/13/Escudo_CNI.png'),C('Colegio Nacional Iquitos Fútbol Club','Vendaval de la Selva','Iquitos','Max Augustín',24576,1996)),
N('Academia Cantolao',2,44,'#ffd900','#000000',en('7/70/Academia_Deportiva_Cantolao.gif'),C('Academia Deportiva Cantolao','El Delfín','Lima','Hugo Sotil',13773,1981,0,1)),
N('Binacional',2,43,'#33adff','#061cae',en('c/c5/Deportivo_Binacional.png'),C('Escuela Municipal Deportivo Binacional Fútbol Club','El Poderoso del Sur','Juliaca','Guillermo Briceño Rosamedina',18030,2010,1,ult=2019)),
]
T={'Universitario':[1929,1934,1939,1941,1945,1946,1949,1959,1960,1964,1966,1967,1969,1971,1974,1982,1985,1987,1990,1992,1993,1998,1999,2000,2009,2013,2023,2024,2025],
'Alianza Lima':[1918,1919,1927,1928,1931,1932,1933,1948,1952,1954,1955,1962,1963,1965,1975,1977,1978,1997,2001,2003,2004,2006,2017,2021,2022,2026],
'Sporting Cristal':[1956,1961,1968,1970,1972,1979,1980,1983,1988,1991,1994,1995,1996,2002,2005,2012,2014,2016,2018,2020],
'Sport Boys':[1935,1937,1942,1951,1958,1984],'Deportivo Municipal':[1938,1940,1943,1950],'Universidad San Martín':[2007,2008,2010],'Atlético Chalaco':[1930,1947],'Melgar':[1981,2015],'Mariscal Sucre':[1944,1953],'Lima Cricket':[1912,1914],'Sport Progreso':[1921,1926],'Unión Huaral':[1976,1989],'Sport José Gálvez':[1915,1916],'Jorge Chávez Nr. 1':[1913],'Juan Aurich':[2011],'Sport Juan Bielovucic':[1917],'Sport Inca':[1920],'Centro Iqueño':[1957],'Defensor Lima':[1973],'San Agustín':[1986],'Binacional':[2019]}
liga=sorted([[y,k] for k,v in T.items() for y in v])
copa=[[1928,'Alianza Lima'],[1928,'Hidroaviación'],[1932,'Hidroaviación'],[1970,'Universitario'],[1993,'Deportivo Municipal'],[2011,'José Gálvez'],[2014,'Alianza Lima'],[2015,'Universidad César Vallejo'],[2019,'Atlético Grau'],[2021,'Sporting Cristal'],[2026,'Sporting Cristal']]
m1=['t%d'%i for i in range(185,203) if i!=201]+['FC Cajamarca']
m2=['t201']+[c['n'] for c in nv if c['division']==2]
titles=['Liga1 2026 (Perú)','Liga2 2026 (Perú)','Copa de la Liga 2026 (Perú)','Copas nacionales del fútbol peruano','Primera División del Perú','Liga2 (Perú)','Segunda División del Perú','Club Alianza Lima','Club Universitario de Deportes','Club Sporting Cristal','Foot Ball Club Melgar','Club Cienciano']
save('PER',dict(competiciones=comp,miembros_2026={'1':m1,'2':m2},
cambios=['Ayacucho FC (t201) figura en primera pero jugó la Liga 2 2026 (descendió en 2025).',
'Falta FC Cajamarca, que jugó la Liga 1 2026 (descendió junto con UTC).',
'El juego no tiene la Liga 2 (18 inscritos, 17 la jugaron).',
'Alianza Lima campeón 2026; Sporting Cristal campeón de la nueva Copa de la Liga.',
'Para 2027: bajan FC Cajamarca y UTC; suben Universidad San Martín y Carlos A. Mannucci.'],
clubes=cl,clubes_nuevos=nv,campeones={'liga':liga,'copa':copa},fuentes=[W(t) for t in titles]+['https://en.wikipedia.org/wiki/Carlos_A._Mannucci'],
dudas=['Cupos Libertadores/Sudamericana: el detalle de Perú 2-4 depende de la definición del artículo; revisar antes de usarlo como regla fina.',
'Alianza Lima reclama el título de 1934 (serían 27); se usó el oficial, 26, con 1934 para Universitario.',
'FC San Marcos estaba inscrito en la Liga 2 pero se retiró en abril; no se incluyó.',
'Sport Huancayo II es un equipo de reserva (jugó la Liga 2); usa el escudo del primer equipo.',
'Capacidades: tabla de la temporada o ficha; difieren en Melgar (40.307 vs 60.060), FC Cajamarca (10.495 vs 18.000) y Atlético Grau (jugó en estadio alterno de 5.000; se puso Miguel Grau de Piura).',
'titulos.copa cuenta copas nacionales (incluye 1928, Torneo del Inca, Bicentenario y Copa de la Liga); no las supercopas. Hidroaviación 1928 figura como "Armada Nacional" en la fuente.',
'No se buscaron goleadores históricos (todos en null), tampoco los de los 6 más grandes.',
'Niveles (lv) estimados a partir de la tabla 2026. El artículo de Estudiantil CNI indica refundación como CNI Iquitos FC.',
'Segunda división: se usó el palmarés del artículo de Segunda División del Perú (Sport Boys 3, César Vallejo 2, Comerciantes Unidos 2).']))
