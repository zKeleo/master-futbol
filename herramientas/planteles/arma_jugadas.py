# arma jugadas.js (motor, dibujo, decisiones y pantalla) y jugadas.json (los guiones) en la raíz del juego
import json,re,sys
D='/home/claude/scripts/';O=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol')+'/'
r=lambda f:open(D+f).read()
j=r('mj_jugada.js');t=lambda a,b:j[j.index(a):j.index(b,j.index(a))]
campo=t('const R=n','const CAM=')+t('const pol=','/* --- los futbolistas')+t('/* --- los trazos','const boton=')
# la cancha con el alto que se pida (en tablet se ve más)
def ca(a,b,n=1):
    global campo
    assert campo.count(a)==n,(campo.count(a),a);campo=campo.replace(a,b)
campo=campo.replace("Object.assign(IC,{","Object.assign(IC,{picar:'<path d=\"M4 29C10 6 26 2 41 17\" stroke-width=\"3.800\" stroke-dasharray=\"6 6.500\"/><path d=\"M31 26V6H49V26\" stroke=\"#F2F4F8\" stroke-width=\"2.600\"/><path d=\"M37 6V24M43 6V24M31 12H49M31 18H49\" stroke=\"#F2F4F8\" stroke-opacity=\".35\" stroke-width=\"1.200\"/>',",1)
ca('function cancha(P){','function cancha(P,HM=390){');ca('height="520"','height="${HM+130}"');ca('fil=15','fil=21');ca('y>220','y>300')
# la cancha sigue más allá de la mitad, con la línea y el círculo del medio
ca('[k,FY+o,z],-55,FX+16)','[k,FY+o,z],-82,FX+16)');ca('[FX+o,k,z],-48,FY)','[FX+o,k,z],-48,FY)');ca('[[-55,-48],[FX,-48],[FX,FY],[-55,FY]]','[[-82,-48],[FX,-48],[FX,FY],[-82,FY]]');ca('i<10;i++)h+=','i<15;i++)h+=')
ca('L([-55,34],[0,34])','L([-82,34],[0,34])');ca('L([-55,-34],[0,-34])','L([-82,-34],[0,-34])}${L([-52.5,-34],[-52.5,34])}${cinta(P,arco(-52.5,0,9.15,0,360),LN)');
campo='/* la cancha, el arco y los trazos */\n(()=>{\n'+campo+'\nwindow.mjCampo={mira,cancha,red,palos,trazo,marca,amenaza,bez,IC,C3};\n})();\n'
cab='''/* Mi jugador: las jugadas (se baja solo al usar este modo). Lo arma herramientas/planteles/arma_jugadas.py; no editar a mano.
   Movimientos: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."
   Jugadas basadas en SkillCorner Open Data (github.com/SkillCorner/opendata). Licencia:
'''+open('/home/claude/mocap/jugadas/datos/LICENSE').read().replace('*/','')+'*/\n'
js=cab+campo+';\n'.join(r(f) for f in('mj_fig3d.js','mj_captura.js','mj_mueve.js','mj_volada.js','mj_2d.js','mj_guion.js','mj_lienzo.js','mj_decide.js'))+';\nconst mjCss='+json.dumps(r('mj_ui.css'))+';\n'+r('mj_ui.js')+'\n'+r('mj_penal.js')
open(O+'jugadas.js','w').write(js)
s=open('/home/claude/guion/guiones.json').read().strip();J=json.loads(s) if s[0]=='[' else [json.loads(l) for l in s.split('\n') if l.strip()]
n=lambda v:[n(x) for x in v] if isinstance(v,list) else {k:n(x) for k,x in v.items()} if isinstance(v,dict) else round(v,2) if isinstance(v,float) else v
o=[]
for g in J:
    if g['id']=='d16':continue
    g={k:v for k,v in g.items() if k!='nota'};g['act']=[{k:v for k,v in a.items() if k in('eq','arq','yo','r')} for a in g['act']];o.append(n(g))
open(O+'jugadas.json','w').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
print('jugadas.js',len(js)//1024,'KB, jugadas.json',len(o),'jugadas')
