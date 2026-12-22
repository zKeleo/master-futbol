exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='plata'
B=[('n-g1','p-tienda-tel.dc.html','La tienda',0,0),('n-g2','p-lesion-tel.dc.html','Una lesión: elegís el plan y el anuncio suma',924,0)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Tienda y ayudas'}];c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y in B:
    w,h=844,390;hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'pT':{'x':0,'y':-280,'text':'Cómo hacer plata','kind':'title1','maxW':1768,'page':A},'pS':{'x':0,'y':470,'w':820,'size':'m','fill':'green','page':A,'text':'Los precios son de ejemplo y van en plata de verdad, sin gemas ni monedas raras.\nNada al azar: ves qué te llevás antes de pagar.\nEl que no quiere ver la tienda la oculta.'},
'pR':{'x':924,'y':470,'w':820,'size':'m','fill':'blue','page':A,'text':'El anuncio es siempre opcional y se ve distinto de los botones del juego, para que nadie lo toque sin querer.\nLa atención especial no se compra: tiene cupos por año, según el nivel del cuerpo médico. Así vale lo mismo para un club rico que para uno chico.\nEl anuncio se suma a cualquier plan, una vez por lesión.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
