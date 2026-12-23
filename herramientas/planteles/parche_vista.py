# Las pantallas con el estadio de fondo (inicio, perfil, configuración, partidas, paquetes): el estadio tiene más de 5.000 piezas y se volvía a dibujar entero en cada toque.
# Ahora queda quieto y solo cambia lo de adelante.
P='/home/claude/master-futbol/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
rep("function escenaEstadio(){\n  if(ESTADIO)return ESTADIO;","""function escenaEstadio(){
  if(ESTADIO)return document.querySelector('#vista>.inicio>svg.estadio')?'<svg class="estadio"></svg>':ESTADIO;""")
rep("function render(){\n","""// pone la pantalla; si la de antes y la de ahora tienen el estadio, el estadio no se toca
function ponVista(h){
  const v=$('#vista'),i=v.firstElementChild,e=v.children.length===1&&i.matches('.inicio')&&i.firstElementChild;
  if(e&&e.matches('svg.estadio')&&e.childNodes.length){const t=document.createElement('template');t.innerHTML=h;const n=t.content.firstElementChild,q=n&&n.firstElementChild;
    if(t.content.children.length===1&&n.matches('.inicio')&&q&&q.matches('svg.estadio')){i.className=n.className;q.remove();while(e.nextSibling)e.nextSibling.remove();i.append(...n.childNodes);return;}}
  v.innerHTML=h.replace('<svg class="estadio"></svg>',()=>ESTADIO);
}
function render(){
""")
rep("  $('#vista').innerHTML=tiPant()?vTi():","  ponVista(tiPant()?vTi():")
i=s.index("  ponVista(tiPant()?vTi():");j=s.index("[ui.tab])();",i);s=s[:j]+"[ui.tab])());"+s[j+len("[ui.tab])();"):]
rep("</style>\n<","</style>\n<") if s.count("</style>\n<")==1 else None
k=s.index("</style>");s=s[:k]+".inicio>.estadio{will-change:transform}\n"+s[k:]
open(P,'w').write(s);print('vista ok')
