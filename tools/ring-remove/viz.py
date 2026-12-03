import numpy as np,cv2,json,sys,subprocess
W,H=720,1280
trk={int(k):v for k,v in json.load(open(sys.argv[1])).items()}
step=int(sys.argv[3]) if len(sys.argv)>3 else 6
want=set(sorted(trk)[::step])
p=subprocess.Popen(['ffmpeg','-v','error','-i','frames.mkv','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
n=0;tiles=[]
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if n in want:
        f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); x,y=map(int,trk[n])
        x0,y0=max(0,x-60),max(0,y-60); c=f[y0:y0+120,x0:x0+120].copy()
        cv2.circle(c,(x-x0,y-y0),12,(0,255,0),1); c=cv2.resize(c,(200,200)); cv2.putText(c,str(n),(3,18),0,0.6,(255,255,255),2); tiles.append(c)
    n+=1
while len(tiles)%10: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(tiles[i:i+10]) for i in range(0,len(tiles),10)]))
