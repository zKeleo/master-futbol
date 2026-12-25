import json,glob
def L(n):return [json.load(open(f)) for f in glob.glob(f'/home/claude/techos/{n}/*.json')]
def me(D,g,a,b):
    v=[g(y) for d in D for y in d['R'] if a<=y['y']<=b];return sum(v)/len(v)
K={'n94':lambda y:y['n94'],'n90':lambda y:y['n90'],'n88':lambda y:y['n88'],'n85':lambda y:y['n85'],'n80':lambda y:y['n80'],'prom':lambda y:y['med'],'500':lambda y:y['t500'],'ARQ88':lambda y:y['hy'][3],'ED88':lambda y:y['hy'][0],'EI88':lambda y:y['hy'][1],'DC88':lambda y:y['hy'][2],'EI85':lambda y:y['pu'][8],'EI joven te88 y niv78':lambda y:y['list'][2],'20-23 te88':lambda y:y['list'][0],'20-23 te88 niv78':lambda y:y['list'][1],'nuevos90':lambda y:y['nu'][0],'nuevosEI':lambda y:y['nu'][1],'max':lambda y:y['max'],'DFC85':lambda y:y['pu'][2],'MCO85':lambda y:y['pu'][6]}
C=[('2027 hoy','hoy2',2027,2027),('2038-50 hoy','hoy2',2038,2050),('2038-50 arreglo','final',2038,2050),('acap hoy','aca',2038,2050),('acap arreglo','acafinal',2038,2050)]
print('%-24s'%'',*['%16s'%c[0] for c in C]);D={c[1]:L(c[1]) for c in C}
for k,g in K.items():print('%-24s'%k,*['%16.1f'%me(D[c[1]],g,c[2],c[3]) for c in C])
for n in('hoy2','final'):
  S=[x for d in D[n] for x in d['seg'] if not x[5] and x[0]<=2047]
  for a,b in((88,89),(90,97)):
    q=[x for x in S if a<=x[1]<=b];print(n,a,b,len(q),'a los 21 %.1f mejor %.1f'%(sum(x[2] for x in q)/len(q),sum(x[3] for x in q)/len(q)),'llegan a 88: %d%% 90: %d%%'%(100*sum(x[3]>=88 for x in q)/len(q),100*sum(x[3]>=90 for x in q)/len(q)))
for n in('hoy2','final'):
  for i,k in((3,'ARQ'),(1,'EI')):print(n,k,[round(me(D[n],lambda y:y['hy'][i],a,a+1),1) for a in range(2027,2057,3)])
