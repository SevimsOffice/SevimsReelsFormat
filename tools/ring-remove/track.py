import numpy as np,cv2,json,sys
G=np.load('gray.npy',mmap_mode='r')
def track(seed_f,seed,f_end):
    step=1 if f_end>seed_f else -1
    pt=np.array(seed,float); out={seed_f:pt.tolist()}
    for f in range(seed_f,f_end,step):
        a,b=np.ascontiguousarray(G[f]),np.ascontiguousarray(G[f+step])
        x,y=pt
        m=np.zeros_like(a); cv2.circle(m,(int(x),int(y)),28,255,-1)
        feats=cv2.goodFeaturesToTrack(a,40,0.01,3,mask=m)
        if feats is None: break
        nxt,st,_=cv2.calcOpticalFlowPyrLK(a,b,feats,None,winSize=(31,31),maxLevel=4)
        back,st2,_=cv2.calcOpticalFlowPyrLK(b,a,nxt,None,winSize=(31,31),maxLevel=4)
        ok=(st[:,0]==1)&(st2[:,0]==1)&(np.linalg.norm(back-feats,axis=2)[:,0]<1.0)
        if ok.sum()<4: break
        d=np.median((nxt-feats)[ok][:,0],axis=0); pt=pt+d; out[f+step]=pt.tolist()
    return out
if __name__=='__main__':
    seeds=json.loads(sys.argv[1]); res={}
    for s in seeds:
        for end in (s['to'],s['from']):
            res.update({k:v for k,v in track(s['f'],s['p'],end).items()})
    json.dump({str(k):v for k,v in sorted(res.items())},open(sys.argv[2],'w'))
    print(min(res),max(res),len(res))
