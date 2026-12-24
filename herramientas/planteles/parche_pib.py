# Los pibes de la casa: la prueba, el debut y la decisión (mipibes.js y mipibes.css). Después de parche_sel.py y de parche_fig.py.
R='/home/claude/scripts/';F='/home/claude/master-futbol/index.html';s=open(F).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.index("/* ---------- Mi jugador ----------");s=s[:i]+open(R+'mipibes.js').read()+"\n"+s[i:]
rep("ui.pvf=null;slMira();","ui.pvf=null;slMira();pibMira();")
rep("mjConv:S.mj.sl&&vMjConv}[ui.tab]||null)","mjConv:S.mj.sl&&vMjConv}[ui.tab]||null)||S.mc&&!S.mj&&!pv&&!tiPant()&&({mcPrb:S.mc.prb&&vMcPrb,mcDec:S.mc.dec&&vMcDec}[ui.tab]||null)")
rep("    case'canSube':","""    case'prV':S.mc.prb.v=+v;break;
    case'prE':{const p=S.mc.prb,i=p.s.indexOf(p.v);if(i>=0)p.s.splice(i,1);else if(p.s.length<p.q)p.s.push(p.v);guardar();break;}
    case'prOk':prCierra();ui.tab='mcCan';ui.canT='juv';guardar();break;
    case'decOp':decElige(v);ui.tab='mcSem';guardar();break;
    case'canSube':""")
rep("case'pvIr':p.st='viv';","case'pvIr':if(pibDebuta(p,null))return true;p.st='viv';")
rep("case'pvNo':pvCon(()=>pvConfirma(p));return true;","case'pvNo':{const a0=p.on.slice();pvCon(()=>pvConfirma(p));pibDebuta(p,a0);return true;}")
rep("...ecAvisos());const p=mcPos(t);f.push(","...ecAvisos());if(m.prb)f.unshift('<div class=\"mc-f\"><span>Vinieron ocho pibes a probarse</span><button class=\"btn chico\" data-act=\"tab\" data-v=\"mcPrb\">Verlos</button></div>');const p=mcPos(t);f.push(")
# la barra de energía, también en Mi plantel y en Roles (enBar está en miconv.js)
rep('<span class="no">${esc(j[0])}</span><span class="r e">','<span class="no">${esc(j[0])}${mcMio(tid)&&!S.mj?enBar(mcEn(jk(j))):""}</span><span class="r e">')
rep('<em class="ro">${mcRol(i)[1]}</em>','<em class="ro">${mcRol(i)[1]}</em>${S.mj?"":enBar(mcEn(k))}')
rep("&&!M.sl&&!mcProx().length)jugarFecha();","&&!M.sl&&!mcProx().length)jugarFecha();volverALoMio();")
i=s.index("</style>");s=s[:i]+open(R+'mipibes.css').read()+s[i:]
open(F,'w').write(s);print('pibes ok')
