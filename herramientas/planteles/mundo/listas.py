# saca del juego las listas de nombres de jugadores que ya existen
import re,json,subprocess
s=open('/home/claude/master-futbol/index.html').read().split('\n')
i=next(k for k,l in enumerate(s) if l.startswith("const NOM_ES='"));j=next(k for k,l in enumerate(s) if l.startswith('for(const k in NOM_PAIS)if'))
e=next(l for l in s if l.startswith('const NOM_ESP='))
open('/tmp/l.js','w').write('\n'.join(s[i:j+1])+'\n'+e+'\nconst o={ES:[NOM_ES,APE_ES],BRA:[NOM_PT,APE_PT],ESP:NOM_ESP,...NOM_PAIS};require("fs").writeFileSync("/home/claude/mundo-inventado/listas_juego.json",JSON.stringify(o))')
subprocess.run(['node','/tmp/l.js'],check=True)
