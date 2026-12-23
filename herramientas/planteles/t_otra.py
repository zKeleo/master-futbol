# el segundo toque se nota: cambia de color
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':844,'height':390});await ev("()=>{S.mc.plata=9e7;for(let i=0;i<3;i++)jugarFecha();S.mc.plata=9e7;ui.rev=null;ui.tab='mcClub';ui.ecV='ins';render()}");await pg.wait_for_timeout(300);bb=pg.locator('[data-act=ecObra]:not([disabled])').first
    print('antes',await bb.inner_text());await bb.click();await pg.wait_for_timeout(400);bb=pg.locator('.btn.otra');print('después',await bb.count(),await bb.first.inner_text(),await bb.first.evaluate("e=>[e.scrollWidth,e.clientWidth]"));await pg.screenshot(path='/home/claude/ref/otra.png');await bb.first.click();await pg.wait_for_timeout(300);print('en obra',await ev("()=>[Object.keys(ec().ob),document.querySelectorAll('.otra').length]"))
""",'URU','sudamerica'))
