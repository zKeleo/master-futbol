import json,html,re,sys
sys.path.insert(0,'/home/claude/scripts')
G='/home/claude/master-futbol/'
css=re.search(r'<style>([\s\S]*?)</style>',open(G+'index.html').read()).group(1)
U={t['id']:t for t in json.load(open('/home/claude/datos/mundo-junto.json'))['equipos']}
def busca(n,p): return [t for t in U.values() if t['n']==n and t['p']==p][0]
esc=html.escape
def E(t,w,h): return f'<img class="esc" src="{t["escudo"]}" alt="" style="width:{w}px;height:{h}px">'
def ICO(d,w=24): return f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
CASA=ICO('<path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-6h4v6"/>',22)
kid=0
CAM="M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z"
def camis(c1,c2,num,w=44,pat='franjas',tinta='#fff',borde='#0B1530'):
    global kid;kid+=1;k=f'k{kid}'
    f=''.join(f'<rect x="{x}" y="0" width="5" height="50" fill="{c2}"/>' for x in(8,17.5,27.5,37.5,47)) if pat=='franjas' else f'<path d="M6 13 11 25 17 22V8.500z M54 13 49 25 43 22V8.500z" fill="{c2}"/>' if pat=='mangas' else ''
    return f'<svg class="cam" width="{w}" height="{round(w*.84)}" viewBox="3 4 54 45" aria-hidden="true"><defs><clipPath id="{k}"><path d="{CAM}"/></clipPath></defs><path d="{CAM}" fill="{c1}"/><g clip-path="url(#{k})">{f}</g><path d="{CAM}" fill="none" stroke="#F2F4F8" stroke-width="1.6" stroke-linejoin="round"/><text x="30" y="38" text-anchor="middle" font-family="Saira Condensed" font-weight="800" font-size="23" fill="{tinta}" stroke="{borde}" stroke-width="5" stroke-linejoin="round" paint-order="stroke">{num}</text></svg>'
PEN=lambda n,w=44:camis('#F2C200','#1C1C1C',n,w)
ARQ=lambda n,w=44:camis('#2E9E6B','#2E9E6B',n,w,'lisa')
def plata(v):
    if v>=1e6: return 'US$ '+(f'{v/1e6:.1f}'.replace('.',',').replace(',0','') )+' M'
    return 'US$ '+str(int(round(v/1e4)*10))+' mil'
def valor(lv,ed):
    pts=[(17,1.5),(21,1.5),(24,1.25),(27,1),(30,.6),(33,.25),(36,.08),(42,.03)]
    e=max(17,min(42,ed));f=1
    for(a,x),(b,y) in zip(pts,pts[1:]):
        if a<=e<=b: f=x+(y-x)*(e-a)/(b-a);break
    return 3e6*1.2**(lv-74)*f
