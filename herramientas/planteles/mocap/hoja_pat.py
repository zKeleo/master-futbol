import sys;from saca import *
import cv2
T=[('11_01',3.37),('10_06',3.39),('10_05',2.47),('10_03',1.12)];H=np.full((4*230,16*110,3),255,np.uint8)
for f,(k,im) in enumerate(T):
    J=lee(k);J=girar(J,ang(im)(J));o=J['RightToeBase'][int(im*60)]
    for c in range(16):
        t=im-1.5+c*.18;i=int(t*60)
        if i<0 or i>=len(J['Hips']):continue
        p=lambda q:(int(c*110+45-(J[q][i][1]-J['Hips'][i][1])*95),int(f*230+215-(J[q][i][2])*105))
        for a,b in PAL:
            co=(200,60,30) if 'Right' in b else (40,120,40) if 'Left' in b else (60,60,60);cv2.line(H,p(a),p(b),co,3,cv2.LINE_AA)
        cv2.putText(H,'%.2f'%(t-im),(c*110+5,f*230+15),0,.4,(0,0,0),1)
cv2.imwrite('/tmp/pat.png',H)
