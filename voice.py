import sys,json,importlib.util,numpy as np,soundfile as sf
sp=importlib.util.spec_from_file_location("script",f"episodes/{sys.argv[1]}/script.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro.onnx","models/voices.bin"); t=0.0; out=[]; T={}; D=f"build/{sys.argv[1]}"; import os; os.makedirs(D,exist_ok=True)
for i,x,g in m.S:
    a,sr=k.create(x,voice="am_michael",speed=m.SLOW.get(i,1.13),lang="en-us"); e=np.where(np.abs(a)>.012)[0]; a=a[max(0,e[0]-300):e[-1]+900]; a=a/np.sqrt((a**2).mean())*.095
    T[i]=[round(t,3),round(t+len(a)/sr,3)]; out+=[a,np.zeros(int(sr*g))]; t+=len(a)/sr+g
sf.write(D+"/vo.wav",np.tanh(np.concatenate(out)*.95),sr,subtype="FLOAT"); T["END"]=[round(t,3)]*2; json.dump(T,open(D+"/t.json","w")); print(sys.argv[1],T)
