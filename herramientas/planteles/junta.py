import sys
from PIL import Image
N=sys.argv[2:];R=Image.new('RGB',(2552,600*((len(N)+1)//2)))
for n,k in enumerate(N):R.paste(Image.open('/home/claude/ref/v-'+k+'.png').convert('RGB'),((n%2)*1286,(n//2)*600))
R.save('/home/claude/img/'+sys.argv[1]+'.png')
