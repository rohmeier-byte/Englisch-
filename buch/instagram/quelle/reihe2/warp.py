import cv2,numpy as np,sys,json
from PIL import Image
SS=3
def composite(src,out,panels):
    im0=cv2.imread(src)
    H,W=im0.shape[:2]
    hsv=cv2.cvtColor(im0,cv2.COLOR_BGR2HSV)
    m=cv2.inRange(hsv,(38,70,70),(88,255,255))
    qm=np.zeros((H,W),np.uint8)
    for _,q in panels: cv2.fillConvexPoly(qm,np.int32(np.round(q)),255)
    qm=cv2.dilate(qm,np.ones((9,9),np.uint8))
    m=cv2.bitwise_and(m,qm)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # soft alpha: greenness measure
    f=im0.astype(np.float32)
    gexc=np.clip((f[:,:,1]-np.maximum(f[:,:,0],f[:,:,2]))/60.0,0,1)
    alpha=np.maximum((m>0).astype(np.float32)*0.0,gexc)*(qm>0)
    alpha=np.maximum(alpha,cv2.erode((m>0).astype(np.float32),np.ones((3,3),np.uint8)))
    alpha=cv2.GaussianBlur(alpha,(0,0),0.7)
    g=f[:,:,1]; inside=(m>0).astype(np.float32)
    lum=cv2.GaussianBlur(g*inside,(0,0),25)/np.maximum(cv2.GaussianBlur(inside,(0,0),25),1e-3)
    ref=np.percentile(g[m>0],90)
    shade=np.clip(lum/ref,0.6,1.06)
    # render cover layer at SS x resolution
    layer=np.zeros((H*SS,W*SS,3),np.float32); cov=np.zeros((H*SS,W*SS),np.float32)
    for path,quad in panels:
        q=np.float32(quad)*SS
        tw=int(max(np.linalg.norm(q[1]-q[0]),np.linalg.norm(q[2]-q[3])))
        th=int(max(np.linalg.norm(q[3]-q[0]),np.linalg.norm(q[2]-q[1])))
        c=np.array(Image.open(path).convert('RGB').resize((tw,th),Image.LANCZOS))[:,:,::-1].astype(np.float32)
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[tw,0],[tw,th],[0,th]]),q)
        wc=cv2.warpPerspective(c,M,(W*SS,H*SS),flags=cv2.INTER_CUBIC)
        pm=np.zeros((H*SS,W*SS),np.float32); cv2.fillConvexPoly(pm,np.int32(np.round(q)),1.0)
        layer=layer*(1-pm[...,None])+wc*pm[...,None]; cov=np.maximum(cov,pm)
    layer=cv2.resize(layer,(W,H),interpolation=cv2.INTER_AREA)
    cov=cv2.resize(cov,(W,H),interpolation=cv2.INTER_AREA)
    layer=layer*shade[...,None]
    a=(alpha*cov)[...,None]
    # remove green from original in mixed pixels before blending
    base=f.copy()
    lim=np.maximum(base[:,:,0],base[:,:,2])
    near=cv2.dilate(m,np.ones((15,15),np.uint8))>0
    base[:,:,1]=np.where(near,np.minimum(base[:,:,1],lim*1.02),base[:,:,1])
    res=base*(1-a)+layer*a
    cv2.imwrite(out,np.clip(res,0,255).astype(np.uint8))
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1]))
    composite(cfg['src'],cfg['out'],[(p['img'],p['quad']) for p in cfg['panels']])
