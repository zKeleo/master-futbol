# los hombros de cerca con camisetas reales de clubes: python3 t_hombros.py salida [solo estilo]
import sys,subprocess;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
O=sys.argv[1]
exec(arma("""    await pg.set_viewport_size({'width':844,'height':390})
    cl=await ev(r'''async()=>{await mjCarga();document.body.insertAdjacentHTML('beforeend','<div id="zz" style="position:fixed;inset:0;z-index:999;background:#000"><canvas style="position:absolute;inset:0;width:100%;height:100%"></canvas></div>');
      const o={},L=[];for(const t in S.teams){const k=kitT(S.teams[t]),m=[kitMan(k,0),kitMan(k,1)].map(x=>x?[x.r?'r':'',x.h?'h':'',x.n||''].join(''):'').join('/'),q=k.e+m;(o[q]=o[q]||[]).push(t);}
      const w=Object.keys(S.teams).find(t=>/Montevideo Wanderers/.test(nombre(t)));if(w)L.push(w);for(const q in o)L.push(o[q][0]);return[L.slice(0,28).map(t=>[t,nombre(t)]),Object.keys(o).length];}''');print(cl[1],[x[1] for x in cl[0]])
    fs=[]
    for t,n in cl[0][:2]:
        await ev("()=>{const P=n=>[0,1,2,3,4,5].map(i=>({nom:'x',num:7,car:0}));window.XX=Jugadas.tanda(document.querySelector('#zz'),{pen:[4,3],sem:11,quieto:2,mio:{kit:mjKit('%s'),pat:P(0),arq:{nom:'A',car:5}},riv:{kit:{col:['#1f8a3c','#fff','#fff'],pat:'lisa'},pat:P(1),arq:{nom:'B',car:8}}})}"%t)
        for i,tm in ((1,1.0),(1,1.5),(1,1.72),(1,2.2),(1,2.6),(1,3.6)):
            await ev("()=>XX.ve(%d,%f)"%(i,tm));q=await ev("()=>{const a=XX.haz(%d).A[0].T[Math.round(%f*60)];return[a.x,a.y]}"%(i,tm));z=1+.14*max(0,min(1,(tm-1.65)/.75))
            x=max(0,min(844-130,(452-(q[1]+.3)*1460/(q[0]+29.5)-430)*z+422-115));f='/tmp/h-%03d.png'%len(fs);await pg.screenshot(path=f,clip={'x':x,'y':190 if tm<2 else 165,'width':150,'height':190});fs.append(f)
    subprocess.run(['montage',*fs,'-tile','6x','-resize','400x','-geometry','+2+2',O])
""",'URU','sudamerica'))
