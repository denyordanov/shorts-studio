import sys; sys.path[:0]=["."]
from snd import *
m=Mix("002_hole_through_earth",.55); g,e=m.g,m.e
ch=[(0,2.8,[60,64,67,72],1100),(2.8,8.5,[57,64,69,72]),(8.5,17.3,[53,60,65,69]),(17.3,22.2,[50,57,62,65]),(22.2,29.6,[45,52,57,60]),(29.6,35.6,[46,53,58,62]),(35.6,38.3,[48,55,60,64,67],1500),(38.3,44,[45,52,57,60]),(44,47.3,[41,53,57,60],1000),(47.3,48.9,[53,60,65,69,76],2200),(48.9,55.1,[50,57,62,65]),(55.1,57.7,[52,58,62]),(57.7,61.3,[45,52,57,60])]
m.pads(ch); m.beat(2.8,47.2,112,ch); m.beat(48.9,57.6,112,ch)
m.whoosh(0,.9,.3,500,4000); m.pop(.05,520,.12); m.whoosh(1.15,1.2,.5,200,2600); m.wind(1.3,2.85,.3,1.2)
m.whoosh(g("H2")-.1,.6,.3); m.thud(g("H2")+1.0,.6); m.whoosh(g("H3"),.7,.25); m.ding(g("H3")+.75); m.whoosh(g("H3")+.9,1.1,.3); m.add(g("H3")+2.05,bp(m.noise(.9),500,5000)*ex(.9,5),.4); m.pop(g("H3")+2.1,300,.2)
m.count(g("A1")+1.2,20,.095,500,25); [m.add(g("A1")+.1+i*.28,bp(m.noise(.2),120,700)*ex(.2,12),.35) for i in range(11)]; m.whoosh(g("A1")+3.2,.8,.25); m.ding(g("A1")+4.1,1046); m.whoosh(g("A2")-.1,1.4,.45,150,2500); m.pop(g("A2")+1.4,900,.15)
h=g("B1")+3.55; m.wind(g("B1"),h,.4,1.4); m.thud(h,1.1); m.boom(h,.5); [m.click(h+.1+i*.07,.2,400,2500) for i in range(9)]; m.whoosh(g("B1")+.3,.4,.2)
b=g("B2"); [m.click(b+i*.42,.12,900,2500) for i in range(4)]; m.whoosh(b+1.55,2.9,.35,900,4500); t=tn(.5); [m.add(b+4.6+o,sum(a*np.sin(2*np.pi*f*t)*ex(.5,k) for f,a,k in((620,1,14),(1490,.6,20),(2870,.4,30))),.35) for o in(0,.13,.24)]; m.thud(b+4.78,.7)
c=g("C1"); m.wind(c,c+3.4,1.2,.1); d=g("C2")+.9-(c+1.8); w=lp(m.noise(d),380); u=np.linspace(0,1,len(w)); m.add(c+1.8,w*np.clip(u*3,0,1)*np.clip((1-u)*12,0,1),.5)
for i in range(26): at=c+2.4+m.r.uniform(0,4.2); f=m.r.uniform(250,700); t=tn(.09); m.add(at,np.sin(2*np.pi*f*t*(1+t*8))*np.sin(np.pi*t/.09),.08)
for k in(.95,1.45): [m.add(g("C2")+k+i*.05,np.sign(np.sin(2*np.pi*f*tn(.09)))*ex(.09,22),.05) for i,f in enumerate((660,880,1320))]
m.whoosh(g("D1")-.15,.6,.45); m.wind(g("D1"),g("D3")-.1,.4,2.0,300,2600,.2); d=g("D3")-g("D1"); t=tn(d); m.add(g("D1"),lp((np.cumsum(60+170*(t/d)**2)/sr)%1-.5,700)*np.clip(t/1.5,0,1)*np.clip((d-t)*6,0,1),.13)
m.boom(g("D3")-.05,.5); [m.ding(g("D3")+.05+i*.13,f,.05,1.6) for i,f in enumerate((1046,1318,1568,2093))]
m.wind(g("E1"),g("E1")+4.7,1.4,.1); m.whoosh(g("E1")+1.5,1.8,.3); m.ding(g("E1")+4.75,1568,.09)
d=m.g("E1")+4.8; [m.add(d+i*1.3,bp(m.noise(1.3),350,900)*np.sin(np.pi*np.linspace(0,1,int(1.3*sr))),.12) for i in range(3)]
q=g("E2"); m.thud(q+.5,.5); [m.click(q+.35+i*.25,.3,1500,3500) for i in range(7)]; [m.add(q+1.2+m.r.uniform(0,1.2),bp(m.noise(.12),600,3000)*ex(.12,30),.2) for _ in range(12)]
z=g("E3"); m.whoosh(z-.05,1.0,.6,200,3000); m.boom(z,.6); m.wind(z,m.END,.6,1.8,250,2200,.22); m.count(z+.9,22,.06,400,45)
m.out()
