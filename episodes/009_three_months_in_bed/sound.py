import sys; sys.path[:0]=["."]
from snd import *
m=Mix("009_three_months_in_bed",.7); g,e=m.g,m.e
ch=[(0,2.8,[53,60,65,69,72],1500),(2.8,7.8,[55,62,67,71,74],1500),(7.8,11.9,[52,59,64,67],700),(11.9,18.3,[53,60,65,69,72],1700),(18.3,25.3,[50,57,62,65],1000),(25.3,28.6,[48,55,60,64,67,71],1700),(28.6,34,[53,60,65,69],1000),(34,37.7,[46,53,58,62],800),(37.7,42.1,[45,52,57,60],650),(42.1,46.5,[44,51,56,60],650),(46.5,51.1,[55,62,67,71,74],2100),(51.1,53.7,[53,60,65,69,72],1300),(53.7,56,[48,55,60,64,67],800)]
m.pads(ch,a=.17); m.beat(1.1,37.4,98,ch,kick=.2,arp=.06); m.beat(42.2,45.3,98,ch,kick=.2,arp=.03); m.beat(46.5,53.5,122,ch,kick=.24,arp=.06)
def spring(at,v=.14,f=150): t=tn(.6); m.add(at,np.sin(2*np.pi*(f*t)+6*np.sin(2*np.pi*13*t)*ex(.6,4))*ex(.6,6),v)
m.whoosh(0,.36,.5); m.thud(.34,1.0); spring(.36,.2); m.add(.36,lp(m.noise(.5),900)*ex(.5,8),.4); m.whoosh(.62,.45,.4,300,2500); [m.click(1.15+i*.075,.16) for i in range(21)]
a=g("H2"); t=tn(.5); m.add(a+.5,np.sin(2*np.pi*(260*t-120*t*t))*np.sin(np.pi*t/.5),.10); [m.ding(a+.95+i*.085,2093+m.r.integers(0,5)*160,.035,.4) for i in range(21)]; m.ding(a+2.75,1318,.09); m.pop(a+2.65,400,.15)
a=g("A1"); [m.add(a+.1+i*.5,np.sin(2*np.pi*(120+30*np.sin(2*np.pi*9*tn(.35)))*tn(.35))*np.sin(np.pi*tn(.35)/.35),.09) for i in range(3)]; t=tn(2.1); m.add(a+1.2,np.sin(2*np.pi*(170*t+60*t*t)+3*np.sin(2*np.pi*17*t))*np.sin(np.pi*t/2.1),.11); [m.click(a+1.3+i*.19,.2,900,3000) for i in range(11)]; m.ding(a+3.35,1568,.07)
a=g("A2"); t=tn(1.1); m.add(a+.2,np.sin(2*np.pi*(200*t+260*t*t))*np.sin(np.pi*t/1.1)*(1+.4*np.sin(2*np.pi*22*t)),.13); m.pop(a+1.3,260,.3); t=tn(1.0); m.add(a+1.4,np.sin(2*np.pi*(900*t-330*t*t))*np.sin(np.pi*t),.09); m.pop(a+3.7,520,.25)
for q in(3.95,4.2): t=tn(.18); m.add(a+q,(((np.cumsum(520-600*t)/sr)%1)-.5)*np.sin(np.pi*t/.18),.10)
a=g("B1"); 
for i,q in enumerate((2.15,2.95,3.65)): m.whoosh(a+q,.7,.3,400,3000); m.thud(a+q+.74,.8); m.add(a+q+.75,(np.sin(2*np.pi*310*tn(.5))+.6*np.sin(2*np.pi*733*tn(.5)))*ex(.5,9),.13)
m.count(a+4.85,14,.07,620,-24,.06); m.ding(a+5.9,440,.09,1.6)
a=g("B2"); d=3.2; n=m.noise(d); u=tn(d)[:len(n)]; m.add(a,bp(n,250,1800)*(.5+.5*np.sin(2*np.pi*.45*u-1))*np.clip((d-u)*3,0,1),.10); [m.add(a+.2+q+z,np.sin(2*np.pi*52*tn(.2))*ex(.2,17),.4*(1-q/5)) for q in(0,.55,1.25,2.1) for z in(0,.16)]; [m.add(a+.4+i*.32,np.sin(2*np.pi*hz(n_)*tn(.7))*ex(.7,6),.06) for i,n_ in enumerate((67,71,74,79,76,74,71))]; t=tn(1.8); m.add(a+.5,np.sin(2*np.pi*(520*t-110*t*t))*np.sin(np.pi*t/1.8),.04)
a=g("C1"); [(m.thud(a+.4+i*.13,.4),spring(a+.42+i*.13,.05,130+i*22)) for i in range(5)]; [m.add(a+1.4+i*1.15,lp(m.noise(.8),380)*np.sin(np.pi*np.linspace(0,1,int(.8*sr)))**2,.5) for i in range(3)]; m.count(a+3.0,20,.08,380,18,.045)
a=g("C2"); t=tn(.9); m.add(a+.35,np.sin(2*np.pi*(700*t-330*t*t))*np.sin(np.pi*t/.9),.13); m.thud(a+1.2,.9); t=tn(.8); m.add(a+1.35,np.sin(2*np.pi*(620*t-120*t*t))*np.sin(np.pi*t/.8),.10); m.pop(a+2.15,420,.2)
a=g("D1"); m.boom(a-.03,.4); spring(a+.75,.12); m.whoosh(a+.75,.7,.25); [m.thud(a+q,.5) for q in(1.45,1.65)]; t=tn(1.9); m.add(a+1.9,np.sin(2*np.pi*(420*t-85*t*t)+2*np.sin(2*np.pi*4*t))*np.sin(np.pi*t/1.9),.10); m.add(a+1.9,lp(m.noise(1.7),500)*np.sin(np.pi*np.linspace(0,1,int(1.7*sr))),.5); [m.ding(a+3.0+i*.2,1760+(i%3)*260,.03,.6) for i in range(5)]
a=g("D2"); q=a+.1; pu=150
while q<g("E1")-.15: pr_=np.clip((q-a-2.45)/.6,0,1); m.add(q,np.sin(2*np.pi*(1000 if pr_<.5 else 780)*tn(.07))*np.sin(np.pi*tn(.07)/.07),.09); q+=60/(150-80*pr_)
m.add(a+2.9,np.sin(2*np.pi*(300*tn(.5)-250*tn(.5)**2))*np.sin(np.pi*tn(.5)/.5),.14); m.thud(a+3.1,.7)
a=g("E1"); [m.add(a+.2+i*.143,lp(m.noise(.09),900)*ex(.09,30),.45) for i in range(29)]; [m.pop(a+3.0+i*.08,620+i*110,.14) for i in range(5)]; [m.ding(a+3.45+i*.06,f,.06,1.3) for i,f in enumerate((1046,1318,1568,2093))]
a=g("E2"); [m.add(a+.9+i*.05,np.sin(2*np.pi*(2350 if i%2 else 2700)*tn(.05))*ex(.05,40),.06) for i in range(34)]; m.whoosh(a+.7,.5,.2); t=tn(.5); m.add(a+1.75,np.sin(2*np.pi*(240*t-160*t*t))*np.sin(np.pi*t/.5),.13)
a=g("E3"); m.click(a-.12,.5); m.whoosh(a-.02,.45,.5,250,2200); m.add(a+.35,lp(m.noise(.4),700)*ex(.4,9),.4); [m.add(a+.6+i*.65,lp(m.noise(.55),330)*np.sin(np.pi*np.linspace(0,1,int(.55*sr)))**2*(1+.5*np.sin(2*np.pi*28*tn(.55)[:int(.55*sr)])),.7) for i in range(2)]
m.out()
