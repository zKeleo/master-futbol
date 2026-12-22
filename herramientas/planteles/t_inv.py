import sys,json;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
P=sys.argv[1] if len(sys.argv)>1 else 'sudamerica';C={'sudamerica':'URU','europa':'ESP'}[P]
exec(arma("""    print('DATO',await ev('''()=>{
      const real={},T=Object.values(S.teams).filter(t=>(S.jug[t.id]||[]).filter(j=>!0).length>=18);
      const est=L=>{const o=L.slice().sort((a,b)=>b[5]-a[5]),m=a=>a.reduce((s,x)=>s+x,0)/a.length;return[m(o.slice(0,11).map(j=>j[5])),m(o.slice(11,22).map(j=>j[5])),m(o.slice(0,11).map(j=>S.year-j[4])),m(o.slice(11,22).map(j=>S.year-j[4])),m(o.slice(0,22).map(j=>j[6]-j[5]))];};
      const val=(L,t)=>L.reduce((s,j)=>s+valorJ(j,t),0)/1e6,out=[];
      const A=T.map(t=>[t,val(S.jug[t.id],t.id),est(S.jug[t.id]),t.lv]);
      for(const[t,v,e,lv]of A){const L=plantelInventado(t,S.year),old=S.jug[t.id];const v2=val(L,t.id);out.push([t.n,t.p,Math.round(lv),+v.toFixed(1),+v2.toFixed(1),e.map(x=>+x.toFixed(1)),est(L).map(x=>+x.toFixed(1)),+fuerzaJ(L).toFixed(1)]);}
      return JSON.stringify(out)}'''))
""",C,P))
