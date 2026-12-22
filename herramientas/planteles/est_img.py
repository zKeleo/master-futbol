import re,os
from playwright.sync_api import sync_playwright
from PIL import Image
s=open('/home/claude/img/n-i844.html').read();g=re.search(r'<svg class="estadio".*?</svg>',s,re.S)[0]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1600,'height':740});pg.set_content('<body style="margin:0;background:#050B1C">'+g.replace('<svg ','<svg style="display:block;width:1600px;height:740px" ',1));pg.screenshot(path='/home/claude/marca/estadio.png')
i=Image.open('/home/claude/marca/estadio.png').convert('RGB');i.save('/home/claude/marca/estadio.webp',quality=72,method=6);print(os.path.getsize('/home/claude/marca/estadio.webp')//1024,'KB')
