# Busca claves, correos y datos personales en los archivos y en TODO el historial. No muestra nunca el valor: solo tipo, archivo, commit y largo.
# python3 secretos.py REPO [REPO...]
import subprocess,sys,re,collections
PAT={'token de GitHub':r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}','clave de Google':r'AIza[0-9A-Za-z_-]{35}','clave de AWS':r'AKIA[0-9A-Z]{16}','clave privada':r'-----BEGIN [A-Z ]*PRIVATE KEY','clave tipo sk-':r'\bsk-[A-Za-z0-9_-]{20,}','token de Slack':r'xox[baprs]-[0-9A-Za-z-]{10,}','JWT':r'eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}','usuario:clave en dirección':r'https?://[^/\s:@"\']+:[^/\s:@"\']{4,}@','asignación sospechosa':r'(?i)\b(api[_-]?key|secret|passwd|password|client_secret|access_token|auth_token)\b["\']?\s*[:=]\s*["\'][^"\'\s]{8,}["\']','correo':r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}(?:\.[A-Za-z]{2,})*','teléfono UY':r'(?<!\d)(?:\+598[ -]?|0)9\d[ -]?\d{3}[ -]?\d{3}(?!\d)','ruta de una compu':r'(?:[A-Z]:\\\\?Users\\\\?|/Users/|/home/)(?!claude\b|user\b)[A-Za-z][\w.-]+'}
OK=re.compile(r'(?i)noreply|example\.|@anthropic\.com|git@github\.com|@(2x|media|keyframes|font-face)|@\d|\.(png|webp|js|css|svg)$')
C={k:re.compile(v) for k,v in PAT.items()}
def g(r,*a):return subprocess.run(['git','-C',r,*a],capture_output=True).stdout
mal=0
for r in sys.argv[1:]:
    print('==',r);
    aut=collections.Counter(re.sub(r'^(.).*(@.*)$',r'\1***\2',x) for x in g(r,'log','--all','--format=%ae%n%ce').decode().split());print(' correos de los commits (tapados):',dict(aut));nom=collections.Counter(g(r,'log','--all','--format=%an').decode().split('\n'));nom.pop('',None);print(' nombres de autor:',dict(nom),'| commits',sum(nom.values()))
    zonas=collections.Counter(x[-5:] for x in g(r,'log','--all','--format=%ad','--date=iso').decode().split('\n') if x);print(' husos horarios:',dict(zonas));print(' historial recortado:',g(r,'rev-parse','--is-shallow-repository').decode().strip());print(' remoto con clave:',bool(re.search(rb'https?://[^/\s]*:[^/\s]*@',g(r,'config','--get-regexp','remote.*url'))))
    objs=[l.split(' ',1) for l in g(r,'rev-list','--objects','--all').decode(errors='replace').split('\n') if ' ' in l and l.split(' ',1)[1]]
    vistos={};print(' archivos en el historial:',len(objs));act=set(g(r,'ls-files').decode().split('\n'));wf=[p for _,p in objs if '.github/' in p];print(' flujos de Actions:',sorted(set(wf)) or 'ninguno')
    raros=sorted({p for _,p in objs if re.search(r'(?i)(^|/)(\.env|.*\.pem|.*\.key|.*\.p12|.*\.jks|.*\.keystore|credentials.*|google-services\.json|\.npmrc|\.netrc|id_rsa.*)$',p)});print(' archivos delicados por nombre:',raros or 'ninguno')
    borr=sorted({p for _,p in objs if '.' in p and p not in act});print(' en el historial pero ya no publicados:',len(borr))
    pr=subprocess.Popen(['git','-C',r,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    H=collections.defaultdict(lambda:[0,set()]);meta=[]
    for sha,pth in objs:
        pr.stdin.write((sha+'\n').encode());pr.stdin.flush();h=pr.stdout.readline().split();
        if len(h)<3:continue
        d=pr.stdout.read(int(h[2]));pr.stdout.read(1)
        if h[1]!=b'blob':continue
        if re.search(r'(?i)\.(jpe?g|png|webp|heic)$',pth):
            if b'Exif\0\0' in d or b'eXIf' in d or b'EXIF' in d[:4000]:
                gps=b'GPS' in d[:20000] or b'\x88\x25' in d[:20000];meta.append((pth,gps))
        if b'\0' in d[:2000]:continue
        t=d.decode('utf-8','replace')
        for k,rx in C.items():
            for m in rx.finditer(t):
                v=m.group(0)
                if OK.search(v):continue
                H[(k,pth)][0]+=1;H[(k,pth)][1].add((len(v),re.sub(r'^.*@','***@',v) if k=='correo' else ''))
    pr.stdin.close();pr.wait()
    for (k,pth),(n,v) in sorted(H.items()):
        print('  ',k,'|',pth,'|','actual' if pth in act else 'solo historial','| veces',n,'|',sorted(v)[:4]);mal+=1
    print(' imágenes con metadatos:',len(meta),meta[:8])
print('RESULTADO',mal,'para mirar')
