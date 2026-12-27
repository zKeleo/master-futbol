# Copia de prueba: la v67 + lo que ya haya de la v68. python3 arma.py
import subprocess,os,shutil
I='/home/claude/r68/index.html';D='/home/claude/scripts/';shutil.copy('/home/claude/master-futbol/index.html',I)
for x in ('mimundo','creador','paqui','paq','audita','csp'):
    if os.path.exists(D+f'parche_{x}.py'):subprocess.run(['python3',D+f'parche_{x}.py',I],check=True)
