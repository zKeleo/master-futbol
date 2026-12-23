from common import *
liga_years={
'Bolívar':[1950,1953,1956,1966,1968,1976,1978,1982,1983,1985,1987,1988,1991,1992,1994,1996,1997,2002,2004,2005,2006,2009,2011,2013,2014,2015,2017,2017,2019,2022,2024],
'The Strongest':[1952,1964,1974,1977,1986,1989,1993,2003,2003,2004,2011,2012,2012,2013,2016,2023],
'Wilstermann':[1957,1958,1959,1960,1967,1972,1973,1980,1981,2000,2006,2010,2016,2018,2019],
'Oriente Petrolero':[1971,1979,1990,2001,2010],'Always Ready':[1951,1957,2020,2025,2026],
'Blooming':[1984,1998,1999,2005,2009],'San José (Oruro, club histórico)':[1955,1995,2007,2018],'Aurora':[1963,2008],
'Municipal':[1961,1965],'Universitario de Sucre':[2008,2014],'Real Potosí':[2007],'Chaco Petrolero':[1970],'Litoral':[1954],
'Guabirá':[1975],'Universitario de La Paz':[1969],'Sport Boys':[2015],'Independiente Petrolero':[2021]}
liga=sorted([[y,c] for c,ys in liga_years.items() for y in ys],key=lambda a:a[0])
copa=[[1958,'The Strongest'],[1979,'Bolívar'],[2023,'Bolívar'],[2025,'Nacional Potosí'],[2026,'Always Ready']]
clubes={
't203':C('Club Bolívar','La Academia','La Paz','Hernando Siles',41143,1925,liga=31,copa=2,ult=2024),
't204':C('Club The Strongest','Tigre','La Paz','Hernando Siles',41143,1908,liga=16,copa=1,ult=2023),
't205':C('Club Deportivo Always Ready','La Banda Roja','El Alto','Municipal de El Alto',25000,1933,liga=5,copa=1,ult=2026),
't206':C('Club Social, Cultural y Deportivo Blooming','La Academia','Santa Cruz de la Sierra','Ramón Aguilera Costas',38700,1946,liga=5,segunda=1,ult=2009),
't207':C('Club Deportivo y Cultural Oriente Petrolero','Verdolaga','Santa Cruz de la Sierra','Ramón Aguilera Costas',38700,1955,liga=5,ult=2010),
't208':C('Club Deportivo Jorge Wilstermann','Aviador','Cochabamba','Félix Capriles',32000,1949,liga=15,ult=2019),
't209':C('Club Atlético Nacional Potosí','La Banda Roja','Potosí','Víctor Agustín Ugarte',32105,1942,copa=1),
't210':C('Club Deportivo Aurora','El Equipo del Pueblo','Cochabamba','Félix Capriles',32000,1935,liga=2,segunda=1,ult=2008),
't211':C('Club Independiente Petrolero','El Matador','Sucre','Olímpico Patria',32700,1932,liga=1,ult=2021),
't212':C('Club Deportivo y Cultural Real Tomayapo','Verdolaga','Tarija','IV Centenario',22000,1999),
't213':C('Gualberto Villarroel Club Deportivo San José',None,'Oruro','Jesús Bermúdez',33000,1968),
't214':C('Club Deportivo Socio Cultural Guabirá','Azucarero','Montero','Gilberto Parada',18000,1962,liga=1,segunda=4,ult=1975),
't215':C('Club Deportivo San Antonio del Trópico','El Santo','Entre Ríos','Dr. Carlos Villegas',17000,1962),
't216':C('Fútbol Club Universitario','La U de Vinto','Vinto','Municipal de Quillacollo',8000,2005,segunda=1),
't217':C('Club Deportivo Totora Real Oruro','El Rojo Carmesí','Oruro','Jesús Bermúdez',33000,1962),
't218':C('Club Academia del Balompié Boliviano','ABB','El Alto','Municipal de El Alto',25000,1985,segunda=1),
}
def S(n,lv,c1,c2,esc,d,div=2): return N(n,div,lv,c1,c2,esc,d)
def X(n,city): return C(n,None,city,None,None,None)
nuevos=[
S('Real Potosí',60,'#5f32a2','#ffffff',commons('0/04/Rphoto_2026-08-13_18-38-56.jpg'),C('Club BAMIN Real Potosí','El Lila','Potosí','Víctor Agustín Ugarte',32105,1988,liga=1,segunda=2,ult=2007),div=1),
S('San Juan FC',49,None,None,None,C('Integración del Norte San Juan Fútbol Club','El Santo','Warnes','Samuel Vaca Jiménez',18000,2019,segunda=1)),
S('Mineros Potosí',48,'#ffffff','#dd0000',None,C('Club Deportivo Mineros Potosí',None,'Potosí','Estadio Potosí',6000,2023)),
S('San Martín de Yacuiba',47,None,None,None,X('Deportivo San Martín','Yacuiba')),
S('Virginia',47,None,None,None,X('Virginia U.S.C.','Santa Cruz de la Sierra')),
S('Atlético Independiente',46,None,None,None,X('Atlético Independiente','Cochabamba')),
S('26 de Febrero',45,None,None,None,X('26 de Febrero','Colquiri')),
S('EM Huanuni',45,'#ffff00','#000060',None,C('Club Empresa Minera Huanuni','Los Estañeros','Huanuni','Manuel Flores',10000,2012)),
S('Deportivo Tigres',44,None,None,None,X('Deportivo Tigres F.C.','Cochabamba')),
S('Primero de Mayo',43,None,None,None,X('Primero de Mayo F.C.','Trinidad')),
S('Tiquipaya FC',43,None,None,None,X('Tiquipaya F.C.','Tiquipaya')),
S('Ciudad Nueva Santa Cruz',42,None,None,None,X('Ciudad Nueva Santa Cruz Academia F.C.','Warnes')),
S('FATIC',42,'#0000ff','#ffffff',commons('9/9d/Escudo_Deportivo_Fatic.png'),C('Club Deportivo FATIC','Auriazules','El Alto','Municipal de El Alto',25000,2000)),
]
comp=[
dict(nombre='División Profesional',tipo='liga',division=1,equipos=16,formato='Torneo único en 2026: 16 equipos, todos contra todos a ida y vuelta (30 fechas), un solo campeón. Desempate por puntos, victorias, diferencia de gol y goles a favor.',ascensos='Sube 1 directo: campeón de la Copa Simón Bolívar. El subcampeón juega la promoción contra el penúltimo (en 2026 ABB venció a Mineros Potosí 7-1 global).',descensos='Baja 1 directo: el último (GV San José). El penúltimo juega la promoción.',cupos='Libertadores 2027 (4): campeón, subcampeón, campeón de la Copa y el siguiente de la tabla; como Always Ready ganó liga y copa, los cupos corrieron (The Strongest fase 2, Real Potosí fase 1). Sudamericana 2027 (4): subcampeón de la Copa y los siguientes de la tabla.',campeon_2026='Always Ready',fuente=W('Primera División de Bolivia 2026')),
dict(nombre='Copa Simón Bolívar',tipo='liga',division=2,equipos=69,formato='Ascenso de formato copa, no es una liga estable: 69 clubes llegados de las nueve asociaciones departamentales. Tras una fase preliminar departamental, 24 juegan 6 grupos de 4 a ida y vuelta; pasan los dos primeros y los 4 mejores terceros a octavos, y desde ahí eliminación directa a ida y vuelta. En el juego se usan los 12 mejor ubicados.',ascensos='Campeón asciende directo; subcampeón juega la promoción.',descensos=None,cupos=None,campeon_2026='San Juan FC',fuente=W('Copa Simón Bolívar 2026 (Bolivia)')),
dict(nombre='Copa Bolivia',tipo='copa',equipos=16,formato='Los 16 de la División Profesional en 4 series de 4; cada uno juega 8 fechas contra equipos de otras series. Los dos primeros de cada serie van a cuartos; cuartos, semifinal y final a ida y vuelta. Always Ready venció a Real Potosí en la final (3-1 y 0-0).',ascensos=None,descensos=None,cupos='Campeón: Libertadores (Bolivia 3). Subcampeón: Sudamericana (Bolivia 1).',campeon_2026='Always Ready',fuente=W('Copa de la División Profesional 2026')),
]
m1=['t203','t204','t205','t206','t207','t209','t210','t211','t212','t213','t214','t215','t216','t217','t218','Real Potosí']
m2=[n['n'] for n in nuevos if n['division']==2]
cambios=[
'Wilstermann (t208) está en primera en el juego pero no jugó la División Profesional 2026 (descendido en 2025, a la asociación de Cochabamba). No aparece entre los 24 de grupos de la Copa Simón Bolívar, así que no queda en 1 ni en 2.',
'Falta Real Potosí en primera (campeón de la Copa Simón Bolívar 2025).',
'El juego no tiene segunda división: se agregan 12 clubes.',
'Always Ready campeón 2026 de liga y copa.',
'Para 2027: baja GV San José y sube San Juan FC.']
dudas=[
'Segunda: la Copa Simón Bolívar tiene 69 clubes. Los 12 elegidos son campeón, subcampeón, 2 semifinalistas, 4 cuartofinalistas y los 4 mejores eliminados en octavos según su fase de grupos (Primero de Mayo, Tiquipaya, Ciudad Nueva, FATIC). El orden dentro de cada instancia y sus niveles son estimados.',
'Si se quiere conservar a Wilstermann jugable, decidir si se lo pone en segunda a mano: según las fuentes no la jugó.',
'No hubo Supercopa de Bolivia en 2026 (el proyecto se canceló), por eso no figura como competición.',
'Faltan escudos de 11 de los 13 clubes nuevos (sin artículo o sin imagen en Wikipedia); solo hay de Real Potosí y FATIC. El de Real Potosí es un .jpg subido por un usuario: revisarlo.',
'Sin colores, fundación ni estadio para San Martín, Virginia, Atlético Independiente, 26 de Febrero, Tigres, Primero de Mayo, Tiquipaya y Ciudad Nueva. San Juan FC sin colores.',
'titulos.segunda solo incluye los que las fuentes leídas confirman; puede estar incompleto (p. ej. Aurora, Independiente, GV San José, Real Oruro, San Antonio).',
'Bolívar: 31 títulos según palmarés e infobox; la propia nota indica 28 o 30 según el criterio. La lista 1950-2024 sigue el criterio de 31.',
'Universitario de Vinto: la tabla 2026 dice Municipal de Quillacollo (8000); su ficha dice Hipólito Lazarte (2000).',
'Capacidades tomadas de las fichas de club; para Independiente y Tomayapo difieren de la tabla del torneo (30000 y 20000).',
'Goleadores históricos: todos null, no estaban en las fuentes leídas.']
src=['Primera División de Bolivia 2026','Copa de la División Profesional 2026','Copa Simón Bolívar 2026 (Bolivia)','Primera División de Bolivia','Club Bolívar','Club The Strongest','Club Always Ready','Club Blooming','Club Deportivo Oriente Petrolero','Club Deportivo Jorge Wilstermann','Club Atlético Nacional Potosí','Club Deportivo Aurora','Club Independiente Petrolero','Club Deportivo Real Tomayapo','GV San José','Club Deportivo Socio Cultural Guabirá','Club Deportivo San Antonio Bulo Bulo','Fútbol Club Universitario','Club Deportivo Totora Real Oruro','Club ABB','Club Real Potosí','Integración del Norte San Juan Fútbol Club','Club Deportivo Mineros Potosí','Club Empresa Minera Huanuni','Club Deportivo FATIC']
save('BOL',dict(competiciones=comp,miembros_2026={'1':m1,'2':m2},cambios=cambios,clubes=clubes,clubes_nuevos=nuevos,campeones={'liga':liga,'copa':copa},fuentes=[W(s) for s in src],dudas=dudas))