CSS2='''
html,body{height:100%;overflow:hidden}body{width:100vw}
.esc{object-fit:contain;flex:none;display:block}
.cam{display:block;flex:none}
.num{font-family:var(--tit);font-weight:800;font-variant-numeric:tabular-nums}
.suave{color:var(--texto2)}
/* plantel */
.pn{position:fixed;top:0;right:0;bottom:0;width:476px;background:var(--panel);border-left:1px solid var(--marca);border-radius:18px 0 0 18px;padding:14px 20px 0 22px;display:flex;flex-direction:column}
.pn-cab{display:flex;align-items:center;gap:14px}.pn-cab h1{margin:0;font:800 28px/1 var(--tit)}.pn-cab p{margin:3px 0 0;font-size:13px;color:var(--texto2);line-height:1.35}
.x{margin-left:auto;width:44px;height:44px;border:1px solid var(--marca);border-radius:12px;background:none;font-size:20px;flex:none;align-self:flex-start}
.pes{display:flex;gap:4px;border-bottom:1px solid var(--linea);margin:8px 0 0}.pes button{min-height:40px;padding:0 12px;border:0;background:none;font:700 17px/1 var(--tit);color:var(--texto2);border-bottom:3px solid transparent;margin-bottom:-1px}.pes .si{color:var(--texto);border-color:var(--lima)}
.pl{overflow:hidden;flex:1;margin:0 -8px}
.pl .lin{display:flex;justify-content:space-between;padding:10px 8px 3px;font:700 16px/1 var(--tit);color:var(--texto2)}
.lin small{font:12px/1 system-ui,sans-serif}
.jf{display:grid;grid-template-columns:30px minmax(0,1fr) 34px 44px 84px;align-items:center;gap:6px;min-height:40px;padding:0 8px;border-top:1px solid var(--linea);font-size:14px}
.jf .d{font:800 17px/1 var(--tit);color:var(--texto2);text-align:center}.jf .nv{font:800 20px/1 var(--tit);text-align:right}.jf .r{text-align:right}.jf .v{font-size:13px}
.jf.enc{border-top:0;min-height:26px;font-size:12px;color:var(--texto2)}
.jf .no{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fin{height:14px}
/* jugador */
.jg{display:grid;grid-template-columns:auto 1fr auto;gap:16px;align-items:center}
.jg h1{margin:0;font:800 30px/1 var(--tit)}.jg p{margin:4px 0 0;font-size:13px;line-height:1.4;color:var(--texto2)}
.datos{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;margin:12px 0 10px}
.datos b{display:block;font:800 26px/1 var(--tit)}.datos span{font-size:12px;color:var(--texto2);line-height:1.2;display:block;margin-top:3px}
.tt{width:100%;border-collapse:collapse;font-size:13.5px}.tt th{font-weight:400;font-size:12px;color:var(--texto2);text-align:left;padding:4px 0}.tt td{border-top:1px solid var(--linea);height:34px;padding:0}.tt .r{text-align:right;width:46px}.tt td.r{font:700 17px/1 var(--tit)}
.tt .cl{display:flex;align-items:center;gap:8px}
/* mi club */
.mc{height:100vh;display:grid;grid-template-rows:auto auto 1fr}
.mc-top{display:flex;align-items:center;gap:12px;padding:10px 24px 8px}
.mc-top .casa{flex:none}
.mc-yo{display:flex;align-items:center;gap:10px}.mc-yo b{display:block;font:800 21px/1 var(--tit)}.mc-yo span{font-size:12.5px;color:var(--texto2)}
.mc-pl{margin-left:auto;text-align:right}.mc-pl b{display:block;font:800 21px/1 var(--tit)}.mc-pl span{font-size:12.5px;color:var(--texto2)}
.mc-top .btn.prim{min-height:44px}
.cont{padding:12px 24px 14px;min-height:0;overflow:hidden}
.pp{background:var(--panel);border-radius:14px;padding:14px 16px}
.pp h2{margin:0 0 8px;font:700 17px/1 var(--tit)}
.sem{display:grid;grid-template-columns:1.28fr 1fr;gap:14px;height:100%}
.duelo{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center;gap:6px}
.duelo .esc{margin:0 auto 6px}.duelo b{font:800 20px/1 var(--tit);display:block}.duelo small{font-size:12.5px;color:var(--texto2)}
.forma2{display:flex;justify-content:center;gap:3px;margin-top:6px}.forma2 i{width:20px;height:18px;border-radius:4px;font:700 12px/18px var(--tit);text-align:center;font-style:normal;background:var(--panel2)}.forma2 .G{color:var(--sube)}.forma2 .P{color:var(--baja)}
.fila{display:flex;align-items:center;gap:10px;min-height:44px;border-top:1px solid var(--linea);font-size:14px;line-height:1.3}.fila:first-of-type{border-top:0}
.fila>span:nth-of-type(1){flex:1}.fila .fl{color:var(--texto2)}
/* equipo */
.eq2{display:grid;grid-template-columns:minmax(0,1fr) 262px;gap:14px;height:100%}
.cancha{position:relative;border-radius:14px;overflow:hidden;background:#1F6B45}
.cancha svg.f{position:absolute;inset:0;width:100%;height:100%}
.ju{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;width:92px}
.ju span{font-size:12px;line-height:1.15;font-weight:600;margin-top:1px;white-space:nowrap;text-shadow:0 1px 0 #0B3A24}.ju em{font:800 13px/1 var(--tit);font-style:normal}
.ju.sel .cam{outline:2.500px solid var(--texto);outline-offset:2px;border-radius:9px}
.sup{display:flex;flex-direction:column;min-height:0;overflow:hidden}
.sup .jf{grid-template-columns:28px minmax(0,1fr) 32px 30px;padding:0 10px;font-size:13.5px}
.sup .pp{padding:8px 4px;flex:1;overflow:hidden}
.jf.ok{background:var(--resalta);border-radius:8px}
.circ{position:absolute;left:50%;top:50%;width:76px;aspect-ratio:1;border:1.600px solid rgba(242,244,248,.38);border-radius:50%;transform:translate(-50%,-50%)}
.ju.sel span{margin-top:6px}
/* mercado */
.filtros{display:flex;gap:8px;align-items:center;margin-bottom:8px}
.busca{flex:1;display:flex;align-items:center;gap:8px;height:42px;border:1px solid var(--marca);border-radius:99px;padding:0 14px;color:var(--texto2);font-size:14px}
.mf{display:grid;grid-template-columns:30px minmax(0,1.35fr) 40px 40px 46px minmax(0,.8fr) 98px;align-items:center;gap:10px;min-height:46px;border-top:1px solid var(--linea);font-size:14px;padding:0 14px}
.mf.enc{min-height:28px;border:0;font-size:12px;color:var(--texto2)}.mf .r{text-align:right}.mf .nv{font:800 21px/1 var(--tit)}
.mf small{display:block;font-size:12px;color:var(--texto2)}
/* oferta */
.of{display:grid;grid-template-columns:270px 1fr;gap:14px;height:100%}
.of-m{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:4px 0 8px}
.of-m .cifra{font:800 44px/1 var(--tit);text-align:center;flex:1}
.paso{width:52px;height:52px;border-radius:14px;border:1.500px solid var(--texto);background:none;font:700 28px/1 var(--tit)}
.regla{position:relative;height:12px;border-radius:99px;background:var(--panel2);margin:22px 0 38px}
.regla i{position:absolute;top:0;bottom:0;background:var(--marca)}
.regla u{position:absolute;top:-4px;width:4px;height:20px;border-radius:2px;background:var(--texto);transform:translateX(-50%)}
.regla span{position:absolute;font-size:12px;color:var(--texto2);white-space:nowrap;transform:translateX(-50%)}
'''
def pag(cuerpo,extra=''): return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><style>{css}{CSS2}{extra}</style></head><body>{cuerpo}</body></html>'
