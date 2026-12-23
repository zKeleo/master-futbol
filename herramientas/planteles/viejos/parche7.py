import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("/* crear los torneos propios */","""/* el inicio y la bienvenida quedan fijos: no se arrastran. Si algo no entra, se desplaza solo esa parte, no la pantalla */
html{overscroll-behavior:none}
html.fija,body.fija{overflow:hidden}
body.fija{position:fixed;inset:0;width:100%;padding:0}
body.fija .inicio{position:fixed;inset:0;min-height:0;overflow:hidden}
body.fija .ini-capa,body.fija .bv,body.fija .cr{height:100%;min-height:0;overflow:hidden auto;overscroll-behavior:none;scrollbar-width:none;padding-top:max(14px,env(safe-area-inset-top));padding-bottom:max(14px,env(safe-area-inset-bottom));padding-left:max(3vw,24px,env(safe-area-inset-left));padding-right:max(3vw,24px,env(safe-area-inset-right))}
body.fija .elige{max-height:calc(100% - 12px);overflow:hidden auto;overscroll-behavior:none;scrollbar-width:none}
/* crear los torneos propios */""")
rep("document.body.classList.toggle('en-inicio',ini);","document.body.classList.toggle('en-inicio',ini);\n  const fija=ini&&!(ui.cr&&crSel()),dF=document.documentElement;if(fija!==document.body.classList.contains('fija')){document.body.classList.toggle('fija',fija);dF.classList.toggle('fija',fija);scrollTo(0,0);}")
open(f,'w').write(s)
w=open('/home/claude/master-futbol/sw.js').read();open('/home/claude/master-futbol/sw.js','w').write(re.sub(r'master-futbol-v\d+','master-futbol-v14',w))
