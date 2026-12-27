# imagen del torneo desde un archivo, el salto desde Datos, y si el arreglo del promedio cambia algo del Mundo Master
import base,io
from PIL import Image
from casos import JUEGA
async def c(x):
    ev,do,toca,sec=x.ev,x.do,x.toca,x.sec;ok=lambda n,b:print('   ',('bien  ' if b else 'MAL   ')+n)
    print('ligas del Mundo Master con promedio y repechaje con clubes de arriba:',await ev("()=>{const p=mmArma();return p.competiciones.filter(c=>c.efecto&&c.fuentes.some(f=>f.liga===c.efecto.arriba)&&/promedio|mixto/.test((p.competiciones.find(l=>l.id===c.efecto.arriba)||{}).descenso)).map(c=>c.id)}"))
    await x.crea('cero',"{nombre:'Imagen',n:8}");await toca('[data-act=pkTSec][data-v=img]');im=Image.new('RGB',(300,300),(200,30,60));b=io.BytesIO();im.save(b,'PNG')
    async with x.pg.expect_file_chooser() as f: await toca('[data-act=pkTFoto]')
    await (await f.value).set_files({'name':'l.png','mimeType':'image/png','buffer':b.getvalue()});await x.pg.wait_for_timeout(500);await x.foto('11c-propia');ok('imagen puesta',await ev("()=>!!cdpC(ui.pk.tor).logo"))
    await x.pg.locator('input[data-pkt="img|col"]').evaluate("e=>{e.value='#1f7a3e';e.dispatchEvent(new Event('change',{bubbles:true}))}");await x.pg.wait_for_timeout(150);ok('color',await ev("()=>cdpC(ui.pk.tor).col")=='#1f7a3e');await do('img|imp|5')
    r=await ev("async()=>{cdpAcepta();const z=await cdpPrepara();if(z.mal)return z;const q=await paqEntra(new Uint8Array(await CDP.arch.zip.arrayBuffer()));if(q.mal)return q;const c=PAQ.pk.pk.competiciones[0];return[!!c.logo,c.col,c.imp]}");ok('importado con imagen, color e importancia '+str(r),r==[True,'#1f7a3e',5])
    await toca('[data-act=pkTDes]');await toca('[data-act=pkTDes]');await toca('[data-act=pkTDes]');ok('deshacer saca los tres',await ev("()=>{const c=cdpC(ui.pk.tor);return!c.logo&&!c.col&&!c.imp}"))
    # una copa sin clubes, y desde Datos se llega a arreglarla
    await toca('.acciones [data-act=pkTVol]');await toca('[data-act=pkTMas]');await do('nuevo|copa');await toca('[data-act=pkTSec][data-v=entran]');await toca('.pk-cl .pk-f',0);await do('cupoSaca|0');await x.foto('9m-vacia');await toca('.acciones [data-act=pkTVol]');await toca('.tabs [data-v=datos]');await x.pg.wait_for_timeout(600);await x.foto('12-datos')
    await toca('.pk-r.mal');ok('desde Datos va a Quiénes entran',await ev("()=>[ui.pk.v,ui.pk.ts].join()")=='torneo,entran');await do('cupo8');ok('y el botón lo arregla',await ev("()=>pkTMira(cdpC(ui.pk.tor)).length")==0);await x.foto('9n-arreglada')
base.corre(c)
