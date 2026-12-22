import re,sys
def arma(cuerpo,pais='ESP',pq='europa'):
    s=open('/home/claude/scripts/t_estadio.py').read()
    i=s.index("    print(await ev('''()=>['Pe");j=s.index("print('errores'")
    s=s[:i]+cuerpo+"    "+s[j:]
    return s.replace("[data-v=sudamerica]",f"[data-v={pq}]").replace("[data-v=URU]",f"[data-v={pais}]")
