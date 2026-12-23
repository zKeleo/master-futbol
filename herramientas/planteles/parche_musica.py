# La música de fondo: suena en los menús, baja en el partido y se apaga en Configuración, aparte de los sonidos.
# Para agregar una canción: dejar el mp3 en musica/, sumarlo a MUS_HAY y a ARCHIVOS de sw.js, y nombrar al autor en los créditos si la licencia lo pide.
P='/home/claude/master-futbol/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
rep("// la tribuna de fondo suena solo mientras corre el partido","""/* --- la música: arranca con el primer toque, sigue por todo el juego, baja durante el partido y calla con el grito de gol --- */
const MUS_HAY=[],MUS_V=.32;let mus=null,musI=Date.now()%9;
const musNivel=()=>AJ.sinMus||document.hidden?0:pvA()&&$('.ptd.viv,.jg')?MUS_V*.35:MUS_V;
function musPone(t=.6,v=musNivel()){if(!mus||!sonC)return;const g=mus.g.gain,n=sonC.currentTime;g.cancelScheduledValues(n);g.setValueAtTime(g.value,n);g.linearRampToValueAtTime(v,n+t);if(v>0&&mus.a.paused)mus.a.play().catch(()=>{});}
function musica(){ // solo desde un toque: el teléfono no deja empezar de otra manera
  if(!MUS_HAY.length||AJ.sinMus||mus&&mus.c===sonC&&!mus.a.paused)return;
  const mu=AJ.mudo;AJ.mudo=false;const c=sonCtx();AJ.mudo=mu;if(!c)return;
  if(!mus||mus.c!==c){const a=mus?mus.a.cloneNode():new Audio();a.src='musica/'+MUS_HAY[musI%MUS_HAY.length]+'.mp3';a.loop=MUS_HAY.length===1;a.onended=()=>{musI++;a.src='musica/'+MUS_HAY[musI%MUS_HAY.length]+'.mp3';a.play().catch(()=>{});};if(mus)mus.a.pause();const g=c.createGain();g.gain.value=0;c.createMediaElementSource(a).connect(g).connect(c.destination);mus={a,g,c};}
  mus.a.play().then(()=>musPone(1.2)).catch(()=>{});
}
addEventListener('pointerup',()=>setTimeout(musica),true);
document.addEventListener('visibilitychange',()=>{if(!mus)return;if(document.hidden)mus.a.pause();else if(!AJ.sinMus){mus.a.play().catch(()=>{});musPone(.8);}});
function musFila(){return MUS_HAY.length?`<div class="cr2"><span>Música</span><button class="sw" role="switch" aria-checked="${!AJ.sinMus}" data-act="cfMus" aria-label="Música"><i></i></button></div>`:'';}
// la tribuna de fondo suena solo mientras corre el partido""")
rep("Promise.all([sonTrae(n),lis]).then(([b])=>{const c=sonC;if(!c||!b||AJ.mudo||rep&&!sonF)return;","Promise.all([sonTrae(n),lis]).then(([b])=>{const c=sonC;if(!c||!b||AJ.mudo||rep&&!sonF)return;if(n==='gol'&&mus){musPone(.12,0);setTimeout(()=>musPone(1.2),b.duration*1000);}")
rep("sonC.state==='running'){sonM=0;return;}","sonC.state==='running'){sonM=0;return;}",1)
rep("""<div class="cr2"><span>Sonido</span><button class="sw" role="switch" aria-checked="${!AJ.mudo}\"""","""${musFila()}<div class="cr2"><span>${MUS_HAY.length?'Sonidos':'Sonido'}</span><button class="sw" role="switch" aria-checked="${!AJ.mudo}\"""")
rep("  if(a==='cfPacks'){ui.pf='packs';return true;}","  if(a==='cfMus'){ajPone('sinMus',!AJ.sinMus);if(AJ.sinMus&&mus){musPone(.25,0);setTimeout(()=>{if(AJ.sinMus&&mus)mus.a.pause();},300);}else musica();return true;}\n  if(a==='cfPacks'){ui.pf='packs';return true;}")
rep("mjMonta();pvTic();logPortal();","mjMonta();pvTic();logPortal();if(mus){const v=musNivel();if(mus.v!==v){mus.v=v;musPone(.8,v);}}")
open(P,'w').write(s);print('musica ok')
