# Un color por puesto: arquero naranja, defensa violeta, volante turquesa, delantero coral. Son distintos de los del nivel (celeste, verde, dorado).
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("const MRC_PU=","const pue=p=>`<span class=\"pu p${p}\">${MRC_PU[p]}</span>`;\nconst MRC_PU=")
# suplentes: el color va primero, en el lugar que ocupaba el número de camiseta
rep("""<span class="d">${j[1]||''}</span><span class="no">${esc(j[0].length>16""","""${pue(j[2])}<span class="no">${esc(j[0].length>16""")
rep("""<span class="r e">${{P:'ARQ',D:'DEF',M:'VOL',A:'DEL'}[j[2]]}</span>""","")
# mercado
rep("""<span class="no">${esc(j[0])}<small>${PUESTO[j[2]]}, ${edadJ(j)} años</small></span>""","""<span class="no">${esc(j[0])}<small>${pue(j[2])}${edadJ(j)} años</small></span>""")
rep("""<span class="suave">${MRC_PU[j[2]]}</span>""","""${pue(j[2])}""",s.count("""<span class="suave">${MRC_PU[j[2]]}</span>"""))
# plantel del club
rep("""<h3 class="jf-t">${n}</h3>""","""<h3 class="jf-t">${pue(p)}${n}</h3>""")
css="""/* un color por puesto */
.pu{position:relative;isolation:isolate;display:inline-block;box-sizing:border-box;min-width:38px;padding:4px 0 3px;font:800 13px/1 var(--tit)!important;letter-spacing:.02em;text-align:center!important;color:var(--fondo)!important}.pu::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:3px;background:var(--pu)}
.pP{--pu:#FFB25B}.pD{--pu:#B8A2FF}.pM{--pu:#58D6C4}.pA{--pu:#FF8F86}
.mc-lista .jf{grid-template-columns:40px minmax(0,1fr) 40px!important;gap:10px!important}.mf small .pu{min-width:33px;padding:2px 0;margin:2px 7px 0 2px;font-size:11px!important;vertical-align:1px}.jf-t .pu{margin:0 9px 0 3px;vertical-align:2px}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('puestos ok')
