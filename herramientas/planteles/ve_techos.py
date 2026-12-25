import json,sys,glob
D=[json.load(open(f)) for f in sorted(glob.glob(sys.argv[1]+'/*.json'))];R=[d['R'] for d in D];n=len(R)
m=lambda y,g:sum(g(r[y]) for r in R)/n
A=[0,1,2,3,5,7,9,11,13,15,17,20,23,26,30];A=[a for a in A if a<len(R[0])]
print('partidas',n);print('%-22s'%'año',*['%6d'%R[0][a]['y'] for a in A])
for k in('real','med','t500','t50','n92','n90','n88','n85','n80','n70','jmed','jt50','j92','j90','j88','j85','j80','cl20','cl100','clm','e88','n'):print('%-22s'%k,*['%6.1f'%m(a,lambda x:float(x[k])) for a in A])
for i,k in enumerate(('nuevos de 90','  de ellos EI')):print('%-22s'%k,*['%6.1f'%m(a,lambda x:x['nu'][i]) for a in A])
for i,k in enumerate(('linea P-club','linea D','linea M','linea A')):print('%-22s'%k,*['%6.1f'%m(a,lambda x:x['lin'][i]) for a in A])
for i,k in enumerate(('20-23 te>=88','  y niv>=78','  y EI')):print('%-22s'%k,*['%6.1f'%m(a,lambda x:x['list'][i]) for a in A])
for i,k in enumerate(('>=88 ED','>=88 EI','>=88 DC','>=88 ARQ')):print('%-22s'%k,*['%6.1f'%m(a,lambda x:x['hy'][i]) for a in A])
for k in('max','n94'):print('%-22s'%k,*['%6.1f'%m(a,lambda x:x[k]) for a in A])
P='ARQ LD DFC LI MCD MC MCO ED EI DC'.split()
print('niv>=85 por puesto');[print('%-22s'%p,*['%6.1f'%m(a,lambda x:x['pu'][i]) for a in A]) for i,p in enumerate(P)]
print('10 mejores techos de 20-23: techo');[print('%-22s'%p,*['%6.1f'%m(a,lambda x:x['jp'][i][0]) for a in A]) for i,p in enumerate(P)]
print('EI>=88',*['%6.1f'%m(a,lambda x:x['ei'][0]) for a in A])
print('edades de los >=80: ≤20,21-23,24-27,28-31,32+');[print('%-22s'%i,*['%6.1f'%m(a,lambda x:x['ed'][i]) for a in A]) for i in range(5)]
print('techos de 20-23 años, cuántos con 85..97');[print('%-22d'%(85+i),*['%6.1f'%m(a,lambda x:x['h'][i]) for a in A]) for i in range(13)]
S=[x for d in D for x in d['seg']];y1=max(x[0] for x in S)-9
print('techo a los 21 -> mejor nivel alcanzado (los que ya tuvieron 9 años)')
for a,b in((80,82),(83,85),(86,87),(88,89),(90,92),(93,97)):
  for re in(1,0):
    q=[x for x in S if a<=x[1]<=b and x[0]<=y1 and x[5]==re]
    if q:print(a,b,'real' if re else 'inventado','n',len(q),'nivel a los 21 %.1f'%(sum(x[2] for x in q)/len(q)),'mejor %.1f'%(sum(x[3] for x in q)/len(q)),'llegan a su techo %d%%'%(100*sum(x[3]>=x[1] for x in q)/len(q)),'pasan 88: %d%%'%(100*sum(x[3]>=88 for x in q)/len(q)),'90: %d%%'%(100*sum(x[3]>=90 for x in q)/len(q)))
