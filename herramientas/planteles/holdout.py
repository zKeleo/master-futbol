import ajusta as A,random,math
def med(R,w):
    V={c:A.clubes(c,w) for c in {r[0] for r in R}};a=[abs(math.log(V[c][n][0]*.9/1e6/v)) for c,n,v in R];return round(math.exp(sum(a)/len(a)),2)
todo=A.R[:];random.Random(1).shuffle(todo);h=len(todo)//2
for a,z in((todo[:h],todo[h:]),(todo[h:],todo[:h])):
    A.R=a;A.CL=sorted({r[0] for r in a}|set(A.T));rg=random.Random(2);best=dict(A.W0);fb=A.error(best);ks=[k for k in best if k!='tg'];sc=.25
    for i in range(1500):
        w=dict(best)
        for k in rg.sample(ks,rg.choice([1,2,3])):
            p,c=A.LIM[k];w[k]=max(p,min(c,w[k]+rg.gauss(0,sc)*(c-p)))
        f=A.error(w)
        if f<fb:best,fb=w,f
        if i%300==299:sc*=.8
    print('los que no vio: antes',med(z,A.W0),'después',med(z,best))
