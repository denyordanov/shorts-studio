import sys; sys.path[:0]=["."]
from snd import *
m=Mix("011_whale",.8); g,e=m.g,m.e
ch=[(0,1,[45,52,57,60],900),(1,g("A1"),[33,40,45,46],260),(g("A1"),g("A2"),[53,60,64,69],1000),(g("A2"),g("A3"),[50,57,62,65],900),(g("A3"),g("B1"),[48,55,60,64,67],1900),(g("B1"),g("B2"),[31,38,43,44],300),(g("B2"),g("C1"),[36,43,48,51],500),(g("C1"),g("C1")+3.35,[41,48,53,56],700),(g("C1")+3.35,g("C2"),[43,50,55,58],800),(g("C2"),g("C2")+2.45,[45,52,57,60],800),(g("C2")+2.45,g("D1"),[53,60,65,69,72],1600),(g("D1"),g("D2"),[51,58,63,67,70],1900),(g("D2"),m.END,[48,55,59,64,67],1700)]
m.pads(ch,a=.18); m.beat(g("A1")+.1,g("A3")-.1,96,ch,kick=.18); m.beat(g("B2"),g("C2")+2.3,88,ch,kick=.24,arp=.035,hat=.012); m.beat(g("C2")+2.5,m.END-.5,104,ch,kick=.16,arp=.05)
def uw(a,b,v): d=b-a; n=lp(m.noise(d),300); u=np.linspace(0,1,len(n)); m.add(a,n*np.clip(u*d*4,0,1)*np.clip((1-u)*d*3,0,1)*(1+.3*np.sin(2*np.pi*.3*u*d)),v)
def bl(a,n,span,v=.06,f0=250,f1=700):
    for _ in range(n): f=m.r.uniform(f0,f1); t=tn(.09); m.add(a+m.r.uniform(0,span),np.sin(2*np.pi*f*t*(1+t*8))*np.sin(np.pi*t/.09),v)
def song(at,f0,f1,d,v=.13): t=tn(d); m.add(at,(np.sin(2*np.pi*(f0*t+(f1-f0)*t*t/2/d)+.9*np.sin(2*np.pi*5*t))+.35*np.sin(4*np.pi*(f0*t+(f1-f0)*t*t/2/d)))*np.sin(np.pi*t/d)**.7,v)
# opening: rush of water, slam, heartbeat in the dark
m.add(0,bp(m.noise(1),200,2600)*np.clip(tn(1)*3+.5,0,1),.28); bl(0,14,.9); m.thud(.88,1.0); m.boom(.86,.8); uw(1,g("A1"),.35)
[m.add(1.25+i*.62+q,np.sin(2*np.pi*48*tn(.22))*ex(.22,16),.5) for i in range(3) for q in(0,.17)]; [m.click(1.35+i*1.1,.12,800,2500) for i in range(2)]
a=g("A1"); uw(a,g("A3"),.18); m.whoosh(a,1.2,.4,120,1100); song(a+1.0,210,330,1.6); song(a+3.1,300,170,1.5,.10); [m.click(a+3.9+i*.0875,.09,1500,4000) for i in range(24)]
a=g("A2"); m.whoosh(a+1.8,.8,.35,200,1600); m.thud(a+2.55,.55); m.pop(a+2.6,300,.2); t=tn(.5); m.add(a+3.6,np.sign(np.sin(2*np.pi*(190*t-70*t*t)))*np.clip((.5-t)*6,0,1),.05)
a=g("A3"); m.thud(a,.7); m.add(a,bp(m.noise(1),500,6000)*ex(1,5),.5); m.whoosh(a+.05,1.2,.4,500,4500); t=tn(1.1); m.add(a+.05,np.sin(2*np.pi*(420*t+420*t*t-300*t**3))*np.sin(np.pi*t/1.1),.12)
a=g("B1"); uw(a,g("C1"),.34); m.boom(a+.8,.8); t=tn(1.8); m.add(a+.5,lp((t*46)%1-.5,220)*np.sin(np.pi*t/1.8),.7)
a=g("B2"); [m.click(a+.3+i*.19-(i*i*.004),.3,900,3800) for i in range(14)]; m.pop(a+1.7,420,.15); m.thud(a+2.9,.5)
a=g("C1"); [(m.pop(a+.4+i*.2,300+i*90,.2),m.add(a+.4+i*.2,bp(m.noise(.3),200,1200)*ex(.3,12),.2)) for i in range(4)]; m.whoosh(a+1.6,1.3,.3,150,1300)
q=a+3.45; 
for i in range(70): m.click(q+(i/70)**1.0*2.1,.12,1500+m.r.uniform(0,1500),5500)
m.ding(q+2.2,1046,.08)
a=g("C2"); t=tn(1.5); m.add(a+.7,bp(m.noise(1.5),300,1600)*np.sin(np.pi*t/1.5)*(.6+.4*np.sin(2*np.pi*6*t)),.14); q=a+2.45; n=m.noise(4.6); u=np.linspace(0,1,len(n)); m.add(q,bp(n,350,2600)*(.5+.5*np.sin(2*np.pi*.3*u*4.6))*np.clip(u*12,0,1)*np.clip((1-u)*12,0,1),.10); m.thud(q+.55,.3); [m.ding(q+2.95+i*.07,f,.07,1.3) for i,f in enumerate((1318,1568,2093))]
a=g("D1"); m.pop(a+.05,600,.15); m.add(a+.62,hp(m.noise(.45),4000)*np.sin(np.pi*tn(.45)/.45),.16); [m.ding(a+.3+i*.16,m.r.choice([1568,1760,2093,2637]),.03,1) for i in range(7)]
a=g("D2"); [m.ding(a+.2+i*.3,m.r.choice([1568,1976,2349,2637]),.022,1) for i in range(9)]; [m.thud(a+1.6+i*.2,.15) for i in range(3)]
song(g("D3")+.1,260,390,1.5,.09); song(g("D3")+1.55,390,300,.7,.05)
m.out()
