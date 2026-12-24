# Camiseta titular de cada club según su ficha de Wikipedia. Pide de a 50 títulos, de a uno por vez, y espera lo que pida el sitio.
import json,re,time,urllib.parse,urllib.request,urllib.error,unicodedata,sys,os
UA='MasterFutbolKits/1.0 (https://github.com/zKeleo/master-futbol; proyecto personal)'
def api(host,**p):
    p=dict(p,format='json',formatversion='2',maxlag='5');d=urllib.parse.urlencode(p).encode()
    for k in range(8):
        try:
            time.sleep(1.2);r=urllib.request.Request(f'https://{host}/w/api.php',data=d,headers={'User-Agent':UA});return json.load(urllib.request.urlopen(r,timeout=60))
        except urllib.error.HTTPError as e:
            w=int(e.headers.get('retry-after') or 30);print('espera',e.code,w,flush=True);time.sleep(w+3)
        except Exception as e:print('falla',e,flush=True);time.sleep(10)
    return {}
P='/home/claude/master-futbol-paquetes/';E=[]
for f in('sudamerica','europa','norteamerica','asia','africa'):
    for e in json.load(open(P+f+'.json'))['equipos']:E.append(dict(id=e['id'],n=e['n'],p=e['p'],c1=e['c1'],c2=e.get('c2'),f=f,**{k:(e.get('info')or{}).get(k) for k in('completo','ciudad','estadio','fund')}))
norm=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',(s or '').lower()).encode('ascii','ignore').decode())
STOP=set('stadium estadio stade stadio stadion the de la el del do da municipal park arena field ground complex club futbol football fc sc cf ac city'.split())
pal=lambda s:{w for w in norm(s).split() if len(w)>2 and w not in STOP}
def params(t):
    o={}
    for m in re.finditer(r'\|\s*(pattern_(?:b|la|ra|sh|so)1|body1|leftarm1|rightarm1|shorts1|socks1|ground|estadio|stadium|founded|fundación|fullname|nombre completo)\s*=\s*([^|\n]*)',t,re.I):o.setdefault(m[1].lower(),re.sub(r'<!--.*?-->','',m[2]).strip())
    return o
def vale(e,ti,t):
    if not re.search(r'pattern_b1|body1',t):return 0
    q=pal(t[:9000]);s=0
    if e['estadio'] and pal(e['estadio']) and pal(e['estadio'])<=q:s+=2
    if e['ciudad'] and pal(e['ciudad'].split(',')[0]) and pal(e['ciudad'].split(',')[0])<=q:s+=1
    if e['fund'] and str(e['fund']) in t[:9000]:s+=1
    if pal(e['n'])&pal(ti):s+=1
    return s
R=json.load(open('fichas.json')) if os.path.exists('fichas.json') else {}
def lote(host,pares): # [(club,título)]
    for i in range(0,len(pares),50):
        L=pares[i:i+50];d=api(host,action='query',prop='revisions',rvprop='content',rvslots='main',rvsection='0',redirects='1',titles='|'.join(sorted({t for _,t in L}))).get('query',{})
        M={x['from']:x['to'] for x in d.get('normalized',[])};RD={x['from']:x['to'] for x in d.get('redirects',[])};G={x['title']:x['revisions'][0]['slots']['main']['content'] for x in d.get('pages',[]) if x.get('revisions')}
        for e,t in L:
            a=M.get(t,t);a=RD.get(a,a);a=RD.get(a,a)
            if a in G:
                s=vale(e,a,G[a]);k=R.setdefault(e['id'],{}).get(host)
                if s>=2 and(not k or s>k['s']):R[e['id']][host]=dict(t=a,s=s,**params(G[a]))
        json.dump(R,open('fichas.json','w'),ensure_ascii=False);print(host,i+len(L),'/',len(pares),'con ficha',sum(host in v for v in R.values()),flush=True)
EN,ES='en.wikipedia.org','es.wikipedia.org'
if __name__=='__main__':
    lote(EN,[(e,e['completo']) for e in E if e['completo']]);falta=lambda h:[e for e in E if h not in R.get(e['id'],{})]
    lote(EN,[(e,e['n']+x) for e in falta(EN) for x in('',' F.C.',' FC')])
    SA=[e for e in E if e['f'] in('sudamerica','norteamerica') or e['p']=='ESP'];lote(ES,[(e,t) for e in SA for t in{e['completo'] or e['n'],e['n']}])
    for h in(EN,ES):
        F=[e for e in falta(h) if (h==EN or e in SA) and not any(R.get(e['id'],{}).values())];print('a buscar',h,len(F),flush=True);C=[]
        for e in F:
            q=api(h,action='query',list='search',srsearch=f"{e['completo'] or e['n']} {(e['ciudad'] or '').split(',')[0]} football club" if h==EN else f"{e['completo'] or e['n']} club fútbol {(e['ciudad'] or '').split(',')[0]}",srlimit='4').get('query',{}).get('search',[])
            C+=[(e,x['title']) for x in q]
            if len(C)>=48:lote(h,C[:48]);C=C[48:]
        lote(h,C)
    print('TERMINÓ',sum(any(v.values()) for v in R.values()),'de',len(E))
