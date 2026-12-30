import sys; sys.path[:0]=["."]
from snd import *
m=Mix("007_sun_out",.75); g,e=m.g,m.e; D=g("A1")+.62
ch=[(0,1.2,[45,52,57],600),(1.2,D,[60,64,67,72,76],1900),(D,10.3,[40,47,52],280),(10.3,13.5,[50,57,62,65],700),(13.5,17.1,[46,53,58,62],800),(17.1,23.5,[45,52,57,60],1000),(23.5,28.3,[41,48,53,56],450),(28.3,33.1,[53,60,65,69,72],1300),(33.1,41.3,[48,55,60,64],800),(41.3,47.7,[53,60,65,69,76],1600),(47.7,53.2,[50,57,62,65],700),(53.2,57.1,[60,64,67,72,76],1900)]
m.pads(ch,a=.18); m.beat(1.3,D-.05,104,ch,kick=.16,arp=.06); m.beat(13.6,23.4,104,ch,kick=.2); m.beat(28.4,52.8,104,ch,kick=.18); m.beat(53.3,m.END-.75,104,ch,kick=.12,arp=.06)
def birds(a,b):
    while a<b: f=m.r.uniform(2600,4200); t=tn(.09); [m.add(a+q*.12,np.sin(2*np.pi*(f*t+m.r.uniform(-4000,6000)*t*t))*np.sin(np.pi*t/.09),.028) for q in range(int(m.r.integers(2,5)))]; a+=m.r.uniform(.35,.8)
t=tn(.45); m.add(0,np.sin(2*np.pi*70*t)*np.clip(t*8,0,1)*.5+lp(m.noise(.45),500)*.6,.4); m.pop(.5,900,.3); m.boom(.56,.9); m.whoosh(.55,.7,.4,200,3000); m.pop(1.28,600,.15); birds(1.4,D-.15)
[m.click(i,.13) for i in np.arange(1.4,D-.2,.5)]; m.click(D-.02,.9,700,4000); m.thud(D,.8); d=2.6; m.wind(D+.3,g("A2"),.4,.6,150,600,.2); [m.add(D+1.0+i*.21,np.sin(2*np.pi*4300*tn(.12))*(np.sin(2*np.pi*40*tn(.12))>0)*.6,.02) for i in range(8)]; m.click(g("A1")+1.62,.35); m.add(g("A1")+1.62,np.sign(np.sin(2*np.pi*100*tn(1.2)))*.4,.03)
a=g("A2"); m.ding(a+.05,784,.07,2); m.click(a+.8,.8,700,4000); t=tn(.7); m.add(a+.82,np.sin(2*np.pi*(700*t-330*t*t))*ex(.7,4),.09); m.whoosh(a+1.6,.4,.3); [m.ding(a+1.95+i*.05,f,.05,1.4) for i,f in enumerate((1568,2093,2637))]
a=g("A3"); m.count(a+.2,26,.084,420,14,.05); m.click(a+2.5,.8,700,4000); m.boom(a+2.52,.5)
a=g("B1"); m.whoosh(a,1.6,.2,150,900); t=tn(.5); m.add(a+1.7,np.sin(2*np.pi*(1400*t-1000*t*t))*ex(.5,8),.16); m.click(a+1.75,.6); m.boom(a+1.78,.7); m.whoosh(a+1.75,1.2,.5); d=g("C1")-(a+2); m.wind(a+2,g("C1"),.5,1.3,300,2600,.2)
a=g("C1"); m.wind(a,g("C2"),1.0,1.5,350,2400,.26); [m.click(a+.8+i*.06,.10,1500,4000) for i in range(55)]; t=tn(1.5); m.add(a+.3,np.sin(2*np.pi*(760*t-170*t*t))*np.sin(np.pi*t/1.5),.05); t=tn(1.2); m.add(a+2.7,np.sin(2*np.pi*(480*t-150*t*t))*np.sin(np.pi*t/1.2),.07); m.boom(a+3.9,.4)
a=g("C2"); [m.pop(a+.4+i*.24+m.r.uniform(0,.08),m.r.uniform(300,520),.06) for i in range(17)]; m.count(a+1.6,30,.085,360,16,.04); m.ding(a+4.2,1175,.07); m.wind(a,g("D1"),.5,.4,250,900,.14)
a=g("D1"); [m.add(a+.3+q,bp(m.noise(.4),900,5000)*ex(.4,14)*(m.r.random(int(.4*sr))>.6),.4) for q in(0,.22,.5,.8,1.0)]; m.thud(a+1.5,.5); m.whoosh(a+2.0,.9,.45,200,1800); m.add(a+2.8,lp(m.noise(.4),700)*ex(.4,10),.5); m.count(a+4.6,34,.08,300,14,.045); m.ding(a+7.4,1318,.07)
a=g("D2"); d=5.8; m.add(a,lp(m.noise(d),240)*np.clip(tn(d)*2,0,1)*np.clip((d-tn(d))*3,0,1),.5); [m.pop(a+.3+i*.19+m.r.uniform(0,.08),m.r.uniform(200,420),.07) for i in range(28)]; m.count(a+1.6,18,.075,420,20,.05); m.ding(a+3.0,1046,.08)
a=g("E1"); d=5.2; m.add(a,lp(m.noise(d),300)*np.clip(tn(d)*2,0,1)*np.clip((d-tn(d))*3,0,1),.4); [m.pop(a+.5+i*.12,480+i*110,.14) for i in range(5)]; m.pop(a+3.5,340,.25); m.pop(a+3.62,520,.2)
a=g("E2"); birds(a,END-.7) if 0 else birds(a,m.END-.8); m.ding(a+.05,1568,.05); [m.click(a+.3+i*.5,.16) for i in range(5)]; m.whoosh(m.END-.85,.85,.6,200,2600)
m.out()
