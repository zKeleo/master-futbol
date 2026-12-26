# arma mundo-completo.json: el Mundo ya unido (lo une el pqUnir del propio juego) + "extra" con lo que hoy vive dentro del juego
import json
r=json.load(open('crudo.json'));pk,X=r['pk'],r['X'];F='foto/juego/';P='foto/paquetes/'
ids={}
for t in pk['equipos']:ids.setdefault((t['p'],t['n']),[]).append(t['id'])
dup=[k for k,v in ids.items() if len(v)>1];print('nombre+pais repetidos',dup)
def parte(k):return k[:3],k[3:]
kit={};ksin={}
for k,v in X['KIT_T']:
    p=parte(k)
    if p in ids:
        for i in ids[p]:kit[i]=v
    else:ksin['|'.join(p)]=v
col={};csin={}
for k,v in X['COLR'].items():
    p=parte(k)
    if p in ids:
        for i in ids[p]:col[i]=v
    else:csin['|'.join(p)]=v
print('kit',len(kit),'sin club',list(ksin)[:20],'COLR',len(col),list(csin))
sinkit=[(t['p'],t['n']) for t in pk['equipos'] if t['id'] not in kit];print('clubes sin camiseta',len(sinkit),sinkit)
# clasicos del juego base: ¿estan en el paquete?
cl={frozenset(c[:2]):c[2] for c in pk['clasicos']};falta=[]
for p,a,b,n in X['CLASICOS0']:
    A,B=ids.get((p,a)),ids.get((p,b))
    if not A or not B or cl.get(frozenset((A[0],B[0])))!=n:falta.append([p,a,b,n])
print('clasicos base que no estan igual en el paquete',falta)
# escudos corregidos: [largo de la imagen vieja, imagen nueva]; la nueva tiene que ser la del paquete
esc={};dist=0;cid={t['id']:t for t in pk['equipos']}
for a in ['sudamerica','europa','norteamerica','asia','africa']:
    for k,(n,img) in json.load(open(P+f'escudos-{a}.json')).items():
        p,nm=k.split('|',1);I=ids.get((p,nm))
        if I and cid[I[0]].get('escudo')==img:esc[I[0]]=n
        else:dist+=1;esc[k]=[n,img]
