/* Mi jugador: piezas comunes de los dibujos (lienzo). Cada pantalla va en window.__mj[nombre]=()=>html y la muestra mjPone(nombre) */
(()=>{
FRANJAS.add('Boston River');
window.__mj={};
const T=(n,p)=>Object.values(S.teams).find(t=>t.n===n&&(!p||t.p===p)).id;
const M=window.M={yo:'Mateo Silvera',n:19,bos:T('Boston River'),nac:T('Nacional','URU'),pen:T('Peñarol'),rac:T('Racing Club','ARG'),wan:T('Montevideo Wanderers'),cara:0};
const src=id=>{const t=S.teams[id];return t.escudo==='db'?ESC[id]:t.escudo;};
/* --- tu futbolista: mismo dibujo plano que el técnico, más joven y con la camiseta del club ---
   cara: [piel, sombra, pelo, corte (0 corto con volumen, 1 rulos, 2 largo con vincha, 3 rapado, 4 mechón al costado, 5 rodete), barba (0 no, 1 candado corto)] */
const CARAS=[['#E2AD86','#C68B66','#3B271D',0,0],['#8A5A3C','#6F452C','#17120F',1,0],['#F0C3A0','#DDA47F','#8A5227',4,0],['#C48A62','#A87049','#241A15',3,1],['#D9A27C','#C08863','#2A1C16',2,0],['#6E4530','#553322','#120E0C',3,0],['#F0C3A0','#DDA47F','#C98B3A',0,0],['#D9A27C','#C08863','#1F1612',5,1]];
let fn=0;
const pelo=(c,cor)=>({
0:`<path d="M99 106C95 92 97 82 101 76L169 76C173 82 175 92 171 106L167 92C160 84 110 84 103 92Z" fill="${c}" opacity=".72"/><path d="M100 86C92 62 108 42 134 41C150 36 178 50 171 86C164 80 158 78 150 79C134 82 116 76 108 79C104 80 102 83 100 86Z" fill="${c}"/><path d="M112 58C122 50 138 49 150 54" stroke="#fff" stroke-opacity=".13" stroke-width="5" fill="none" stroke-linecap="round"/>`,
1:`<path d="M98 108C94 90 97 78 103 72H167C173 78 176 90 172 108L167 90H103Z" fill="${c}" opacity=".75"/>${[[104,72,13],[114,58,15],[131,50,16],[149,52,15],[163,63,14],[168,77,10],[120,70,12],[136,68,13],[152,70,12],[101,83,8]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`).join('')}${[[112,55],[131,46],[150,50],[163,62]].map(([x,y])=>`<path d="M${x-6} ${y+3}q6-7 12 0" stroke="#fff" stroke-opacity=".12" stroke-width="3" fill="none"/>`).join('')}`,
2:`<path d="M100 92C100 66 116 56 135 56C154 56 170 66 170 92Z" fill="${c}"/><path d="M95 128C86 72 104 43 136 43C168 43 184 72 175 128C172 110 170 96 164 82C148 88 128 82 120 74C112 86 99 96 95 128Z" fill="${c}"/><path d="M99 84C112 74 156 74 171 84L170 91C154 82 116 82 100 91Z" fill="#F2F4F8"/>`,
3:`<path d="M98 104C94 68 110 51 135 51C160 51 176 68 172 104C170 92 167 84 161 79C146 73 124 73 109 79C103 84 100 92 98 104Z" fill="${c}" opacity=".86"/>`,
4:`<path d="M98 108C94 92 96 80 101 74L168 74C174 82 176 94 172 108L167 92C160 86 110 86 103 92Z" fill="${c}" opacity=".8"/><path d="M99 90C90 62 112 40 142 42C168 42 182 62 172 88C168 80 164 74 156 70C146 82 122 90 99 90Z" fill="${c}"/>`,
5:`<circle cx="135" cy="36" r="13" fill="${c}"/><path d="M97 106C92 66 108 46 135 46C162 46 178 66 173 106C170 88 162 72 135 70C108 72 100 88 97 106Z" fill="${c}"/>`})[cor];
window.mjFig=(i,tid,num,{vb='0 0 270 316',fondo=true,col=null}={})=>{
  const[piel,som,pe,cor,bar]=CARAS[i%CARAS.length],t=tid&&S.teams[tid],[a,b]=t?colores(t):col||['#F2F4F8','#C9D3E6'],fr=t&&FRANJAS.has(t.n),k='mjf'+(++fn);
  const C='M92 201L116 187C122 200 148 200 154 187L178 201L196 210C200 240 199 280 199 316H71C71 280 70 240 74 210Z',mi='M92 201L72 208C54 216 46 236 41 268L74 276C78 262 80 250 81 240Z',md='M178 201L198 208C216 216 224 236 229 268L196 276C192 262 190 250 189 240Z';
  const banda=fr?[71,97,123,149,175].map((x,n)=>n%1===0?`<rect x="${x+13}" y="180" width="13" height="140" fill="${b}"/>`:'').join(''):'';
  const fondoS=fondo?dtSvg(0).match(/<svg[^>]*>([\s\S]*?)<path d="M52 316/)[1]:'';
  return`<svg class="mjf" viewBox="${vb}" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><defs><clipPath id="${k}"><path d="${C}"/></clipPath></defs>${fondoS}
<path d="M44 262C40 284 38 300 38 316H70C71 300 73 286 74 270Z" fill="${piel}"/><path d="M226 262C230 284 232 300 232 316H200C199 300 197 286 196 270Z" fill="${piel}"/><path d="M62 270L74 270C73 286 71 300 70 316H60C60 300 61 284 62 270Z M196 270L208 270C209 284 210 300 210 316H200C199 300 197 286 196 270Z" fill="${som}"/>
<path d="${mi}" fill="${fr?a:b}"/><path d="${md}" fill="${fr?a:b}"/><path d="M41 268L74 276L76 268L43 260Z M229 268L196 276L194 268L227 260Z" fill="${!t&&col?col[2]:fr?b:a}"/>
<path d="${C}" fill="${a}"/><g clip-path="url(#${k})">${banda}<path d="M71 222C78 250 79 290 77 316H66V210Z M199 222C192 250 191 290 193 316H204V210Z" fill="#0B1530" opacity=".16"/></g>
<path d="M92 201C84 214 81 226 81 240 M178 201C186 214 189 226 189 240" stroke="#0B1530" stroke-opacity=".28" stroke-width="2" fill="none"/>
<path d="M119 160h32v28c0 9-8 14-16 14s-16-5-16-14z" fill="${som}"/><path d="M113 187C120 206 150 206 157 187L161 190C154 214 116 214 109 190Z" fill="${t?b:col?col[2]:'#8FA3C9'}"/>
<path d="M99 106c0-32 16-46 36-46s36 14 36 46c0 36-17 66-36 66s-36-30-36-66z" fill="${piel}"/><ellipse cx="98" cy="118" rx="6.500" ry="10.500" fill="${som}"/><ellipse cx="172" cy="118" rx="6.500" ry="10.500" fill="${som}"/>
${bar?`<path d="M117 146q18-9 36 0c1 13-7 24-18 24s-19-11-18-24z" fill="${pe}" opacity=".85"/><path d="M123 151q12-4 24 0q-4 7-12 7t-12-7z" fill="${piel}"/>`:''}
<path d="M121 148q14 11 28 0q-3 12-14 12t-14-12z" fill="#fff"/><path d="M121 148q14 11 28 0" stroke="${som}" stroke-width="2.500" fill="none" stroke-linecap="round"/>
${pelo(pe,cor)}<path d="M110 102q9-6 18-2M142 100q9-4 18 2" stroke="${pe}" stroke-width="4.500" fill="none" stroke-linecap="round"/><circle cx="120" cy="114" r="3.500" fill="#1B1512"/><circle cx="150" cy="114" r="3.500" fill="#1B1512"/><path d="M135 115l-3 15q4 4 8 1" stroke="${som}" stroke-width="3.200" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
${num?`<text x="${t?118:135}" y="252" text-anchor="middle" style="font:800 46px/1 var(--tit)" ${/^#f[0-9a-f]f/i.test(a)&&!fr||!t?`fill="${t?b:'#16244A'}"`:'fill="#fff" stroke="#0B1530" stroke-width="7" stroke-linejoin="round" paint-order="stroke"'}>${num}</text>`:''}${t&&src(tid)?`<image href="${src(tid)}" x="148" y="217" width="30" height="30"/>`:''}</svg>`;};
/* --- encabezado y pestañas del modo --- */
const TAB=[['semana','La semana'],['ficha','Mi jugador'],['equipo','Equipo'],['tabla','Tabla'],['copas','Copas'],['carrera','Mi carrera']];
const casa=(v='casa')=>CASA_BTN(v==='casa'?'tab':'mcAtras');
window.mjCab=(tab,{club=M.bos,sub='6.º en Primera División, fecha 14 de 58',bot='Jugar la fecha 15'}={})=>`<header class="top">${casa()}<button class="mc-yo">${dot(club)}<span><b>${esc(nombre(club))}</b><small>${sub}</small></span></button><div class="acciones">${bot?`<button class="btn prim">${bot}</button>`:''}</div></header><nav class="tabs">${TAB.map(([k,n])=>`<button aria-current="${k===tab}">${n}</button>`).join('')}</nav>`;
window.mjTit=(t,sub='',bot='')=>`<header class="top mj-tit">${casa('atras')}<div class="mc-tit"><h1>${t}</h1>${sub?`<p>${sub}</p>`:''}</div>${bot?`<div class="acciones"><button class="btn prim">${bot}</button></div>`:''}</header>`;
window.mjMarca=(l,r,res,min)=>`<div class="pt-m"><div class="pt-e">${dot(l)}<div><b>${esc(nombre(l))}</b></div></div><div class="pt-r"><b class="num">${res}</b><small class="num">${min}</small></div><div class="pt-e d"><div><b>${esc(nombre(r))}</b></div>${dot(r)}</div></div>`;
window.mjNv=n=>`<em class="nv ${nvC(n)}">${n}</em>`;
window.mjMed=(n,v,tx,de)=>`<div class="mj-me"><div><span>${n}${de?`<em class="${v>de?'su':'ba'}">${v>de?'+':'−'}${Math.abs(v-de)}</em>`:''}</span><b>${tx}</b></div><i role="img" aria-label="${v} de 100"><u style="width:${v}%"></u>${de?`<s style="left:${Math.min(v,de)}%;width:${Math.abs(v-de)}%" class="${v>de?'su':'ba'}"></s>`:''}</i></div>`;
window.mjPone=k=>{document.querySelectorAll('body>header,body>nav,body>main,.mjp,.ptd').forEach(e=>e.remove());document.body.insertAdjacentHTML('afterbegin',__mj[k]());document.body.classList.add('con-mc','mj');};
})()
