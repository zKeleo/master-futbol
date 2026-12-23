# ver.sh pantallas...: saca y arma una hoja
cd /home/claude/scripts; bash srv.sh; timeout 110 python3 t_mj.py "$@" 2>&1 | tail -12; python3 - "$@" <<'P'
import sys
from PIL import Image
N=[a for a in sys.argv[1:] if 'x' not in a or not a[0].isdigit()]
R=Image.new('RGB',(2552,600*((len(N)+1)//2)))
for i,k in enumerate(N):R.paste(Image.open(f'/home/claude/ref/mj-{k}.png').convert('RGB'),((i%2)*1282,(i//2)*600))
R.save('/home/claude/img/mio.png')
P