print('escudos corregidos',len(esc),'que no coinciden con el paquete',dist)
base=X['PACK_BASE'];bi=[t for t in base['equipos'] if (t['p'],t['n']) not in ids];print('PACK_BASE equipos',len(base['equipos']),'fuera del Mundo',[(t['p'],t['n']) for t in bi],'mismo id',sum(cid.get(t['id'],{}).get('n')==t['n'] for t in base['equipos']))
txt=lambda f:open(F+f,encoding='utf8').read()
lista=json.load(open(P+'paquetes.json'))
N={
 'camisetas':('Estilo y colores de la camiseta titular por id de club: [estilo, color a, color b, color c, mangas, pantalon, medias]','KIT_T, lo lee kitT()'),
 'camisetas_sin_club':('Camisetas de KIT_T cuyo club no esta en el paquete, por "pais|nombre"','KIT_T'),
 'colores_conocidos':('Colores por id de club para los que venian sin color en el paquete viejo','COLR, lo lee colores() solo si el club no trae c1'),
 'colores_conocidos_sin_club':('Lo mismo, de clubes que no estan en el paquete','COLR'),
 'rayados':('Clubes dibujados a rayas si no tienen camiseta','FRANJAS, lo lee kitT()'),
 'promedios_previos':('Puntos y partidos de 2025 y 2026 por liga, año e id de club, para el descenso por promedio','PREVIAS, lo lee promedios(); solo si el nombre del paquete dice Sudam o Mundo'),
 'puestos_uruguay':('Puesto revisado, de a 8 letras: 6 del hash de "nombre|año" y 2 del puesto','PU_URU, lo lee puCorrige()'),
 'puestos_a_mano':('Puestos corregidos a mano: nombre, año, puesto del paquete, puesto nuevo, linea','PU_COR, lo lee puCorrige()'),
 'entregas_partidas_viejas':('Textos enteros de los archivos sueltos que completan partidas ya empezadas','datosPone() lee datos26*.txt y puPone() lee puestos.txt'),
 'escudos_corregidos':('Largo que tenia la imagen vieja del escudo, por id; la imagen nueva es la del paquete','archivos escudos-*.json, los lee escArregla()'),
 'selecciones':('Colores, camisetas y confederacion de cada pais, anfitriones, cupos y nombres de las copas de selecciones','SEL_COL, SEL_KIT, SEL_RAYAS, SEL_CONF, SL_NV (nivel), CI_ANF, CI_CUPO, CI_CC; los usan slNv0(), slTeam(), sCam(), ciNueva() y ciArma()'),
 'nombres_titulos':('Nombre de cada titulo en la vitrina del club','NOM_TIT, lo lee vitrinaClub()'),
 'colores_copas':('Color de cada copa internacional en la tabla','CU_COL, lo lee zonas()'),
 'paises':('Tablas por pais: talento de juveniles, confederacion de clubes, nombre de la nacion, nombres y apellidos para inventar jugadores, barrios de la cantera','TALENTO juvenil(); CONT_CLUB contClub(); NACION; NOM_PAIS nombreNuevo(); CAN_L canNace()'),
 'paquete_incluido_viejo':('El paquete chico que trae el juego adentro (PACK_BASE)','packPorDefecto(): packInventado(), normalizar(), pantalla de crear torneos'),
 'lista':('La lista de paquetes con sus muros de colores','paquetes.json, la lee bvPreguntar()')}
E={'leeme':{'que_es':'Datos que hoy viven dentro del juego o en archivos sueltos y que el formato de paquete v1 no sabe leer. El juego ignora esta clave.','sacado_de':'master-futbol 6e8f822 (v65) y master-futbol-paquetes 48dfa89','claves':{k:{'que':a,'hoy_en_el_juego':b} for k,(a,b) in N.items()}},
 'camisetas':kit,'camisetas_sin_club':ksin,'colores_conocidos':col,'colores_conocidos_sin_club':csin,'rayados':X['FRANJAS'],'promedios_previos':X['PREVIAS'],'puestos_uruguay':X['PU_URU'],'puestos_a_mano':X['PU_COR'],
 'entregas_partidas_viejas':{f:txt(f) for f in ['datos26.txt','datos26b.txt','datos26c.txt','puestos.txt']},'escudos_corregidos':esc,
 'selecciones':{k:X[k] for k in ['SEL_COL','SEL_KIT','SEL_RAYAS','SEL_CONF','CI_ANF','CI_CUPO','CI_CC']},'nombres_titulos':X['NOM_TIT'],'colores_copas':X['CU_COL'],
 'paises':{k:X[k] for k in ['TALENTO','CONT_CLUB','NACION','NOM_PAIS','CAN_L']},'paquete_incluido_viejo':base,'lista':lista}
E['selecciones']['SL_NV']=X['SL_NV']
assert set(N)==set(E)-{'leeme'}
pk={k:v for k,v in pk.items()};pk['extra']=E
o=json.dumps(pk,ensure_ascii=False,separators=(',',':'));open('mundo-completo.json','w',encoding='utf8').write(o)
print('MB',round(len(o.encode())/1e6,2),'extra MB',round(len(json.dumps(E,ensure_ascii=False,separators=(',',':')).encode())/1e6,2),'jugadores',sum(len(t.get('pl',[])) for t in pk['equipos']),'con plantel',sum(bool(t.get('pl')) for t in pk['equipos']),'escudos',sum(t.get('escudo','').startswith('data:image') for t in pk['equipos']))
import re;links=set(re.findall(r'https?://[^"\\ ]{0,60}',o));print('links',links)
