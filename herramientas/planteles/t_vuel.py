# el titular vuelve solo a su lugar, y no si vos cambiaste algo
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
JS="""(()=>{S.config.ritmo='todos';for(let i=0;i<4;i++)jugarFecha();mcMejores();for(const k in S.mc.en)delete S.mc.en[k];const o=[],q=()=>S.mc.on[8].split('|')[0],k=S.mc.on[8],t=q();
S.mc.les[k]=S.se.fecha+3;for(let i=0;i<5;i++){jugarFecha(true);while(fePen())jugarFecha(true);o.push(q()+(S.mc.on[8]===k?' (titular)':''));}
const z=S.mc.on[9],z0=z.split('|')[0];S.mc.les[z]=S.se.fecha+3;jugarFecha();const b=mcL().map(jk).find(x=>!S.mc.on.includes(x)&&!mcNo(x)&&x!==z);S.mc.on[9]=b;for(const x in S.mc.en)delete S.mc.en[x];for(let i=0;i<3;i++){for(const x in S.mc.en)delete S.mc.en[x];jugarFecha();}o.push('puse a mano a otro: '+(S.mc.on.includes(z)&&S.mc.on[9]===z?'MAL, lo pisó':'queda el mío'));
let rep=0,mal=0;for(let y=0;y<3;y++){while(!S.se.fin){jugarFecha(Math.random()<.6);if(new Set(S.mc.on).size!==11||S.mc.on.some(x=>!x||!mcJ(x)))mal++;if(S.mc.nov.some(n=>n.k==='vuelve'))rep++;}S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}
return[t,o,'fechas con alguien que vuelve '+rep,'once mal armado '+mal,JSON.stringify(S.mc.fal).length]})()"""
exec(arma("""    for x in await pg.evaluate('c=>__t(c)',JS): print(x)
""",'URU','sudamerica'))
