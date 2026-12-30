import sys,json,numpy as np,soundfile as sf; from scipy.signal import butter,sosfilt,resample_poly
sys.path[:0]=[".","episodes/001_last_person"]; from script import S
T=json.load(open("build/t.json")); sr=48000; END=T["END"][0]+2.0; N=int(END*sr)+1; r=np.random.default_rng(2); t=np.arange(N)/sr; g=lambda k:T[k][0]
KN=[T["G1"][1]+d for d in(.28,.62,.96)]
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
v,vs=sf.read("build/vo.wav"); v=resample_poly(v,2,1); V=np.zeros(N); V[:len(v)]=v[:N]; V=hp(V,75); V=V+.18*bp(V,2500,6500); V=np.tanh(V*1.35)/1.12
env=lp(np.abs(V),6)*1; env=np.clip(env/.10,0,1); duck=1-.55*env
M=np.zeros(N); X=np.zeros(N)
def add(B,at,x,a=1):
    i=int(at*sr); 
    if i<0 or i>=N: return
    n=min(len(x),N-i); B[i:i+n]+=x[:n]*a
def ex(d,k): return np.exp(-np.arange(int(d*sr))/sr*k)
def tn(d): return np.arange(int(d*sr))/sr
# pads
ch=[(0,4.7,[57,64,69,72]),(4.7,9.1,[53,60,65,69]),(9.1,12.8,[48,60,64,67,74]),(12.8,20.7,[50,57,62,65]),(20.7,27.7,[45,52,57,60]),(27.7,33.2,[44,51,56,59]),(33.2,37.9,[53,60,64,69]),(37.9,41.3,[50,57,60,65]),(41.3,50.3,[48,55,64,67]),(50.3,57.1,[45,52,57,60]),(57.1,60.7,[44,50,56,62]),(60.7,63.2,[45,52,60]),(63.2,66.2,[45,57])]
for a,b,ns in ch:
    d=b-a+1.0; tt=tn(d); e=np.clip(tt/.7,0,1)*np.clip((d-tt)/1.0,0,1); x=np.zeros(len(tt))
    for n in ns:
        f=440*2**((n-69)/12)
        for q in(-.13,0,.11): x+=((tt*f*2**(q/12)+r.random())%1-.5)
    add(M,a,lp(x/len(ns),700 if a not in(9.1,) else 1500)*e,.16)
    f=440*2**((ns[0]-24-69)/12); add(M,a,np.sin(2*np.pi*f*tt)*e,.13)
# arpeggio pulse
bt=60/104/2; k=0
while k*bt<60.6:
    a=k*bt; c=[c for c in ch if c[0]<=a<c[1]][0]
    if a>4.7 and not 50.2<a<57.1:
        f=440*2**((c[2][[0,2,1,3 if len(c[2])>3 else 2][k%4]]+12-69)/12); add(M,a,np.sin(2*np.pi*f*tn(.3)+1.2*np.sin(2*np.pi*f*2*tn(.3))*ex(.3,18))*ex(.3,13),.045)
    if k%2==0 and a>12.8 and not 41.3<a<57.1: tt=tn(.3); add(M,a,np.sin(2*np.pi*(46*tt+70*(1-np.exp(-tt*32))/32))*ex(.3,11),.26)
    k+=1
# clock tick through whole thing, stops with the knock
a=2.0
while a<KN[0]-.5: tt=tn(.03); add(X,a,bp(r.normal(0,1,len(tt)),2200,5200)*ex(.03,170),.20 if int(a*2)%2 else .13); a+=.5
def whoosh(at,d=.5,a=.35,lo=300,hi=3500):
    n=int(d*sr); u=np.arange(n)/n; add(X,at,bp(r.normal(0,1,n),lo,hi)*np.sin(np.pi*u)**2,a)
