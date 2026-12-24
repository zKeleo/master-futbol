# Las manos del rubio salieron con dedos de más: se le ponen las del pelirrojo (misma pose), con su color de piel. v1-original.jpg -> v1.jpg
import cv2,numpy as np
K=4;im=cv2.imread('v1-original.jpg');A=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC)
def mas(P):
    m=np.zeros(A.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(np.array(P)*K)],255);return m
src=A.copy()
pe=mas([(1149,472),(1152,472),(1152,476),(1149,476)])|mas([(1137,475),(1139.500,475),(1139.500,479),(1137,479)])
src=cv2.inpaint(src,pe,6,cv2.INPAINT_TELEA) # sin pecas grandes
# color: de la piel clara de uno a la del otro
def piel(x0,y0,x1,y1):return np.median(A[y0*K:y1*K,x0*K:x1*K].reshape(-1,3),0)
r=piel(858,414,868,418)/piel(1172,455,1180,462);src=np.clip(src*r,0,255).astype(np.uint8);print('color',r)
o=A.copy();bl=np.median(A[405*K:407*K,833*K:838*K].reshape(-1,3),0)
f=cv2.GaussianBlur(mas([(826,406.5),(840,406.5),(850,409),(858,408.6),(846,418),(836,430),(828,426),(824.5,410)]),(0,0),1.5)[...,None]/255.
o=(o*(1-f)+bl*f)
def pega(P,dx,dy,o,corte):
    m=mas(P);M=np.float32([[1,0,dx*K],[0,1,dy*K]]);s=cv2.warpAffine(src,M,A.shape[1::-1]);m=cv2.warpAffine(m,M,A.shape[1::-1]);m=cv2.GaussianBlur(m,(0,0),1.6).astype(np.float32)/255
    y,x=np.mgrid[0:A.shape[0],0:A.shape[1]].astype(np.float32);(x0,y0),(x1,y1)=corte;d=((x-x0*K)*(y1-y0)-(y-y0*K)*(x1-x0))/np.hypot(x1-x0,y1-y0);m*=np.clip(d/(4*K),0,1) # en la muñeca, un pase suave
    m=m[...,None];return o*(1-m)+s*m
LE=[(1127,442),(1131,453),(1132.500,470),(1132.500,482),(1135.500,491.500),(1142,497),(1150,501.500),(1160,503),(1166,480),(1168,466),(1159.500,464),(1150.500,447),(1149,442)]
CE=[(1184,443),(1178,446),(1171.500,451.500),(1163.500,460.500),(1155.500,471),(1153,480),(1150,492),(1152,500),(1155,505),(1158,505.500),(1159.500,501.500),(1163,507.500),(1165,509),(1167.500,506),(1170,507.500),(1172.500,507),(1174,504),(1173.500,499.500),(1176,503),(1178.500,503.500),(1180,500.500),(1179,488),(1185,477),(1190,463.500),(1196,461)]
o=pega(LE,-328,-42,o,((820,402),(800,402)))
def linea(P,g=1.5):
    P=np.array(P,float);t=np.linspace(0,1,len(P));u=np.linspace(0,1,80);c=np.polyfit(t,P,min(3,len(P)-1));q=np.stack([np.polyval(c[:,i],u) for i in (0,1)],1)
    m=np.zeros(A.shape[:2],np.uint8);cv2.polylines(m,[np.int32(q*K*16)],False,255,int(g*K),cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)[...,None]/255;return o*(1-m)+np.float32([22,20,24])*m
o=linea([(823.6,404),(825.5,410),(829,416.5),(833.5,424)])
o=pega(CE,-332,-34,o,((863,430),(852,407)))
o=linea([(847,414.2),(851,412),(855,411.2),(860,409.8)])
o=cv2.resize(np.clip(o,0,255).astype(np.uint8),im.shape[1::-1],interpolation=cv2.INTER_AREA)
z=np.zeros(im.shape[:2],np.uint8);cv2.rectangle(z,(794,398),(872,480),255,-1);z=cv2.GaussianBlur(z,(0,0),1)[...,None]/255.
cv2.imwrite('v1.jpg',np.clip(im*(1-z)+o*z,0,255).astype(np.uint8),[1,97])
