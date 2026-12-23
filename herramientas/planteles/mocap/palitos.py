# hoja de muñequitos: palitos.py salida toma[:desde:hasta] ...   16 cuadros por toma, vistos de costado
import sys;sys.path.insert(0,'/home/claude/mocap')
from bvh import *
from PIL import Image,ImageDraw
A=sys.argv[2:];C=18;W,H=100,118;im=Image.new('RGB',(W*C,(H+14)*len(A)),'#1F6B45');d=ImageDraw.Draw(im)
for f,a in enumerate(A):
    q=a.split(':');J=lee(q[0]);n=len(J['Hips']);t0,t1=(float(q[1]),float(q[2])) if len(q)>2 else (0,n/60)
    I=np.linspace(t0*60,min(n-1,t1*60),C).astype(int);h=J['Hips'];v=h[I[-1]]-h[I[0]];
    if np.hypot(v[0],v[1])<.5:v=np.cross(J['LeftUpLeg'][I[0]]-J['RightUpLeg'][I[0]],[0,0,1])
    g=np.arctan2(v[1],v[0]);z0=min(J['LeftToeBase'][:,2].min(),J['RightToeBase'][:,2].min());tr=np.hypot(*(np.diff(h[:,:2],axis=0).T)).sum()
    y0=f*(H+14)+12;d.text((3,y0-11),f"{a}  dura {n/60:.1f}s  rec {tr:.1f}m  vel max {np.hypot(*((h[6:,:2]-h[:-6,:2]).T)).max()*10:.1f}",fill='white')
    for c,i in enumerate(I):
        def P(b):
            p=J[b][i]-h[i];x=p[0]*np.cos(g)+p[1]*np.sin(g);y=-p[0]*np.sin(g)+p[1]*np.cos(g);return(c*W+W/2+(x*.94-y*.34)*52,y0+H-8-(J[b][i][2]-z0+y*.2)*52)
        d.text((c*W+2,y0),f'{i/60:.2f}',fill='#9fd')
        for k,(u,w) in enumerate(PAL):d.line([P(u),P(w)],fill='#F2F4F8' if k in(0,1,2,3,11,12,13) else '#F7D259' if k in(4,5,6,7,14,15,16) else '#0B1530',width=3)
        x,y=P('Head');d.ellipse([x-5,y-8,x+5,y+3],fill='#E2AD86')
im.save(sys.argv[1])
