# El equipo aprende la idea de juego (miaprende.js). Va después de parche_duda.py
f='/home/claude/master-futbol/index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* --- sobre el final, empatando,",open(R+'miaprende.js').read()+"/* --- sobre el final, empatando,")
rep("[c1,d1]=pvDuEf(p),c=c0*c1,d=d0*d1,","[c1,d1]=pvDuEf(p),[c2,d2]=apEf(apDe(mcEs())),c=c0*c1*c2,d=d0*d1*d2,")
rep("}else{p.st='fin';pvNotas(p);}}","}else{p.st='fin';pvNotas(p);apJuega(p);}}")
# donde se elige la idea: una barra finita en cada una y, abajo, cuánto la conocen
i=s.index("const vIdeas=(sel,act)=>");j=s.index("\n",i);k=s[i:j]
assert k.count("<small>${IDEAS[k][1]}</small></button>")==1 and k.count("${IDEAS[sel][2]}</p>")==1
k=k.replace("<small>${IDEAS[k][1]}</small></button>","<small>${IDEAS[k][1]}</small>${act==='estIdea'?apBar(k):''}</button>").replace("${IDEAS[sel][2]}</p>","${IDEAS[sel][2]}${act==='estIdea'?` ${apTx(apDe(sel))}: se aprende jugando con ella, y se olvida de a poco si la dejás.`:''}</p>")
s=s[:i]+k+s[j:]
rep("<span><small>Idea de juego</small><b>${IDEAS[es][0]}</b></span>","<span><small class=\"ap-t\">Idea de juego ${apBar(es)} ${apTx(apDe(es)).toLowerCase()}</small><b>${IDEAS[es][0]}</b></span>")
# en el entretiempo, al cambiarla
rep("aria-pressed=\"${s}\"><b>${n}</b></button>`).join('')}</div></section>`","aria-pressed=\"${s}\"><b>${n}</b>${q==='es'?apBar(k):''}</button>`).join('')}</div></section>`")
i=s.index("</style>");s=s[:i]+""".ap{display:block;height:4px;border-radius:2px;overflow:hidden;background:rgba(167,178,200,.28)}.ap u{display:block;height:4px;border-radius:2px;background:#7CCBF7}.mos button .ap{grid-column:2;align-self:end;margin-top:6px}.est-i .ap-t{display:flex;align-items:center;gap:8px}.est-i .ap{width:64px;flex:none}.en-op .en-b{position:relative;padding-bottom:5px}.en-op .ap{position:absolute;left:14px;right:14px;bottom:5px;height:3px}.en-op .en-b[aria-pressed=true] .ap{background:rgba(22,36,74,.2)}.en-op .en-b[aria-pressed=true] .ap u{background:#2F62B4}
"""+s[i:]
open(f,'w').write(s);print('aprende ok')
