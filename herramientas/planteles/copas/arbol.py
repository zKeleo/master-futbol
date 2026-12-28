# recorre las categorias de trofeos de futbol y guarda cada archivo con su licencia
from wm import *
import re,collections
F={};V=set();Q=collections.deque([('Category:'+c,0) for c in ['Association football trophy icons','Trophies of association football by continent','Trophies of association football by country','Association football trophies','Association football trophies and awards','South American football trophies and awards','European football trophies and awards','UEFA Champions League trophy','Copa Libertadores trophy','Campeonatos Interestaduais trophy icons','FA Cup trophy','Premier League trophy']])
while Q and len(V)<330:
    Q=collections.deque(sorted(Q,key=lambda x:0 if re.search(r'(?i)icon',x[0]) else 1));c,p=Q.popleft()
    if c in V:continue
    V.add(c);co={}
    while True:
        try:r=api(action='query',generator='categorymembers',gcmtitle=c,gcmtype='file|subcat',gcmlimit=200,prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=640,iiextmetadatafilter='LicenseShortName|Artist|LicenseUrl|Restrictions',**co)
        except Exception as e:print('MAL',c,e,flush=True);break
        for x in r.get('query',{}).get('pages',[]):
            if x['ns']==14:
                if p<4 and not re.search(r'(?i)stub|award win|player|celebrat|winners|recipients|golden|ballon|puskas|by club|wikicup|barnstar|bulgaria|russia|luxemb|iceland|faroe|estonia|latvia|lithuan|women|femin',x['title']):Q.append((x['title'],p+1))
            elif x.get('imageinfo'):
                i=x['imageinfo'][0];m=i.get('extmetadata',{});F.setdefault(x['title'],{'u':i.get('thumburl')or i['url'],'o':i['url'],'w':i['width'],'h':i['height'],'mime':i['mime'],'lic':m.get('LicenseShortName',{}).get('value',''),'aut':re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:120].strip(),'pag':i.get('descriptionurl'),'cat':[]})['cat'].append(c)
        if 'continue' not in r:break
        co={k:v for k,v in r['continue'].items()}
    json.dump(F,open('archivos.json','w'),ensure_ascii=False,indent=0);print(len(V),len(Q),len(F),c,flush=True)
print('FIN')
