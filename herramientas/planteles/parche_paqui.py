# Las pantallas de los paquetes (mipaqui.js, mipaqui.css): elegir mundo, ver uno de afuera y el creador. Va después de parche_creador.py. python3 parche_paqui.py [index]
import sys,os
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read();D=os.path.dirname(os.path.abspath(__file__))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("function vBienvenida(){",open(D+'mipaqui.js').read()+"function vBienvenida(){")
rep("  if(ui.cr)return vCrear();","  if(ui.pk)return vPk();\n  if(ui.cr)return vCrear();")
rep("  if(/^rn[A-Z]/.test(a)){rnAct","  if(/^pk[A-Z]/.test(a)){pkAct(a,v,id);render();return;}\n  if(/^rn[A-Z]/.test(a)){rnAct")
rep("/* contratos y cláusulas */",open(D+'mipaqui.css').read()+"/* contratos y cláusulas */")
# el flujo: modo, con qué mundo, país
rep("if(enBienvenida()&&(ui.modoOk||ui.cambiaPack)){setTimeout(bvPreguntar);return vBienvenida();}","if(enBienvenida()&&(ui.modoOk||ui.cambiaPack)){pkEntra();return vPk();}")
rep("case'cambiarPack':ui.cambiaPack=true;","case'cambiarPack':if(S.miPais||S.mc)ui.mcModo=ui.mjModo=false;else S.sinElegir=true;ui.cambiaPack=true;ui.pk=null;")
rep("case'bvModo':ui.modoOk=false;ui.nm=true;ui.bv=null;break;","case'bvModo':ui.pk=null;ui.bv=null;if(ui.cambiaPack&&!S.sinElegir){ui.cambiaPack=false;break;}ui.cambiaPack=false;ui.modoOk=false;ui.nm=true;break;")
rep('data-act="packArchivo">Cargar paquete desde archivo</button>','data-act="pkAbre">Importar o crear uno</button>')
open(f,'w').write(s);print('pantallas de paquetes ok')
