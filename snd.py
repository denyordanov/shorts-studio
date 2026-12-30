"""Small synth + mixer shared by all episodes."""
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
sr=48000
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=sr,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
def tn(d): return np.arange(int(d*sr))/sr
def ex(d,k): return np.exp(-tn(d)*k)
def hz(n): return 440*2**((n-69)/12)
class Mix:
    def __init__(s,ep,tail):
        s.ep=ep; s.T=json.load(open(f"build/{ep}/t.json")); s.END=s.T["END"][0]+tail; s.N=int(s.END*sr)+1; s.r=np.random.default_rng(4); s.M=np.zeros(s.N); s.X=np.zeros(s.N)
        v,_=sf.read(f"build/{ep}/vo.wav"); v=resample_poly(v,2,1); V=np.zeros(s.N); n=min(len(v),s.N); V[:n]=v[:n]; V=hp(V,75); V=V+.18*bp(V,2500,6500); s.V=np.tanh(V*1.35)/1.12
    def g(s,k): return s.T[k][0]
    def e(s,k): return s.T[k][1]
    def add(s,at,x,a=1,bus=None):
        B=s.X if bus is None else bus; i=int(at*sr)
        if i<0: x=x[-i:]; i=0
        n=min(len(x),s.N-i)
        if n>0: B[i:i+n]+=x[:n]*a
    def noise(s,d): return s.r.normal(0,1,int(d*sr))
    def whoosh(s,at,d=.5,a=.35,lo=300,hi=3500): u=np.linspace(0,1,int(d*sr)); s.add(at,bp(s.noise(d),lo,hi)*np.sin(np.pi*u)**2,a)
    def boom(s,at,a=.6): t=tn(1.3); s.add(at,np.sin(2*np.pi*(38*t+60*(1-np.exp(-t*14))/14))*ex(1.3,3.2)+lp(s.noise(1.3),300)*ex(1.3,9)*.8,a)
    def pop(s,at,f=700,a=.12): t=tn(.1); s.add(at,np.sin(2*np.pi*f*t*(1+t*4))*ex(.1,38),a)
    def ding(s,at,f=1318,a=.08,d=1.2): t=tn(d); s.add(at,(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*ex(d,6))*ex(d,4),a)
    def thud(s,at,a=.7): t=tn(.45); s.add(at,np.sin(2*np.pi*(55*t+80*(1-np.exp(-t*30))/30))*ex(.45,10)+s.noise(.45)*ex(.45,45)*.35,a)
    def click(s,at,a=.2,lo=2200,hi=5500): s.add(at,bp(s.noise(.03),lo,hi)*ex(.03,170),a)
    def count(s,at,n,step,f0,df,a=.055): [s.pop(at+i*step,f0+i*df,a) for i in range(n)]
    def wind(s,a0,a1,g0,g1,lo=250,hi=1600,a=.2):
        d=a1-a0; n=int(d*sr); u=np.linspace(0,1,n); w=bp(s.noise(d)[:n],lo,hi)*(g0+(g1-g0)*u)*(1+.25*np.sin(2*np.pi*.7*u*d)); w*=np.clip(u*d/.15,0,1)*np.clip((1-u)*d/.2,0,1); s.add(a0,w,a)
    def pads(s,ch,a=.16,bright=700):
        for q in ch:
            a0,a1,ns=q[:3]; br=q[3] if len(q)>3 else bright; d=a1-a0+1; t=tn(d); e=np.clip(t/.6,0,1)*np.clip((d-t)/1,0,1); x=np.zeros(len(t))
            for n in ns:
                for o in(-.13,0,.11): x+=(t*hz(n+o)+s.r.random())%1-.5
            s.add(a0,lp(x/len(ns),br)*e,a,s.M); s.add(a0,np.sin(2*np.pi*hz(ns[0]-24)*t)*e,a*.75,s.M)
    def beat(s,a0,a1,bpm,ch,kick=.24,arp=.045,hat=.03):
        bt=60/bpm/2; k=0
        while a0+k*bt<a1:
            at=a0+k*bt; c=[q for q in ch if q[0]<=at<q[1]]
            if c and arp: ns=c[0][2]; f=hz(ns[[0,2,1,-1][k%4]]+12); t=tn(.3); s.add(at,np.sin(2*np.pi*f*t+1.2*np.sin(4*np.pi*f*t)*ex(.3,18))*ex(.3,13),arp,s.M)
            if k%2==0 and kick: t=tn(.3); s.add(at,np.sin(2*np.pi*(46*t+70*(1-np.exp(-t*32))/32))*ex(.3,11),kick,s.M)
            if k%2 and hat: s.add(at,hp(s.noise(.05),6000)*ex(.05,80),hat,s.M)
            k+=1
    def out(s,cut=None,mus=.62,fx=.68):
        env=np.clip(lp(np.abs(s.V),6)/.10,0,1); duck=1-.55*env; c=np.ones(s.N)
        if cut is not None: i=int(cut*sr); c[i:]=np.clip(1-np.arange(s.N-i)/sr/.25,0,1)
        m=s.M*duck*c*mus; x=np.tanh((s.V*.95+m+s.X*(.35+.65*duck)*fx)*1.05)*.93; x[-1200:]*=np.linspace(1,0,1200); w=int(.012*sr); R=x-.15*m; R[w:]+=.35*m[:-w]; st=np.stack([x,R],1); sf.write(f"build/{s.ep}/mix.wav",st/max(1,np.abs(st).max()/.95),sr)
