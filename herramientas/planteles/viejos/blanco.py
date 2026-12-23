import json,base64,io,numpy as np,cv2
from PIL import Image
def limpiar(uri):
    im=Image.open(io.BytesIO(base64.b64decode(uri.split(',')[1]))).convert('RGBA');a=np.array(im);h,w=a.shape[:2]
    c=[a[1,1],a[1,w-2],a[h-2,1],a[h-2,w-2]]
    if sum(int(p[3]>240 and p[:3].min()>232) for p in c)<3: return None
    k=4;big=cv2.resize(a[:,:,:3],(w*k,h*k),interpolation=cv2.INTER_CUBIC);big=np.ascontiguousarray(big);H,W=big.shape[:2]
    m=np.zeros((H+2,W+2),np.uint8)
    for x,y in [(2,2),(W-3,2),(2,H-3),(W-3,H-3)]:
        if big[y,x].min()>225: cv2.floodFill(big,m,(x,y),0,(26,)*3,(26,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
    al=np.where(m[1:-1,1:-1]>0,0,255).astype(np.uint8);al=cv2.erode(al,np.ones((5,5),np.uint8))
    if al.mean()<60: return None
    al=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA);a[:,:,3]=np.minimum(a[:,:,3],al)
    o=Image.fromarray(a);o=o.crop(o.getchannel('A').point(lambda v:255*(v>20)).getbbox());b=io.BytesIO();o.save(b,'WEBP',quality=90,method=6)
    return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
