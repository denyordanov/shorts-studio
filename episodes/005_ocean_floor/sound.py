import sys; sys.path[:0]=["."]
from snd import *
m=Mix("005_ocean_floor",.8); g,e=m.g,m.e
# music sinks lower and darker with depth
ch=[(0,3.7,[60,64,67,72,76],1600),(3.7,8.3,[57,64,69,72,76],1500),(8.3,15.3,[53,60,65,69],1000),(15.3,19.6,[50,57,62,65],800),(19.6,23.1,[45,52,57,60],420),(23.1,27.2,[53,60,65,69,76],1900),(27.2,33.7,[46,53,58,61],480),(33.7,40.1,[44,51,56,60],420),(40.1,43.8,[41,48,53,56],380),(43.8,48.3,[48,55,60,64],900),(48.3,54,[45,52,57,60],520),(54,60.2,[40,47,52],300),(60.2,64,[48,55,60,64,67],1500)]
m.pads(ch,a=.19); m.beat(6.3,19.5,92,ch,kick=.18); m.beat(23.2,27,92,ch,kick=.12,arp=.05); m.beat(33.8,43.7,92,ch,kick=.2,arp=.03,hat=.015); m.beat(43.9,53.8,92,ch,kick=.17)
def uw(a,b,v): d=b-a; n=lp(m.noise(d),300); u=np.linspace(0,1,len(n)); m.add(a,n*np.clip(u*d*2,0,1)*np.clip((1-u)*d*2,0,1)*(1+.3*np.sin(2*np.pi*.3*u*d)),v)
def bl(a,n,span,v=.07,f0=250,f1=700):
    for _ in range(n): f=m.r.uniform(f0,f1); t=tn(.09); m.add(a+m.r.uniform(0,span),np.sin(2*np.pi*f*t*(1+t*8))*np.sin(np.pi*t/.09),v)
d=6.3; n=m.noise(d); u=np.linspace(0,1,len(n)); m.add(0,bp(n,300,2200)*(.55+.45*np.sin(2*np.pi*.42*u*d-1)),.10)
t=tn(1.05); m.add(.15,np.sin(2*np.pi*(900*t-330*t*t))*np.sin(np.pi*t/1.05)**.5,.10); m.boom(.45,.55); m.whoosh(1.7,.9,.5,200,2600); m.add(2.5,bp(m.noise(.7),500,5000)*ex(.7,6),.35); [m.pop(g("H2")+.2+i*.16,420+i*90,.12) for i in range(3)]
uw(6.3,m.END,.28); a=g("A1"); m.add(a,bp(m.noise(.6),400,4000)*ex(.6,7),.35); bl(a,20,4.4); m.boom(a+2.0,.6); t=tn(.6); m.add(a+1.95,np.sin(2*np.pi*(520*t-330*t*t))*np.sin(np.pi*t/.6),.16); m.whoosh(a+2.0,.8,.35,150,1200)
a=g("A2"); [m.whoosh(a+i*.35,.33,.2,200,1200) for i in range(4)]; m.whoosh(a+1.5,2.4,.4,120,1500); m.pop(a+1.4,300,.18)
a=g("B1"); t=tn(1.5); m.add(a+.4,np.sin(2*np.pi*(300*t+130*t*t)+2*np.sin(2*np.pi*14*t))*np.sin(np.pi*t/1.5),.09); m.pop(a+2.35,560,.22); m.add(a+2.4,hp(m.noise(.9),4500)*ex(.9,3.5),.07); bl(a+2.4,16,.9,.05,700,1600)
a=g("B2"); m.whoosh(a,1.9,.45,100,1400); t=tn(1.4); m.add(a+1.2,np.sin(2*np.pi*(330*t-95*t*t))*np.clip((1.4-t)*2,0,1)*np.clip(t*4,0,1),.10); m.boom(a+2.45,.6)
a=g("B3"); [(m.ding(a+q,f,.08,2),m.ding(a+q+.09,f*1.5,.05,2)) for q,f in((.55,784),(.9,988),(1.25,1318))]; [m.ding(a+1.6+i*.17,m.r.choice([1568,1760,2093,2637]),.025,1) for i in range(12)]
def groan(at,d,f,v): t=tn(d); m.add(at,lp(((np.cumsum(f*(1+.12*np.sin(2*np.pi*.5*t))/sr))%1-.5),260)*np.sin(np.pi*t/d),v)
a=g("C1"); m.whoosh(a,1.9,.45,100,1100); groan(a+1.4,2.4,62,.5); groan(a+3.0,2.0,81,.35); m.thud(a+3.6,.5)
a=g("C2"); m.whoosh(a,2.0,.4,90,1000); [m.pop(a+2.0+i*.3,330+60*(i%2),.06) for i in range(8)]; m.ding(a+2.4,659,.08,2); t=tn(1.6); m.add(a+4.3,np.sin(2*np.pi*(392*t-60*t*t))*np.sin(np.pi*t/1.6),.05)
a=g("D1"); m.thud(a+.1,.7)
for i in range(12): q=a+i/11*2.6+.7; m.thud(q,.5+.02*i); m.click(q,.25,500,2500)
m.boom(a+3.35,.5)
a=g("D2"); t=tn(.35); m.add(a+.05,np.sin(2*np.pi*(620*t-780*t*t))*ex(.35,4),.2); m.thud(a+.2,.7); t=tn(.45); m.add(a+1.45,np.sin(2*np.pi*(180*t+700*t*t)+3*np.sin(2*np.pi*18*t))*np.sin(np.pi*t/.45),.18); m.pop(a+1.85,700,.2); bl(a+1.9,24,2,.05)
a=g("E1"); m.click(a+.3,.3)
for at,f,dd in((2.6,170,1.3),(4.0,230,1.2)): t=tn(dd); m.add(a+at,(np.sin(2*np.pi*(f*t+50*np.sin(2*np.pi*.6*t)/3))+.4*np.sin(4*np.pi*(f*t+50*np.sin(2*np.pi*.6*t)/3)))*np.sin(np.pi*t/dd),.22)
t=tn(1.5); m.add(a+3.75,lp(np.sign(np.sin(2*np.pi*88*t))+np.sign(np.sin(2*np.pi*131*t)),420)*np.sin(np.pi*t/1.5)**.6,.13)
a=g("E2"); [m.thud(a+.1+i*.45,.16) for i in range(7)]; [m.add(a+1+i*1.3+q,np.sin(2*np.pi*48*tn(.22))*ex(.22,16),.42) for i in range(4) for q in(0,.18)]; t=tn(4.5); m.add(a+1.4,np.sin(2*np.pi*(150*t+7*t*t))*np.clip(t/3,0,1)*np.clip((4.5-t)*4,0,1),.06)
a=g("E3"); m.click(a-.1,.45); m.boom(a,.5); m.add(a+.1,bp(m.noise(1.6),2500,8000)*(m.r.random(int(1.6*sr))>.97)*np.sin(np.pi*np.linspace(0,1,int(1.6*sr))),.5); [m.ding(a+1.75+i*.11,f,.08,1.4) for i,f in enumerate((784,988,1175))]
m.out()