def boom(at,a=.7): tt=tn(1.3); add(X,at,np.sin(2*np.pi*(38*tt+60*(1-np.exp(-tt*14))/14))*ex(1.3,3.2)+lp(r.normal(0,1,len(tt)),300)*ex(1.3,9)*.8,a)
def pop(at,f=700,a=.12): tt=tn(.1); add(X,at,np.sin(2*np.pi*f*tt*(1+tt*4))*ex(.1,38),a)
# crowd: murmur then vanish
n=int(1.5*sr); add(X,0,bp(r.normal(0,1,n),250,1100)*(1+.5*np.sin(2*np.pi*5.3*tn(1.5)))*np.linspace(1,0,n)**.7,.16)
for i in range(46): at=r.uniform(.42,1.2); n=int(.22*sr); add(X,at,hp(r.normal(0,1,n),4500)*ex(.22,18),.055)
for i in range(26): pop(.45+i*.05,1500-i*32,.05)
boom(1.75,.75)
for i in range(1): whoosh(4.6,.8,.3)
# lights out
A=g("A1")-.2; [(add(X,A+1.6+i*.29,np.sin(2*np.pi*(170-i*7)*tn(.25))*ex(.25,16)+bp(r.normal(0,1,int(.25*sr)),900,3000)*ex(.25,60),.20)) for i in range(8)]
tt=tn(1.5); add(X,T["A1"][1]-1.1,np.sin(2*np.pi*np.cumsum(230*np.exp(-tt*2.1)+22)/sr)*np.clip((1.5-tt)/.5,0,1),.17)
for i,f in enumerate((880,1108,1318,1760,2217)): add(X,g("A2")+.3+i*.16,np.sin(2*np.pi*f*tn(1.8))*ex(1.8,2.4),.032)
whoosh(T["A2"][1]+.1,1.2,.45,120,1800); boom(g("B1")+.45,.4)
# water
a0=g("B2")+.1; n=int((g("C1")-a0)*sr); u=np.arange(n)/n; w=r.normal(0,1,n); add(X,a0,(lp(w,520)*1.2+bp(w,700,2200)*.25*(1+.6*np.sin(2*np.pi*2.3*np.arange(n)/sr)))*np.clip(u*3,0,1)*np.clip((1-u)*8,0,1),.22)
for i in range(34): at=a0+r.uniform(0,5); f=r.uniform(300,900); tt=tn(.07); add(X,at,np.sin(2*np.pi*f*tt*(1+tt*9))*np.sin(np.pi*tt/.07),.055)
# reactors
boom(g("C1")-.06,.7)
at=g("C1")
while at<g("D1")-.2: tt=tn(.006); add(X,at,r.normal(0,1,len(tt)),.10); u=(at-g("C1"))/12; at+=r.exponential(.26*(1-u)+.022)
for i in range(18): pop(g("C2")+.1+i*.08,900+i*45,.045)
for i in range(4): tt=tn(.17); add(X,g("C3")+i*.36,np.sign(np.sin(2*np.pi*930*tt))*np.clip((.17-tt)*40,0,1)*np.clip(tt*300,0,1),.05)
for i in range(5): tt=tn(.6); add(X,g("C4")+.15+i*.66,np.sin(2*np.pi*(430*tt+90*tt**2))*np.sin(np.pi*tt/.6),.075)
boom(g("C4"),.8)
# car
a0=g("D1")-.06; n=int((g("D3")-a0)*sr); tt=np.arange(n)/sr; d2=g("D2")+1-a0; f=np.where(tt<d2,66+9*np.sin(tt*2)*0+7*np.clip(tt,0,1.2),73*np.clip(1-(tt-d2)/(n/sr-d2),.18,1)); e=((np.cumsum(f)/sr)%1-.5); sp=np.where((tt>d2)&(np.sin(tt*46)>.1),.35,1); add(X,a0,lp(e,430)*sp*np.clip(tt*4,0,1)*np.clip((n/sr-tt)*4,0,1),.26); whoosh(a0-.15,.5,.35)
for i in range(6): pop(g("D2")+i*.29,520,.09)
n=int(3.4*sr); tt=np.arange(n)/sr; add(X,g("D3"),bp(r.normal(0,1,n),350,900)*(.6+.4*np.sin(tt*1.9))*np.clip(tt*2,0,1)*np.clip((3.4-tt)*3,0,1),.13)
# shop: footsteps, trolley, counter
whoosh(g("E1")-.2,.4,.25)
at=g("E1")
while at<g("E3")+.4: tt=tn(.06); add(X,at,lp(r.normal(0,1,len(tt)),900)*ex(.06,60),.22); at+=.449
at=g("E1")
while at<g("E3")+.5: tt=tn(.02); add(X,at,bp(r.normal(0,1,len(tt)),2500,6500)*ex(.02,230),.05); at+=r.uniform(.06,.16)
for i in range(24): pop(g("E2")+2.4+i*.075,600+i*28,.055)
for i,f in enumerate((784,1046,1318)): add(X,g("E3")+.05+i*.08,np.sin(2*np.pi*f*tn(.5))*ex(.5,8),.07)
# rewind
n=int(.95*sr); u=np.arange(n)/n; add(X,g("F1"),np.sin(2*np.pi*np.cumsum(500+2200*(.5+.5*np.sin(u*64))*(1-u*.4))/sr)*np.sin(np.pi*u),.07); whoosh(g("F1"),.95,.3,800,6000)
# isolation hum, whispers, heartbeat
a0=g("F2")-.06; n=int((g("F3")-a0)*sr); tt=np.arange(n)/sr; add(X,a0,(np.sin(2*np.pi*60*tt)+.5*np.sin(2*np.pi*120*tt)+.25*np.sin(2*np.pi*240*tt))*np.clip(tt*3,0,1),.045); boom(a0,.4)
a0=g("F3"); n=int((g("F4")-a0)*sr); tt=np.arange(n)/sr
for q in range(4): add(X,a0,bp(r.normal(0,1,n),1100+q*700,1700+q*900)*np.clip(np.sin(tt*(9+q*2.3)+q)*np.sin(tt*(3.1+q)),0,1)*np.clip(tt/1.2,0,1),.11)
add(X,a0,np.sin(2*np.pi*(196*tt+9*tt**2))*np.clip(tt/2.5,0,1)*.6+np.sin(2*np.pi*(207*tt+10*tt**2))*np.clip(tt/2.5,0,1)*.6,.055)
at=g("F3")+.3
while at<g("G1")-.2:
    for q in(0,.17): tt=tn(.22); add(X,at+q,np.sin(2*np.pi*(44*tt+40*(1-np.exp(-tt*30))/30))*ex(.22,17),.5 if q==0 else .32)
    at+=.78 if at<g("F4") else .62
