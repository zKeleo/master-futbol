exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='control'
B=[('n-h1','q-control-tel.dc.html','En Las cuentas, solo donde existe la regla',0,0)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Control económico'}];c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y in B:
    w,h=844,390;hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'qcT':{'x':0,'y':-280,'text':'Fair play financiero','kind':'title1','maxW':1100,'page':A},'qcS':{'x':0,'y':470,'w':820,'size':'m','fill':'green','page':A,'text':'Aparece solo en los países y las copas que tienen la regla. En Uruguay no está.\nUna sola barra: cuánto cuesta tu plantel contra lo que entra.\nLa plata de un inversor no cuenta para el límite.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
