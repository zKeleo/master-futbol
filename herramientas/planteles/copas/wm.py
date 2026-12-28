import urllib.request,urllib.parse,urllib.error,json,time,os,hashlib,ssl
UA="MasterFutbolPaquete/1.0 (https://github.com/zKeleo/master-futbol; zKeleo@users.noreply.github.com)"
os.makedirs('cache',exist_ok=True)
def baja(u,n=14):
    k='cache/'+hashlib.md5(u.encode()).hexdigest()
    if os.path.exists(k):return open(k,'rb').read()
    for i in range(n):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40).read();open(k,'wb').write(d);time.sleep(1);return d
        except urllib.error.HTTPError as e:
            if e.code not in(429,503):raise
            if int(e.headers.get('retry-after')or 0)>120 and i:raise RuntimeError('429 largo '+u[:90])
            time.sleep(min(60,max(3,int(e.headers.get('retry-after')or 5)+2)))
        except (urllib.error.URLError,TimeoutError,ConnectionError):time.sleep(5)
    raise RuntimeError('sin cupo '+u[:90])
def api(host='commons.wikimedia.org',**k):
    k.update(format='json',formatversion=2);
    u=f'https://{host}/w/api.php?'+urllib.parse.urlencode(k)
    for espera2 in range(5):
        j=json.loads(baja(u))
        if 'error' not in j:return j
        os.remove('cache/'+hashlib.md5(u.encode()).hexdigest());time.sleep(20)
    return j
