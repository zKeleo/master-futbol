# El ayudante te pregunta sobre el final, empatando (miduda.js). Va después de parche_tecnico.py
f='/home/claude/master-futbol/index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* --- lo que se ve --- */\n// el vestuario, pintado",open(R+'miduda.js').read()+"/* --- lo que se ve --- */\n// el vestuario, pintado")
rep("function pvTecnico(p){const[a,b]=pvForma(p.fo,p.rf),[c,d]=pvChEf(p),","function pvTecnico(p){const[a,b]=pvForma(p.fo,p.rf),[c0,d0]=pvChEf(p),[c1,d1]=pvDuEf(p),c=c0*c1,d=d0*d1,")
rep("    if(r&&r!=='agr')guardar();if(r==='roja'||r==='les'){render();return;}\n    pvPinta(p,n,r);pvTic(de);","    if(r&&r!=='agr')guardar();if(r==='roja'||r==='les'){render();return;}\n    if(!gl&&pvHayDuda(p)){p.du=1;p.pa=1;guardarYa();render();return;}\n    pvPinta(p,n,r);pvTic(de);")
i=s.index("function vPvViv(p,t){");a=s.index('<footer class="pt-pie vivo">',i);j=s.index("</footer></div>`;",a);s=s[:a]+"${p.du===1&&p.pa?vPvDuda(p):`"+s[a:j]+"</footer>`}</div>`;"+s[j+len("</footer></div>`;"):]
rep("case'pvLa':","case'pvDu':pvResponde(p,v);guardar();return true;case'pvLa':")
i=s.index("</style>");s=s[:i]+open(R+'miduda.css').read()+s[i:]
open(f,'w').write(s);print('duda ok')
