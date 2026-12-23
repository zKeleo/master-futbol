# captura la pantalla de decidir y el final. python3 cap_jug.py ANCHOxALTO id[:sem[:opcion:sale]] ...   -> ref/jug-*.png
import asyncio,sys
from playwright.async_api import async_playwright
from aud_jug import abre
W,H=map(int,sys.argv[1].split('x'))
JS="""([id,sem,i,sale])=>{document.querySelector('#zz')?.remove();const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99999';document.body.append(d);const J=__J(id,sem);J.op=Object.assign(J.op,{});const A=Jugadas._foto(J).op;J.op=A.map(o=>({...o,ic:'<svg viewBox="0 0 52 34" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">'+(mjCampo.IC[o.ic]||'')+'</svg>'}));
const E=c=>`<svg class="dot" viewBox="0 0 24 28"><path d="M2 2h20v13q0 8-10 12Q2 23 2 15z" fill="${c}"/></svg>`,m=(a,b)=>`<header class="pt-cab"></header><div class="pt-m"><span class="pt-e">${E('#D3262B')}<b>BOS</b></span><span class="pt-r"><b>${a}</b><small>63'</small></span><span class="pt-e v"><b>NAC</b>${E('#fff')}</span></div>`;
const X=Jugadas.monta(d,J,{cab:m('0 - 1'),marca:x=>m(x>0?'1 - 1':'0 - 2'),quieto:true,suerte:()=>sale});window.__X=X;if(i!=null)X.pr.juega(i);return A.map(o=>o.t+' ['+o.dif+' '+o.p.toFixed(2)+']').join(' | ')}"""
async def m():
    async with async_playwright() as p:
        br,g=await abre(p,W,H)
        for q in sys.argv[2:]:
            a=q.split(':');i=int(a[2]) if len(a)>2 else None
            print(q,await g.evaluate(JS,[a[0],int(a[1]) if len(a)>1 else 1,i,a[3]=='1' if len(a)>3 else False]));await g.wait_for_timeout(900 if i is not None else 350)
            await g.screenshot(path=f'/home/claude/ref/jug-{q.replace(":","-")}-{W}.png')
            print('  ',await g.evaluate("""()=>{const o=[];for(const e of document.querySelectorAll('#zz .btn b,#zz .btn small,#zz .jg-tx strong,#zz .jg-tx p,#zz .btn')){const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(!r.width||c.visibility==='hidden')continue;if(e.scrollWidth>e.clientWidth+1)o.push('CORTADO '+e.textContent.slice(0,40));if(r.right>innerWidth||r.left<0||r.bottom>innerHeight)o.push('FUERA '+e.textContent.slice(0,40))}return o}"""))
        print(g.E[:3]);await br.close()
if __name__=='__main__':asyncio.run(m())
