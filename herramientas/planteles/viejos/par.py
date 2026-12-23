from common import *
liga_years = {
'Olimpia':[1912,1914,1916,1925,1927,1928,1929,1931,1936,1937,1938,1947,1948,1956,1957,1958,1959,1960,1962,1965,1968,1971,1975,1978,1979,1980,1981,1982,1983,1985,1988,1989,1993,1995,1997,1998,1999,2000,2011,2015,2018,2018,2019,2019,2020,2022,2024,2026,2026],
'Cerro Porteño':[1913,1915,1918,1919,1935,1939,1940,1941,1944,1950,1954,1961,1963,1966,1970,1972,1973,1974,1977,1987,1990,1992,1994,1996,2001,2004,2005,2009,2012,2013,2015,2017,2020,2021,2025],
'Libertad':[1910,1917,1920,1930,1943,1945,1955,1976,2002,2003,2006,2007,2008,2008,2010,2012,2014,2014,2016,2017,2021,2022,2023,2023,2024,2025],
'Guaraní':[1906,1907,1921,1923,1949,1964,1967,1969,1984,2010,2016],
'Nacional':[1909,1911,1924,1926,1942,1946,2009,2011,2013],
'Sol de América':[1986,1991],'Sportivo Luqueño':[1951,1953],'Presidente Hayes':[1952]}
liga=sorted([[y,c] for c,ys in liga_years.items() for y in ys],key=lambda a:a[0])
copa=[[2018,'Guaraní'],[2019,'Libertad'],[2021,'Olimpia'],[2022,'Sportivo Ameliano'],[2023,'Libertad'],[2024,'Libertad'],[2025,'General Caballero JLM'],[2026,'Sol de América']]
clubes={
't121':C('Club Olimpia','Decano','Asunción','Osvaldo Domínguez Dibb',25820,1902,liga=49,copa=1,lib=3,rec=2,inter=1,ult=2026),
't122':C('Club Cerro Porteño','El Ciclón de Barrio Obrero','Asunción','General Pablo Rojas',45000,1912,liga=35,ult=2025),
't123':C('Club Libertad','Gumarelo','Asunción','La Huerta',15000,1905,liga=26,segunda=1,copa=3,ult=2025),
't124':C('Club Guaraní','El Cacique','Asunción','Rogelio Silvino Livieres',8000,1903,liga=11,copa=1,ult=2016),
't125':C('Club Nacional','La Academia','Asunción','Arsenio Erico',7500,1904,liga=9,segunda=3,ult=2013),
't126':C('Club Sportivo Luqueño','Auriazul','Luque','Feliciano Cáceres',26974,1921,liga=2,segunda=4,ult=1953),
't127':C('Club Sportivo Trinidense','El Triki','Asunción','Martín Torres',3000,1935,segunda=2),
't128':C('Club Sportivo 2 de Mayo','El Gallo Norteño','Pedro Juan Caballero','Río Parapití',25000,1935,segunda=1),
't129':C('Club Sportivo Ameliano','La V Azulada','Villeta','La Fortaleza del Pikysyry',7500,1936,copa=1),
't130':C('Club General Caballero (Juan León Mallorquín)','El General del Este','Doctor Juan León Mallorquín',"Ka'arendy",10500,1962,segunda=1,copa=1),
't131':C('Recoleta Football Club','El Canario','Asunción','Roque Battilana',6000,1931,segunda=2),
't132':C('Club Rubio Ñu','Albiverdes','Asunción','La Arboleda',8000,1913,segunda=8),
}
def e(p): return commons(p)
nuevos=[
N('San Lorenzo',1,53,'#0000ff','#ffffff',e('3/3d/Escudo_Sportivo_San_Lorenzo.png'),C('Club Sportivo San Lorenzo','El Rayadito','San Lorenzo','Gunther Vogel',6200,1930,segunda=7)),
N('Deportivo Santaní',2,50,'#000000','#ffffff',e('f/f8/Logo-cdsantani.png'),C('Club Deportivo Santaní','Santa','San Estanislao','Juan José Vázquez',5800,2009,segunda=1)),
N('12 de Junio',2,49,'#000080','#ffd700',e('4/48/Club12DeJunioVHx.jpg'),C('Club 12 de Junio de Villa Hayes','El Auriazul','Villa Hayes','Facundo de León Fossati',5000,1936)),
N('Paraguarí AC',2,47,'#ff0000','#ffffff',e('7/73/Paraguar%C3%AD_AC.png'),C('Paraguarí Atlético Club','Los Toreros','Paraguarí','General Bruguez',2000,2025)),
N('Sol de América',2,51,'#0038a2','#ffffff',e('d/d9/Escudo_de_sol_de_am%C3%A9rica.png'),C('Club Sol de América','El Danzarín','Villa Elisa','Luis Alfonso Giagni',11000,1909,liga=2,segunda=4,copa=1,ult=1991)),
N('Independiente CG',2,46,'#ffffff','#0000ff',e('e/e5/IndeCampoGrande.jpg'),C('Independiente Foot-Ball Club','La Máquina Azul','Asunción','Ricardo Gregor',4000,1925,segunda=1)),
N('Sportivo Carapeguá',2,46,'#ff0000','#ffffff','https://upload.wikimedia.org/wikipedia/en/5/55/Club_Sportivo_Carapegu%C3%A1_logo.png',C('Club Sportivo Carapeguá','El Potro','Carapeguá','Municipal de Carapeguá',10000,2010)),
N('Resistencia',2,46,'#77bbff','#ffffff',e('1/11/Logo_de_Resistencia_2022_PNG_HD.png'),C('Resistencia Sport Club','Triángulo Rojo','Asunción','Tomás Beggan Correa',3500,1917,segunda=4)),
N('Benjamín Aceval',2,45,'#ff0000','#0033cc',None,C('Club Dr. Benjamín Aceval','Decano Chaqueño','Villa Hayes','Isidro Roussillón',5000,1918)),
N('Deportivo Capiatá',2,45,'#ffff00','#0000ff',None,C('Club Deportivo Capiatá','Los Auriazules','Capiatá','Lic. Erico Galeano Segovia',15000,2008)),
N('Atlético Tembetary',2,45,'#ff0000','#008000',e('2/2d/Atl%C3%A9tico_Tembetary.png'),C('Club Atlético Tembetary','El Rojiverde','Villa Elisa','Complejo Tembetary',500,1912,segunda=5)),
N('Fernando de la Mora',2,44,'#e00000','#ffffff',e('9/9e/Club_Fernando_de_la_Mora.png'),C('Club Fernando de la Mora','El Matador','Asunción','Emiliano Ghezzi',6000,1925,segunda=1)),
N('3 de Noviembre',2,43,'#ffffff','#0000cd',None,C('Club 3 de Noviembre','El Trico','Asunción','Dr. Rubén Ramírez',1500,1959)),
N('Guaireña',2,43,'#75aadb','#ffffff','https://upload.wikimedia.org/wikipedia/en/6/60/Guaire%C3%B1a_F.C._logo.png',C('Guaireña Fútbol Club','El Albiceleste','Villarrica','Parque del Guairá',12000,2016,segunda=1)),
N('Tacuary',2,43,'#ffffff','#000000',e('e/e0/Tacuary_-_FBC_-_1923.png'),C('Tacuary Football Club','El Buque','Asunción','Toribio Vargas',3000,1923,segunda=1)),
N('Encarnación FC',2,43,'#0000e8','#ffffff','https://upload.wikimedia.org/wikipedia/en/3/3c/Encarnaci%C3%B3n_F.C._logo.png',C('Encarnación Fútbol Club','El Rayo Sureño','Encarnación','Villa Alegre',16000,2023)),
]
comp=[
dict(nombre='Primera División',tipo='liga',division=1,equipos=12,formato='Dos campeonatos cortos independientes en 2026, Apertura y Clausura, cada uno todos contra todos a dos ruedas (22 fechas). Cada torneo corona su propio campeón por puntos, sin playoffs ni final anual. Empate en el primer puesto: puntos y diferencia de gol entre sí, diferencia de gol general, goles a favor y partido extra en cancha neutral. Olimpia ganó los dos.',ascensos='Suben 2: campeón y subcampeón de la División Intermedia.',descensos='Bajan 2: los dos peores promedios (puntos por partido de 2024, 2025 y 2026).',cupos='Libertadores 2027 (4): campeones de Apertura y Clausura, el mejor de la tabla acumulada restante (tercero si hay bicampeón) y el campeón de la Copa Paraguay (fase 1). Sudamericana 2027 (4): los siguientes cuatro de la acumulada.',campeon_2026='Olimpia (Apertura y Clausura)',fuente=W('Torneo Clausura 2026 (Paraguay)')),
dict(nombre='División Intermedia',tipo='liga',division=2,equipos=16,formato='Torneo largo único, todos contra todos a dos ruedas (30 fechas). Campeón el que suma más puntos; si dos empatan en la punta juegan un partido extra.',ascensos='Suben 2: los dos primeros.',descensos='Bajan 3 por tabla de promedios, a la Primera B Metropolitana o a la Primera B Nacional.',cupos='Sin cupos internacionales por liga.',campeon_2026='Deportivo Santaní',fuente=W('División Intermedia 2026')),
dict(nombre='Copa Paraguay',tipo='copa',equipos=74,formato='Eliminación directa con 74 equipos en la fase nacional: 12 de Primera, 16 de Intermedia, 17 de Primera B, 12 de Primera C y 17 del Interior (UFI). En la fase 1 juegan entre sí B, C y UFI; en la fase 2 entran los de Intermedia; en la fase 3 (16avos) entran los de Primera. Sigue hasta la final, con partido por el tercer puesto.',ascensos=None,descensos=None,cupos='Campeón: Libertadores (fase 1) y Supercopa. Si ya está clasificado o es de Intermedia sin ascender, el cupo pasa al siguiente (en 2026 lo tomó Recoleta, subcampeón).',campeon_2026='Sol de América',fuente=W('Copa Paraguay 2026')),
dict(nombre='Supercopa Paraguay',tipo='supercopa',equipos=2,formato='Partido único en cancha neutral entre el campeón de liga con más puntos en la tabla acumulada y el campeón de la Copa Paraguay; si empatan, penales. La edición 2026 (Olimpia vs Sol de América) se juega en enero de 2027.',ascensos=None,descensos=None,cupos=None,campeon_2026=None,fuente=W('Supercopa de Paraguay')),
]
m1=['t121','t122','t123','t124','t125','t126','t127','t128','t129','t131','t132','San Lorenzo']
m2=['t130']+[c['n'] for c in nuevos if c['division']==2]
fuentes=[W(x) for x in ['Torneo Clausura 2026 (Paraguay)','División Intermedia 2026','Copa Paraguay 2026','Copa Paraguay','Supercopa de Paraguay','Supercopa Paraguay 2026','Primera División de Paraguay','División Intermedia (Paraguay)']]+[W(x) for x in ['Club Olimpia','Club Cerro Porteño','Club Libertad','Club Guaraní','Club Nacional (Paraguay)','Club Sportivo Luqueño','Club Sportivo Trinidense','Club Sportivo 2 de Mayo','Club Sportivo Ameliano','Recoleta Football Club','Club Rubio Ñu','Club Sportivo San Lorenzo']]
data=dict(competiciones=comp,miembros_2026={'1':m1,'2':m2},
cambios=['General Caballero JLM (t130) figura en primera pero jugó la Intermedia 2026; ascendió como subcampeón y vuelve a primera en 2027.',
'Falta Sportivo San Lorenzo, que jugó la primera 2026 (descendió por promedios junto con Rubio Ñu).',
'El juego no tiene la División Intermedia (16 clubes).',
'Para 2027: bajan Rubio Ñu y San Lorenzo; suben Deportivo Santaní y General Caballero JLM.'],
clubes=clubes,clubes_nuevos=nuevos,campeones={'liga':liga,'copa':copa},fuentes=fuentes,
dudas=['Títulos de liga de Nacional: la tabla de la liga lista 9 (se usó ese valor); la ficha del club dice 13.',
'Los torneos Apertura y Clausura cuentan como un título cada uno, por eso hay años repetidos en campeones.',
'Capacidades: se usó la ficha del club o la tabla de temporada; en Olimpia (22.000 vs 25.820) y Guaraní (8.000 vs 5.380) las fuentes difieren. Varios clubes juegan de local en otro estadio por obras.',
'Segunda de Cerro Porteño, Olimpia y Guaraní puesta en 0 según la tabla de campeones de Intermedia.',
'Niveles (lv) estimados a partir de la tabla 2026. Colores tomados del uniforme en la ficha; en algunos son aproximados (12 de Junio, Guaireña).',
'Copa Paraguay: el artículo no aclara cómo se arman las llaves impares de la fase 1.'])
save('PAR',data)
