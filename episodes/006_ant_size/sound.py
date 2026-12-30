import sys; sys.path[:0]=["."]
from snd import *
m=Mix("006_ant_size",.9); g,e=m.g,m.e; HIT=g("B2")+.15
ch=[(0,1.75,[60,64,67,72,76],1400),(1.75,9.2,[53,60,65,69,72],1700),(9.2,14.5,[55,62,67,71,74],2000),(14.5,HIT,[45,52,57],450),(HIT,20.6,[50,57,62,65],600),(20.6,25.7,[46,53,58,62],800),(25.7,31.5,[45,52,57,60],900),(31.5,35.6,[52,58,62,67],500),(35.6,40.4,[50,57,62,65],1000),(40.4,42,[53,60,65,69],1300),(42,46.6,[45,51,56],350)]
m.pads(ch,a=.17); m.beat(1.8,14.4,116,ch,kick=.24); m.beat(HIT,41.7,116,ch,kick=.2)
m.pop(.03,600,.16); t=tn(.95); m.add(.42,np.sin(2*np.pi*(1300*t-560*t*t))*np.sin(np.pi*t/.95)**.6,.13); m.whoosh(.45,.9,.35); [m.add(.9+i*.045,np.sin(2*np.pi*(2350 if i%2 else 2700)*tn(.05))*ex(.05,40),.06) for i in range(18)]; m.pop(1.27,500,.2)
a=g("H2"); m.whoosh(a-.05,.6,.4); m.wind(a+.4,g("H3")+3.2,.7,.35,300,1800,.2); [m.whoosh(a+.9+i*1.16,.9,.15,500,2500) for i in range(5)]; L=g("H3")+3.35; m.pop(L,260,.18); m.add(L,bp(m.noise(.12),300,1500)*ex(.12,30),.2); [m.click(L+.15+i*.2,.2,500,2000) for i in range(3)]; m.ding(L+.05,1568,.08)
a=g("A1"); m.boom(a-.05,.4); [m.pop(a+.9+3.0*(n/100)**.8,360+n*8+m.r.uniform(-30,30),.055) for n in range(2,101,2)]; m.thud(a+3.95,.8); [m.ding(a+3.98+i*.06,f,.07,1.3) for i,f in enumerate((784,988,1175,1568))]
a=g("B1"); m.boom(a-.05,.6); [m.add(a+m.r.uniform(.2,1.6),np.sin(2*np.pi*m.r.uniform(90,170)*tn(.25))*ex(.25,14),.16) for _ in range(9)]; d=2.0; m.add(a,lp(m.noise(d),500)*np.linspace(.3,1,int(d*sr)),.22); t=tn(.8); m.add(HIT-.8,np.sin(2*np.pi*(700*t-330*t*t))*np.clip(t*2,0,1),.13); m.boom(HIT,.95); m.add(HIT,bp(m.noise(.9),200,3500)*ex(.9,5),.5)
d=g("B3")-HIT; n=lp(m.noise(d),350); m.add(HIT,n*np.clip((d-tn(d)[:len(n)])*5,0,1),.45)
for _ in range(26): f=m.r.uniform(220,650); t=tn(.1); m.add(HIT+.3+m.r.uniform(0,d-.6),np.sin(2*np.pi*f*t*(1+t*8))*np.sin(np.pi*t/.1),.08)
t=tn(.5); m.add(HIT+2.45,np.sin(2*np.pi*(260*t-190*t*t))*np.sin(np.pi*t/.5),.25)
a=g("B3"); m.whoosh(a-.05,.4,.25); [m.ding(a+.4+i*.55,m.r.choice([1175,1397,1568]),.03,.8) for i in range(3)]; m.whoosh(a+1.65,.6,.45); m.wind(a+1.9,g("C1"),.7,.5,250,900,.25); m.thud(a+2.3,.7)
a=g("C1"); m.wind(a,a+2.7,.9,.7,600,3800,.18); [m.click(a+.7+i*.055,.13,1500,4000) for i in range(34)]; t=tn(2.4); m.add(a+.2,np.sin(2*np.pi*(620*t-95*t*t))*np.sin(np.pi*t/2.4),.05); m.pop(a+2.7,420,.2)
for i in range(9): at=a+3.0+i*.27; m.add(at,bp(m.noise(.11),700,5200)*ex(.11,26)*(m.r.random(int(.11*sr))>.45),.38)
a=g("C2"); t=tn(1.0); m.add(a,np.sin(2*np.pi*(500*t-180*t*t)+5*np.sin(2*np.pi*5*t))*np.sin(np.pi*t),.08); m.whoosh(a+1.5,.35,.25,150,900); m.pop(a+1.95,240,.15)
a=g("D1"); m.thud(a-.02,.8)
for q in(.45,1.15): t=tn(.6); m.add(a+q,np.sin(2*np.pi*(1500*t)+4*np.sin(2*np.pi*9*t))*np.sin(np.pi*t/.6),.05)
t=tn(1.2); m.add(a+1.4,np.sin(2*np.pi*(900*t+4600*t*t))*np.sin(np.pi*t/1.2),.045); m.ding(a+2.6,2093,.06); m.thud(a+3.8,.75)
a=g("D2"); m.pop(a+.35,340,.2); t=tn(.35); m.add(a+.45,np.sin(2*np.pi*(240*t+420*t*t))*np.sin(np.pi*t/.35),.16); t=tn(.8); m.add(a+1.1,lp(m.noise(.8),300)*np.sin(np.pi*t/.8)*(1+.6*np.sin(2*np.pi*26*t)),.5)
a=g("E1"); [m.add(a+i*1.0+q,np.sin(2*np.pi*46*tn(.22))*ex(.22,16),.5) for i in range(4) for q in(0,.18)]; m.boom(a+.78,.7); [m.ding(a+.8,f,.05,2) for f in(622,880,932)]
d=m.END-(a+1.3); t=tn(d); m.add(a+1.3,lp(m.noise(d),420)[:len(t)]*(.5+.5*np.sign(np.sin(2*np.pi*25*t))*.8)*(.55+.45*np.sin(2*np.pi*.55*t))*np.clip(t*2,0,1),.75); m.boom(e("E1")+.15,.8); m.whoosh(m.END-.42,.4,.6,400,4000)
m.out(cut=m.END-.12)
