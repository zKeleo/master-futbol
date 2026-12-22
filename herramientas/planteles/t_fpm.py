import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    r=await ev('''()=>{const o=[],m=S.mc,c0=m.club;for(const l of ligas().filter(l=>l.tier===1&&contClub(l.p)==='E')){const w=[];for(const t of l.teams){m.club=t;m.pide=mcPide(t);S.mcEco={};const c=fpCuenta();w.push([Math.round(c.p),nombre(t)]);}w.sort((a,b)=>a[0]-b[0]);o.push(l.name+' '+w[0].join(' ')+' | mitad '+w[w.length>>1].join(' ')+' | '+w[w.length-1].join(' '));}m.club=c0;return o}''')
    for x in r: print(x)
"""))
