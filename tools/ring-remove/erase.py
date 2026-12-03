import numpy as np,cv2
def erase(bgr,alpha,pt,R=13):
    H,W=alpha.shape; x,y=int(round(pt[0])),int(round(pt[1]))
    x0,y0,x1,y1=max(0,x-40),max(0,y-40),min(W,x+40),min(H,y+40)
    c=bgr[y0:y1,x0:x1]; a=alpha[y0:y1,x0:x1]
    lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(np.float32)
    yy,xx=np.mgrid[y0:y1,x0:x1]; r=np.hypot(xx-pt[0],yy-pt[1])
    fg=a>60
    ann=(r>=R+2)&(r<R+14)&fg&(lab[...,0]>90)
    if ann.sum()<20: return bgr,None
    sk=np.median(lab[ann],axis=0)
    d=np.linalg.norm((lab-sk)*np.array([0.6,1.2,1.2]),axis=2)
    m=((r<R)&fg&(d>20)).astype(np.uint8)
    n,lbl,st,cen=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>=6 and np.hypot(cen[i,0]+x0-pt[0],cen[i,1]+y0-pt[1])<R: keep[lbl==i]=1
    if keep.sum()==0: return bgr,keep
    keep=cv2.dilate(keep,np.ones((5,5),np.uint8))&fg.astype(np.uint8)
    out=bgr.copy(); out[y0:y1,x0:x1]=cv2.inpaint(np.ascontiguousarray(c),keep,6,cv2.INPAINT_TELEA)
    # feathered blend
    w=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.2)[...,None]
    out[y0:y1,x0:x1]=(out[y0:y1,x0:x1]*w+c*(1-w)).astype(np.uint8)
    return out,keep
