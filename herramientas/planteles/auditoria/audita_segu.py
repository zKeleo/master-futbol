# AUDITORÍA para correr antes de cada publicación. Todo local, contra una copia; nada sale a internet. Un solo navegador a la vez.
#   python3 audita_segu.py [CARPETA]          corta (menos de 3 minutos). CARPETA = la del juego armado (index.html, sw.js y sus archivos)
#   python3 audita_segu.py [CARPETA] largo    larga (unos 20 minutos): todas las partidas dañadas, cortes de golpe, vuelta atrás, recorridos largos y claves en el historial
# Termina con código 0 si está todo bien y 1 si algo falla: sirve para frenar la publicación.
import os,sys,re,time,subprocess,asyncio,json
A=os.path.dirname(os.path.abspath(__file__));largo='largo' in sys.argv;car=os.path.abspath(next((x for x in sys.argv[1:] if x!='largo'),'/home/claude/master-futbol'))
os.environ['AUD_CORTO']='0' if largo else '1';sys.path.insert(0,A+'/pruebas');sys.dont_write_bytecode=True
import rob,ataque,sw as swp,entradas
di=rob.di;t0=time.time();H=open(car+'/index.html',encoding='utf-8').read();W=open(car+'/sw.js',encoding='utf-8').read()
CSP=re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">\n',H);HP=H.replace(CSP[0],'')if CSP else H # las pruebas agregan un gancho al código: van sin la política, que se revisa aparte
def politica():
    if not CSP:return
    import hashlib,base64
    x=[i for i,q in enumerate(re.findall(r'<script>(.*?)</script>',H,re.S)) if base64.b64encode(hashlib.sha256(q.encode()).digest()).decode() not in CSP[1]];di(not x,'la política (CSP) coincide con el código: si no, el juego no abre',f'scripts cambiados después: {x}' if x else '')
async def tal_cual():
    # el juego sin tocarle nada, como lo va a recibir la gente
    s=rob.sirve(car)
    async with rob.async_playwright() as p:
        b=await p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1','--no-proxy-server']);pg=await b.new_page(viewport={'width':844,'height':390});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:120]));pg.on('console',lambda m:e.append(m.text[:160]) if 'Content Security' in m.text else None)
        await pg.goto(f'http://127.0.0.1:{rob.PUERTO}/');await asyncio.sleep(3);n=await pg.evaluate("()=>document.querySelectorAll('#vista [data-act]').length");di(n>0 and not e,'el juego tal cual abre y sin quejas',(n,e[:3]));await b.close()
    s.shutdown();s.server_close()
def archivos():
    fa=[a for a in re.findall(r"'((?:\./)?[\w./-]+\.\w+)'",W[W.index('const ARCHIVOS'):W.index('];')]) if not os.path.exists(car+'/'+a)];di(not fa,'están todos los archivos que baja el sw',fa)
    v=re.search(r'const JUEGO_V=(\d+)',H),re.search(r"master-futbol-v(\d+)",W);di(v[0] and v[1] and v[0][1]==v[1][1],'el número de versión es el mismo en el juego y en el sw',[x and x[1] for x in v])
    mal=[]
    for i,x in enumerate([*re.findall(r'<script>([\s\S]*?)</script>',H),W]):
        r=subprocess.run(['node','--check','-'],input=x,capture_output=True,text=True)
        if r.returncode:mal.append((i,r.stderr[:160]))
    di(not mal,'el código se lee sin errores',mal)
    # lo que no tiene que aparecer nunca: atributos sin comillas o con comilla simple armados con datos, y código armado con texto
    raro=re.findall(r'''<[a-z]+[^<>`]{0,80}\s[a-z-]+=(?:'\$\{|\$\{).{0,40}''',H)+re.findall(r'''\son[a-z]+="[^"]*\$\{.{0,40}''',H)+re.findall(r'\b(?:new Function|eval)\(.{0,30}',H);di(not raro,'sin atributos sueltos ni código armado con texto',raro[:4])
    q=subprocess.run(['python3','-B',A+'/pruebas/secretos.py',*(['/home/claude/master-futbol','/home/claude/master-futbol-paquetes'] if largo else [])],capture_output=True,text=True).stdout if largo else ''
    if largo:
        q=[l for l in q.split('\n') if re.search(r'token|clave|asignación|JWT',l) and '|' in l and 'asia.json' not in l];di(not q,'sin claves en los archivos ni en el historial',q[:4])
    else:
        x=[f for f in os.listdir(car) if f.endswith(('.html','.js','.json','.md','.txt')) and re.search(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{40,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|\bsk-[A-Za-z0-9_-]{24,}',open(car+'/'+f,encoding='utf-8',errors='ignore').read())];di(not x,'sin claves en los archivos publicados',x)
def paso(f,*a):
    try:asyncio.run(f(*a))
    except SystemExit:raise
    except Exception as e:di(False,getattr(f,'__module__','')+' se cortó',repr(e)[:200])
def recorre():
    for m,sem in([(m,s) for s in(11,23,37) for m in('sim','mc','mj','nueva')] if largo else [('mc',11),('sim',11),('nueva',11)]):
        try:
            r=asyncio.run(entradas.corre(car,m,60 if largo else 9,sem,html=H));di(not r['hall'],f'recorrido {m} {sem}: ningún texto se vuelve código',f"{r['botones']} botones, {len(r['vistas'])} pantallas {list(r['hall'])[:5]}")
            if r['err']:print('     errores del juego en el camino:',r['err'][:4])
        except Exception as e:di(False,f'recorrido {m}',repr(e)[:200])
archivos();politica();paso(tal_cual);H=HP;paso(ataque.main,car,H,['codigo','lugar','red']+(['rompe'] if largo else []))
paso(rob.main,car,H,['danadas','guardar','pestanas']+(['otras','corte'] if largo else []));paso(swp.main,car,H,W);recorre()
mal=[n for ok,n in rob.R if not ok];print(f'\n{"TODO BIEN" if not mal else "NO PUBLICAR"}: {len(rob.R)-len(mal)} de {len(rob.R)} en {round(time.time()-t0)} s');[print('  falla:',n) for n in mal];sys.exit(1 if mal else 0)
