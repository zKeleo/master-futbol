import numpy as np,glob
D='/home/claude/una-dinosauria/cmu-mocap/data/'
def lee(k,paso=2):
    """devuelve {hueso: posiciones [n,3]} en metros, con x,y del piso y z arriba; saltea el cuadro en T. 120 cps / paso"""
    f=D+f"{int(k.split('_')[0]):03d}/{k}.bvh";L=open(f).read().split('\n');N=[];pila=[];i=0
    while not L[i].startswith('MOTION'):
        w=L[i].split();i+=1
        if not w:continue
        if w[0] in('ROOT','JOINT'):N.append(dict(n=w[1],p=pila[-1] if pila else -1,c=[]));cur=len(N)-1
        elif w[0]=='End':N.append(dict(n=N[pila[-1]]['n']+'_fin',p=pila[-1],c=[]));cur=len(N)-1
        elif w[0]=='{':pila.append(cur)
        elif w[0]=='}':pila.pop()
        elif w[0]=='OFFSET':N[pila[-1]]['o']=np.array(list(map(float,w[1:4])))
        elif w[0]=='CHANNELS':N[pila[-1]]['c']=w[2:]
    M=np.array([list(map(float,l.split())) for l in L[i+3:] if l.strip()])[1::paso];n=len(M);j=0;R=[];P=[];o={}
    def rot(e,a):
        a=np.radians(a);c,s=np.cos(a),np.sin(a);r=np.zeros((n,3,3));r[:,0,0]=r[:,1,1]=r[:,2,2]=1
        if e=='X':r[:,1,1]=c;r[:,1,2]=-s;r[:,2,1]=s;r[:,2,2]=c
        if e=='Y':r[:,0,0]=c;r[:,0,2]=s;r[:,2,0]=-s;r[:,2,2]=c
        if e=='Z':r[:,0,0]=c;r[:,0,1]=-s;r[:,1,0]=s;r[:,1,1]=c
        return r
    for q in N:
        r=np.tile(np.eye(3),(n,1,1));t=np.tile(q['o'],(n,1))
        for c in q['c']:
            v=M[:,j];j+=1
            if c.endswith('position'):t[:,'XYZ'.index(c[0])]=v+(0 if q['p']<0 else q['o']['XYZ'.index(c[0])])
            else:r=r@rot(c[0],v)
        if q['p']<0:R.append(r);P.append(t)
        else:R.append(R[q['p']]@r);P.append(P[q['p']]+np.einsum('nij,nj->ni',R[q['p']],t))
        o[q['n']]=P[-1]
    e=0.056444 # la base usa pulgadas/.45: cada unidad son 5,64 cm
    return{k:np.stack([v[:,2],v[:,0],v[:,1]],1)*e for k,v in o.items()}
PAL=[('Hips','LeftUpLeg'),('LeftUpLeg','LeftLeg'),('LeftLeg','LeftFoot'),('LeftFoot','LeftToeBase'),('Hips','RightUpLeg'),('RightUpLeg','RightLeg'),('RightLeg','RightFoot'),('RightFoot','RightToeBase'),('Hips','Spine1'),('Spine1','Neck1'),('Neck1','Head'),('Neck1','LeftArm'),('LeftArm','LeftForeArm'),('LeftForeArm','LeftHand'),('Neck1','RightArm'),('RightArm','RightForeArm'),('RightForeArm','RightHand')]
