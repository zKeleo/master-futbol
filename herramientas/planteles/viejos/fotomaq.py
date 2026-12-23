import sys
sys.path.insert(0,'/home/claude/scripts')
from playwright.sync_api import sync_playwright
import glob,os
K=sys.argv[1:] or [os.path.basename(f)[2:-5] for f in sorted(glob.glob('/home/claude/img/n-*.html'))]
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in K:
        w,h=(1180,820) if k.endswith('t') else (844,390)
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5)
        s=open(f'/home/claude/img/n-{k}.html').read()
        import re,base64
        s=re.sub(r'url\("?(fuentes/[^)"]+)"?\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+m.group(1),'rb').read()).decode()+')',s)
        pg.set_content(s);pg.wait_for_timeout(250);pg.screenshot(path=f'/home/claude/img/n-{k}.png');pg.close()