boom(g("F4")-.06,.6)
# knocks: dry wood
for i,k in enumerate(KN):
    tt=tn(.3); x=sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,a,d in((108,1,26),(176,.8,34),(312,.5,55),(540,.3,80)))+bp(r.normal(0,1,len(tt)),500,2600)*np.exp(-tt*130)*1.2
    add(X,k,x,.62); 
    for e in(.09,.17,.27): add(X,k+e,lp(x,900),.62*.16*(1-e*2))
cut=np.ones(N); i0=int((KN[0]-.55)*sr); cut[i0:]=np.clip(1-(np.arange(N-i0)/sr)/.3,0,1)
mix=V*.95+M*duck*cut*.62+X*(.35+.65*duck)*.66
pk=np.abs(mix).max(); print("pk",pk); mix=np.tanh(mix*1.05)*.93; mix[-int(.05*sr):]*=np.linspace(1,0,int(.05*sr))
w=int(.012*sr); L=mix.copy(); R_=mix.copy(); m2=(M*duck*cut*.62); R_[w:]+=.35*m2[:-w]*1; L-=.0; 
R_-=.15*m2; st=np.stack([L,R_],1); st=st/max(1,np.abs(st).max()/.95); sf.write("build/mix.wav",st,sr)
B=M*duck*cut*.62+X*(.35+.65*duck)*.66
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for k in T:
    if k!="END": a,b=[int(q*sr) for q in T[k]]; print(k,"voice",round(db(V[a:b]*.95),1),"bed",round(db(B[a:b]),1),"mid",round(db(bp(B[a:b],500,4000)),1),end=" | ")
