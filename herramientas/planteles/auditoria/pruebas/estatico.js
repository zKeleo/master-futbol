// Busca en las plantillas con HTML los textos que entran sin esc(). node estatico.js index.html [todo]
const ac=require('/opt/npm-tools/node_modules/acorn'),fs=require('fs');
const H=fs.readFileSync(process.argv[2],'utf8');let out={},ln=0;
const re=/<script>([\s\S]*?)<\/script>/g;let m;
const SEG=/^(esc|num|Math\.\w+|plataTx|mbTxt|escenaEstadio|dot|String\.fromCharCode)$/;
// expresiones que suelen traer texto de la partida
const TX=/(\.(n|name|titulo|ciu|ini|sede|premio|desc|nota|nombre|autor|descripcion|mcn|pais|pack|camp|c1|c2|escudo|e|es|p|t|id|img|v|q)\b|\bnombre\(|PAISES\[|\bpaisN?\(|apellidoJ|colores\()/;
while((m=re.exec(H))){const src=m[1],off=H.slice(0,m.index).split('\n').length;let T;try{T=ac.parse(src,{ecmaVersion:'latest',locations:true});}catch(e){console.log('no parsea',e.message);continue;}
 const tx=n=>src.slice(n.start,n.end);
 const hojas=n=>{switch(n.type){case'ConditionalExpression':return[...hojas(n.consequent),...hojas(n.alternate)];case'LogicalExpression':return n.operator==='&&'?hojas(n.right):[...hojas(n.left),...hojas(n.right)];case'BinaryExpression':return n.operator==='+'?[...hojas(n.left),...hojas(n.right)]:[];case'TemplateLiteral':case'Literal':case'ArrowFunctionExpression':return[];case'CallExpression':{const c=tx(n.callee);if(SEG.test(c))return[];if(n.callee.type==='MemberExpression'&&/^(join|map|filter|slice|concat|reverse|sort|toFixed|toLocaleString)$/.test(n.callee.property.name||''))return /slice/.test(n.callee.property.name)?hojas(n.callee.object):[];return[n];}case'MemberExpression':case'Identifier':return[n];default:return[];}};
 (function w(n,p){if(!n||typeof n!=='object')return;if(Array.isArray(n)){n.forEach(x=>w(x,p));return;}if(!n.type)return;
  if(n.type==='TemplateLiteral'){const q=n.quasis.map(x=>x.value.raw).join('\u0001');const html=/<[a-z\/]|="/i.test(q);if(html)n.expressions.forEach((e,i)=>{for(const h of hojas(e)){const t=tx(h);if(TX.test(t)&&!/\.length$/.test(t)){const a=n.quasis[i].value.raw.slice(-26).replace(/\n/g,' '),k=t.slice(0,70);(out[k]=out[k]||[]).push([off+h.loc.start.line-1,a]);}}});}
  for(const k in n)if(k!=='loc'&&k!=='type')w(n[k],n);
 })(T);}
const K=Object.entries(out).sort((a,b)=>b[1].length-a[1].length);console.log('expresiones distintas',K.length,'lugares',K.reduce((s,k)=>s+k[1].length,0));
for(const[k,L]of K)console.log(L.length+'\t'+k+'\t'+L.slice(0,4).map(x=>x[0]+' «'+x[1]+'»').join(' | '));
