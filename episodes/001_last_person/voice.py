import sys,json,numpy as np,soundfile as sf
sys.path[:0]=[".","episodes/001_last_person"]; from script import S
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro.onnx","models/voices.bin"); t=0.0; out=[]; T={}
slow={"H1":1.06,"A2":1.0,"F4":.98,"G1":.96,"C4":1.05,"E3":1.05}
for i,x,g in S:
    a,sr=k.create(x,voice="am_michael",speed=slow.get(i,1.12),lang="en-us")
    e=np.where(np.abs(a)>.012)[0]; a=a[max(0,e[0]-300):e[-1]+900]
    a=a/np.sqrt((a**2).mean())*.095
    T[i]=[round(t,3),round(t+len(a)/sr,3)]; out+=[a,np.zeros(int(sr*g))]; t+=len(a)/sr+g
v=np.concatenate(out); print(np.abs(v).max()); sf.write("build/vo.wav",np.clip(v,-.99,.99),sr); T["END"]=[round(t,3),round(t,3)]
json.dump(T,open("build/t.json","w")); print(T)
