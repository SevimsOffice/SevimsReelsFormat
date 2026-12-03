import numpy as np,json,subprocess
from erase import erase
W,H=720,1280
trk={int(k):v for k,v in json.load(open('trkAll.json')).items()}
Rf=lambda n: 18 if (n>=760 and n<=800) or n>=860 else 13
src=subprocess.Popen(['ffmpeg','-v','error','-i','frames.mkv','-f','rawvideo','-pix_fmt','bgra','-'],stdout=subprocess.PIPE)
dst=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','25','-i','-','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf','14','-b:v','0','-auto-alt-ref','0','-deadline','good','-cpu-used','4','-row-mt','1','-metadata:s:v:0','alpha_mode=1','../ergo-en/b_noring.webm'],stdin=subprocess.PIPE)
n=0;done=0
while True:
    b=src.stdout.read(W*H*4)
    if len(b)<W*H*4: break
    if n in trk:
        f=np.frombuffer(b,np.uint8).reshape(H,W,4).copy()
        o,_=erase(np.ascontiguousarray(f[...,:3]),f[...,3],trk[n],Rf(n)); f[...,:3]=o; b=f.tobytes(); done+=1
    dst.stdin.write(b); n+=1
dst.stdin.close(); dst.wait(); print('frames',n,'edited',done)
