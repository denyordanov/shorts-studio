import sys; sys.path[:0]=["."]
from snd import *
m=Mix("008_lightning",.6); g,e=m.g,m.e; H=.16
ch=[(.2,4.3,[45,52,57,60],600),(4.3,7.6,[53,60,65,69,72],1400),(7.6,12.1,[57,64,69,72],1200),(12.1,16.1,[50,57,62,65],800),(16.1,21,[53,60,65,69],1100),(21,27,[46,53,58,62],700),(27,32.3,[55,62,67,70],1100),(32.3,38.7,[45,52,57,60],480),(38.7,45.3,[50,57,62,65],1000),(45.3,49.9,[53,60,65,69,72],1700),(49.9,54.2,[44,51,56],420)]
m.pads(ch,a=.17); m.beat(4.4,32.2,110,ch,kick=.24); m.beat(38.8,49.6,110,ch,kick=.24)
def crack(at,a=1.0,roll=2.6):
    m.add(at,hp(m.noise(.35),900)*ex(.35,16),.75*a); m.add(at+.03,bp(m.noise(.5),200,4000)*ex(.5,9),.7*a); m.boom(at+.02,.9*a); n=lp(m.noise(roll),170); t=tn(roll); m.add(at+.08,n*ex(roll,1.3)*(1+.6*np.sin(2*np.pi*3.1*t))*(1+.4*np.sin(2*np.pi*7.3*t+1)),2.0*a)
def zap(at,d,v=.10): t=tn(d); m.add(at,np.sign(np.sin(2*np.pi*(95+20*np.sin(2*np.pi*13*t))*t))*(m.r.random(len(t))>.35)*np.sin(np.pi*t/d)**.4*.6+hp(m.noise(d),4000)*(m.r.random(len(t))>.8)*.8,v)
def rain(a,b,v=.05): d=b-a; n=m.noise(d); u=tn(d)[:len(n)]; m.add(a,bp(n,1800,7000)*np.clip(u*4,0,1)*np.clip((d-u)*4,0,1),v)
rain(0,7.6,.055); m.add(0,np.sin(2*np.pi*(3000*tn(.16)+9000*tn(.16)**2))*tn(.16)/.16,.06); crack(H,1.0,3.2); zap(H+.05,1.6,.10); d=2.5; m.add(H+.9,hp(m.noise(d),3500)*ex(d,1.6),.05); m.count(1.55,20,.085,400,30,.05); m.pop(1.65,520,.14); m.ding(3.0,1175,.08)
a=g("H2"); [m.pop(a+.05+i*.05,420+i*40,.09) for i in range(10)]; t=tn(.35); m.add(a+1.55,np.sin(2*np.pi*(420*t-460*t*t))*np.sin(np.pi*t/.35),.12); m.thud(a+1.85,.4); [m.ding(a+1.7+i*.05,880+i*70,.03,.8) for i in range(9)]
a=g("A1"); m.click(a+.2,.5); m.click(a+.32,.8,1500,6000); zap(a+.28,.1,.12); m.ding(a+.4,2093,.1,1.6); m.whoosh(a+2.05,.4,.25); m.thud(a+2.3,.4); [m.click(a+2.5+i*.25,.14) for i in range(7)]
a=g("A2"); rain(a,g("B1"),.045); [zap(a+i*.42,.4,.07) for i in range(9)]; m.whoosh(a+.1,3.2,.2,1500,6000); m.pop(a+.5,560,.2)
a=g("B1"); rain(a,g("C1"),.045); d=1.75; t=tn(d); m.add(a+.6,hp(m.noise(d),2500)*(t/d)**1.5,.20); m.add(a+.6,np.sin(2*np.pi*(700*t+480*t*t))*(t/d)**2,.05); m.boom(a+2.35,.8); m.pop(a+2.35,190,.5); m.add(a+2.35,m.noise(.2)*ex(.2,24),.4); m.whoosh(a+2.4,.9,.45,500,4000); m.thud(a+3.15,.6); [m.thud(a+3.7+q,.3) for q in(0,.16)]
a=g("B2"); t=tn(.9); m.add(a+.45,np.sin(2*np.pi*(330*t-150*t*t))*np.sin(np.pi*t/.9),.14); [m.add(a+1.0+i*.4,np.sin(2*np.pi*(170+20*np.sin(2*np.pi*6*tn(.3)))*tn(.3))*np.sin(np.pi*tn(.3)/.3),.07) for i in range(4)]; m.thud(a+2.72,.7); m.click(a+2.74,.4); t=tn(.9); m.add(e("B2")-1.2,np.sin(2*np.pi*(200*t+190*t*t))*np.sin(np.pi*t/.9),.12); m.ding(e("B2")-.25,1318,.07)
a=g("C1"); [m.click(a+.3+1.7*(1-(1-i/46)**2),.12,2500,7000) for i in range(46)]; [m.ding(a+.4+i*.2,f,.035,1.2) for i,f in enumerate((880,1046,1318,1568,1760,2093))]; m.whoosh(a+3.2,1.4,.2,1500,6000); m.ding(a+4.6,1568,.06)
a=g("C2"); rain(a,g("D1"),.05); t=tn(.7); m.add(a+1.5,np.sin(2*np.pi*(330*t-170*t*t))*np.sin(np.pi*t/.7),.14); [m.pop(a+3.0+i*.45,300-i*30,.16) for i in range(3)]; m.ding(a+2.35,523,.07,2)
a=g("D1"); m.pop(a+.1,440,.12)
for i in range(7): crack(a+1.75+i*.22,.30 if i<6 else .6,.5 if i<6 else 1.4)
m.whoosh(a+3.35,.5,.5,300,3500); d=2.6; m.add(a+3.45,(bp(m.noise(d),300,1500)+bp(m.noise(d),2000,6000)*(m.r.random(int(d*sr))>.93)*2)*np.clip((d-tn(d))*2,0,1),.20)
def birds(a,b):
    while a<b: f=m.r.uniform(2600,4200); t=tn(.09); [m.add(a+q*.12,np.sin(2*np.pi*(f*t+m.r.uniform(-4000,6000)*t*t))*np.sin(np.pi*t/.09),.028) for q in range(int(m.r.integers(2,5)))]; a+=m.r.uniform(.3,.6)
a=g("E1"); birds(a,a+2.6); m.count(a+.5,10,.14,480,34,.06); crack(a+2.75,.85,1.8)
a=g("E2"); n=lp(m.noise(3.6),130); t=tn(3.6); m.add(a,n*(1+.7*np.sin(2*np.pi*1.7*t))*np.clip(t*3,0,1)*np.clip((3.6-t)*2,0,1),1.7); d=m.END-a-.05; t=tn(d); m.add(a,np.sin(2*np.pi*(210*t+70*t*t))*(t/d)**2,.10); m.add(m.END-.35,hp(m.noise(.33),1500)*(tn(.33)/.33)**2,.35)
m.out()
