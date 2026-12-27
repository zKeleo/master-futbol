# La política de seguridad de la página (CSP): solo corre el código que ya venía en el juego. Aunque un texto malo llegara a la pantalla, no se ejecuta, y ninguna imagen se pide a otro sitio.
# Tiene que ser EL ÚLTIMO parche (después de parche_version.py): lleva la huella de cada <script>, y si después se cambia una letra el juego no abre. python3 parche_csp.py [index] [--prueba]
import sys,re,hashlib,base64
A=[x for x in sys.argv[1:] if x[0]!='-'];f=A[0] if A else '/home/claude/master-futbol/index.html';s=open(f,encoding='utf8',newline='').read()
s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n','',s)
# el único código que iba escrito adentro de una etiqueta: el escudo que no carga
o=''' onerror="this.parentNode.classList.remove('esc');this.remove()"'''
if o in s:
    assert s.count(o)==1;s=s.replace(o,' data-cae')
    m="document.addEventListener('visibilitychange',()=>{if(document.hidden&&S&&tg)";assert s.count(m)==1
    s=s.replace(m,"// un escudo que no carga: queda el de colores\ndocument.addEventListener('error',e=>{const t=e.target;if(t&&t.dataset&&'cae'in t.dataset&&t.parentNode){t.parentNode.classList.remove('esc');t.remove();}},true);\n"+m)
q=re.findall(r'<[a-zA-Z][^<>`$]*\son[a-z]+\s*=\s*["\'][^>]*>',s);assert not q,('quedó código en una etiqueta',q[:3])
H=["'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',s,re.S)];assert H and '\r' not in s
P="; ".join(["default-src 'none'","script-src 'self' "+' '.join(H)+(" 'unsafe-eval'" if '--prueba' in sys.argv else ''),"worker-src 'self' blob:","style-src 'self' 'unsafe-inline'","img-src 'self' data: blob:","font-src 'self'","media-src 'self' data: blob:","connect-src 'self' https:","manifest-src 'self'","frame-src 'self'","base-uri 'none'","form-action 'none'","object-src 'none'"])
c='<meta charset="utf-8">\n';assert s.count(c)==1;s=s.replace(c,c+f'<meta http-equiv="Content-Security-Policy" content="{P}">\n')
open(f,'w',encoding='utf8',newline='').write(s);print('política ok,',len(H),'scripts,',len(P),'letras')
