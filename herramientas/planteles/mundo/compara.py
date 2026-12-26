import json,statistics as st
R=json.load(open('sim.json'));F=json.load(open('formatos.json'));C={c['id']:c for c in F['competiciones']}
INV={'eur-1':'champions','eur-2':'europaleague','eur-3':'conference','eur-s':'supercopa-europa','sud-1':'libertadores','sud-2':'sudamericana','sud-s':'recopa','nor-1':'concachampions','nor-2':'leaguescup','cen-1':'centroamericana','car-1':'caribe','nor-s':'campeonescup','asi-1':'afc_elite','asi-2':'afc_two','asi-3':'afc_challenge','oce-l':'ofc_pro','oce-1':'ofc_champions','afr-1':'caf_champions','afr-2':'caf_confed','afr-s':'caf_supercopa','mun-c':'intercontinental-fifa','mun-1':'mundial-clubes','copaliga-ind':'isl-cup','super-rsa':'mtn8'}
re=[v for k,v in R.items() if k.startswith('real')];iv=[v for k,v in R.items() if k.startswith('inv')]
if re:
    for i in iv[:1]:
        d=[(k,v,re[0]['copas'].get(INV.get(k,k))) for k,v in i['copas'].items() if v!=re[0]['copas'].get(INV.get(k,k))]
        print('copas del primer año con otra cantidad (inventado, real):',d)
def m(X,l,j):
    v=[a['L'][l][j] for x in X for a in x['an'] if l in a['L']];return sum(v)/len(v)
sel='uru1 arg1 bra1 eng1 mex1 jpn1 nga1 egy1 esp1 ita1 ger1 col1 usa1 mar1'.split()
print('liga  | nivel prom real/inv | pts por partido del campeon-mejor | goles por partido')
for l in sorted(iv[0]['lv0']) if 0 else sel:
    f=lambda X:sum(sum(x['lv0'][l])/len(x['lv0'][l]) for x in X)/len(X);g=lambda X:sum(x['lv0'][l][0] for x in X)/len(X)
    print(f"{l:5} {f(re):5.1f}/{f(iv):5.1f}  max {g(re):4.1f}/{g(iv):4.1f}  ppp {m(re,l,0):.2f}/{m(iv,l,0):.2f}  goles {m(re,l,1):.2f}/{m(iv,l,1):.2f}")
D=[(m(iv,l,0)-m(re,l,0),m(iv,l,1)-m(re,l,1),l) for l in iv[0]['lv0']]
print('todas las ligas: dif media ppp',round(st.mean(d[0] for d in D),3),'peores',[(d[2],round(d[0],2)) for d in sorted(D,key=lambda d:-abs(d[0]))[:6]],'| goles',round(st.mean(d[1] for d in D),3),[(d[2],round(d[1],2)) for d in sorted(D,key=lambda d:-abs(d[1]))[:5]])
for n,X in(('real',re),('inv',iv)):
    print(n,'temporadas',sum(len(x['an']) for x in X),'ligas sin campeon',sum(1 for x in X for a in x['an'] for l in a['L'].values() if not l[3]),'copas sin campeon',sorted({c for x in X for a in x['an'] for c,v in a['C'].items() if not v}),'copas por año',[len(a['C']) for a in X[0]['an']],'filiales en primera',sum(a['fil'] for x in X for a in x['an']),'MB',round(max(x['mb'] for x in X),1),'ms por temporada',round(st.mean(a['ms'] for x in X for a in x['an'])))
