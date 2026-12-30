import sys; sys.path[:0]=["."]
from snd import *
m=Mix("004_no_suit",.65); g,e=m.g,m.e
ch=[(0,2.7,[45,57,60],500),(2.7,5,[57,64,69,72,76],1500),(5,10.4,[53,60,65,69,72],1300),(10.4,15.4,[50,57,62,65]),(15.4,20,[52,58,62,67]),(20,26.5,[48,55,60,63],450),(26.5,34.8,[50,57,60,65]),(34.8,36.7,[53,60,65,69,76],2000),(36.7,39,[45,52,57],350),(39,44.9,[53,60,64,69,72],1500),(44.9,50.2,[57,64,69,72],1200),(50.2,57.4,[50,57,62,65]),(57.4,60.9,[53,60,65,69,76],1500),(60.9,63,[57,64,69,73,76],2000)]
m.pads(ch,a=.18); m.beat(5,36.6,96,ch,kick=.2); m.beat(39,57.2,96,ch,kick=.2)
def alarm(a,b,p=.45,v=.05):
    while a<b: [m.add(a+q,np.sign(np.sin(2*np.pi*f*tn(.16)))*np.sin(np.pi*np.linspace(0,1,int(.16*sr))),v) for q,f in((0,620),(.17,470))]; a+=p*2
alarm(.05,1.5); m.thud(.12,.8); m.whoosh(.18,.5,.4,200,1800); m.wind(.35,2.0,1.6,.1,300,3500,.3); m.whoosh(1.1,.8,.6); m.boom(1.15,.4)
u=g("H2"); m.boom(u-.05,.35); [m.ding(u+.12+i*.05,f,.06,.7) for i,f in enumerate((2093,2637,3136))]; m.pop(u+1.15,200,.2); m.boom(u+1.15,.3); [m.click(u+q,.3,900,3500) for q in(.45,.52,1.6,1.67)]
u=g("A1"); m.whoosh(u-.1,.5,.3); m.ding(u+.75,1046,.08); [m.pop(u+1+i*.31+m.r.uniform(0,.1),m.r.uniform(260,420),.05) for i in range(13)]
u=g("A2"); [m.pop(u+q,520,.12) for q in(.05,.75)]; t=tn(1.35); m.add(u+1.55,np.sin(2*np.pi*(180*t+190*t*t))*np.clip(t*3,0,1)*(.7+.3*np.sin(2*np.pi*24*t)),.10); m.thud(u+2.95,1.0); m.add(u+2.95,m.noise(.25)*ex(.25,28),.35); m.whoosh(u+3.0,.9,.3,600,4000)
u=g("B1"); m.pop(u+.05,300,.15); [m.pop(u+.6+m.r.uniform(0,3.6),m.r.uniform(700,2200),.045) for _ in range(75)]; n=m.noise(3.4); m.add(u+.8,hp(n,5000)*np.clip(tn(3.4)*2,0,1)*np.clip((3.4-tn(3.4))*4,0,1),.03)
u=g("B2"); d=6.1; m.add(u,lp(m.noise(d),160)*np.clip(tn(d)*4,0,1),.5); m.click(u+1.2,.5,700,3000); m.add(u+1.22,bp(m.noise(2.8),1500,7000)*ex(2.8,1.1),.16); alarm(u+1.5,u+5.6,.5,.03); m.whoosh(u+3.7,.9,.25,150,900); m.thud(u+4.55,1.0)
u=g("C1"); t=tn(1.35); m.add(u+.1,np.sin(2*np.pi*(120*t+60*t*t)+3*np.sin(2*np.pi*9*t))*np.sin(np.pi*t/1.35),.12); m.whoosh(u+1.45,.35,.3); m.wind(u+1.55,u+8.2,.5,.8,250,900,.13); t=tn(1.8); m.add(u+5.45,np.sin(2*np.pi*(110*t+50*t*t)+4*np.sin(2*np.pi*11*t))*np.clip(t*3,0,1)*np.clip((1.8-t)*5,0,1),.13)
u=g("C2"); m.whoosh(u-.05,.8,.5); m.wind(u,u+1.9,.8,2.0,300,3000,.24)
u=g("D1"); a=u
for i in range(3): [m.add(u+i*.75+q,np.sin(2*np.pi*(44*tn(.22)+1.3*(1-np.exp(-tn(.22)*30))))*ex(.22,16),.5-.1*i) for q in(0,.17)]
t=tn(2.1); m.add(u,np.sin(2*np.pi*(700*t-120*t*t))*np.clip(t*2,0,1)*np.clip((2.1-t)*2,0,1),.03)
u=g("D2"); m.whoosh(u+.35,.9,.3); m.thud(u+1.25,.5); m.count(u+1.3,18,.1,420,22,.045); m.thud(u+3.15,.7); m.add(u+3.2,bp(m.noise(.8),1500,6000)*ex(.8,4),.12); m.pop(u+3.4,700,.15); [m.ding(u+3.45+i*.08,f,.07) for i,f in enumerate((784,988,1318))]
u=g("E1"); [m.whoosh(u+.1+i*.76,.5,.16,400,2500) for i in range(6)]; m.count(u+1.2,22,.1,380,30,.05); m.ding(u+3.45,1318,.08)
u=g("E2"); [m.click(u+.7+i*.05,.15) for i in range(3)]; m.whoosh(u+.7,1.4,.15,500,2000); d=2.5; n=m.noise(d); v=np.linspace(0,1,len(n)); m.add(u+4.3,(bp(n,200,1400)+.5*bp(m.noise(d),1500,5000)*(m.r.random(len(n))>.5))*np.sin(np.pi*v**.7),.36)
u=g("E3"); [m.add(u+q,np.sin(2*np.pi*4300*tn(.5))*(np.sin(2*np.pi*26*tn(.5))>0)*np.sin(np.pi*np.linspace(0,1,int(.5*sr))),.018) for q in(.0,.9,1.8,2.7,3.5)]; [m.ding(u+.35+i*.07,2093-i*70,.035,.8) for i in range(18)]; u=g("E4"); m.pop(u+.1,480,.2); m.thud(u-.05,.5); [m.ding(u+.35+i*.1,f,.07,1.4) for i,f in enumerate((1108,1318,1760))]
m.out()
