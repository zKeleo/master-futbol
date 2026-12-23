cd /home/claude/img && python3 -c "
from PIL import Image
a=[Image.open(f'tel-{n}.png') for n in ['1oferta','2baja','3listo','4error','5pais','6inv']]
w,h=a[0].size
s=Image.new('RGB',(w*2+20,h*3+40))
for i,x in enumerate(a): s.paste(x,((i%2)*(w+20),(i//2)*(h+20)))
s.resize((s.width*2//3,s.height*2//3)).save('hoja.png')"
