# Saca los trazos de la letra del juego (Saira Condensed 800) para poder deformarlos con la perspectiva de cada dibujo. Escribe mifig_let.js
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment
F=TTFont('/home/claude/master-futbol/fuentes/saira-condensed-latin-800-normal.woff2');G=F.getGlyphSet();C=F.getBestCmap();cap=F['OS/2'].sCapHeight;k=100/cap;o={}
for ch in "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚÜÑÇÃÕÂÊÔÀÈÌÒÙÄËÏÖØÅ'-. "+"nodelsutrUi":
    if ord(ch) not in C or ch in o:continue
    p=DecomposingRecordingPen(G);G[C[ord(ch)]].draw(p);r=[]
    f=lambda q:f'{round(q[0]*k)} {round(-q[1]*k)}'
    for c,a in p.value:
        if c=='moveTo':r.append('M '+f(a[0]))
        elif c=='lineTo':r.append('L '+f(a[0]))
        elif c=='qCurveTo':
            for x,y in decomposeQuadraticSegment(a):r.append('Q '+f(x)+' '+f(y))
        elif c=='curveTo':r.append('C '+' '.join(map(f,a)))
        else:r.append('Z')
    o[ch]=[round(G[C[ord(ch)]].width*k),' '.join(r)]
import json;open('/home/claude/scripts/mifig_let.js','w').write('/* trazos de Saira Condensed 800 (los arma arma_letras.py): {letra: [ancho, trazo]}, con 100 de alto las mayúsculas */\nconst FIG_L='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n');print(len(o),cap,len(json.dumps(o)))
