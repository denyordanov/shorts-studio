import sys; sys.path[:0]=["."]
from snd import *
m=Mix("010_quicksand",.8); g,e=m.g,m.e
B=g("A1"); ch=[(0,2.2,[50,57,62,65],900),(2.2,3.8,[50,56,59,65],700)]
pr_=[[55,62,67,71],[52,59,64,67],[48,55,60,64],[50,57,62,66]]; t=B
while t<g("D1")-.1: k=int((t-B)/2.4)%4; ch.append((t,min(t+2.4,g("D1")),pr_[k],1500)); t+=2.4
ch+=[(g("D1"),g("D2"),[45,52,57,60],800),(g("D2"),m.END,[41,48,53,56],700)]
m.pads(ch,a=.16); m.beat(B,g("D1")-.1,100,ch,kick=.2,arp=.05); m.beat(g("D2"),m.END-.3,120,ch,kick=.24,arp=.05,hat=.02)
def surf(a,b,v): d=b-a; n=bp(m.noise(d),350,2600); u=np.linspace(0,1,len(n)); m.add(a,n*(.5+.5*np.sin(2*np.pi*.28*u*d-1))*np.clip(u*d*3,0,1)*np.clip((1-u)*d*3,0,1),v)
surf(0,2.2,.10); surf(B,g("B1"),.05); surf(g("C1"),g("D1"),.05); surf(g("D1"),m.END,.14)
def squelch(at,v=.3,d=.5,f=160): t=tn(d); m.add(at,np.sin(2*np.pi*(f*t+190*t*t+6*np.sin(2*np.pi*11*t)))*np.sin(np.pi*t/d),v); m.add(at,bp(m.noise(d),250,1500)*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*17*t)),v*1.1)
m.thud(0,.9); m.add(0,bp(m.noise(.7),350,3500)*ex(.7,6),.5); squelch(.3,.3,.9); squelch(1.3,.18,.6,120)
# old film: projector ticks, sting, bubbles
a=g("H2"); [m.click(a+i*.06,.10,1500,4000) for i in range(24)]; m.add(a,bp(m.noise(1.5),3000,7000),.02)
for f in(220,311,370): t=tn(1.3); m.add(a+.55,np.sign(np.sin(2*np.pi*f*t))*ex(1.3,2.5),.035)
[m.pop(a+.7+i*.15,260+i*60,.14) for i in range(4)]
a=g("A1"); m.ding(a,784,.07); m.pop(a+.1,500,.15); m.click(a+.6,.2); [m.pop(a+2+i*.16,420+i*160,.14) for i in range(2)]; m.pop(a+4.2,650,.2); t=tn(.3); m.add(a+4.3,np.sign(np.sin(2*np.pi*(760*t-500*t*t)))*np.sin(np.pi*t/.3),.05)
a=g("A2"); [squelch(a+.5+i*.5,.12,.4,140+20*i) for i in range(3)]; m.whoosh(a+2.1,.6,.35,200,2500); m.thud(a+2.7,.6); [m.click(a+2.75+i*.16,.14*(1-i*.12),700,2500) for i in range(6)]; t=tn(.35); m.add(a+3.1,(np.sign(np.sin(2*np.pi*392*t))+np.sign(np.sin(2*np.pi*494*t)))*np.clip((.35-t)*12,0,1),.035)
a=g("B1"); m.thud(a+.45,.3)
for q in(1.0,2.0): squelch(a+q,.16,.5); t=tn(.3); m.add(a+q+.62,np.sin(2*np.pi*(330*t+900*t*t))*np.sin(np.pi*t/.3),.13)
m.ding(a+2.9,1175,.06)
a=g("B2"); m.count(a+.1,35,.03,380,14,.035); m.whoosh(a+2.5,.6,.3); m.ding(a+3.05,988,.08)
a=g("C1"); m.whoosh(a+1.1,.7,.25,200,1500); m.ding(a+1.0,784,.06); m.ding(a+2.1,880,.06); [squelch(a+2.4+i*.42,.10,.35,180) for i in range(5)]; [m.pop(a+3.3+i*.1,500+(i*137)%500,.05) for i in range(12)]; m.pop(a+4.6,400,.25); m.ding(a+4.9,1318,.08); m.ding(a+5.0,1568,.06)
a=g("D1"); m.whoosh(a+.9,1.2,.35,150,1500)
for i,q in enumerate((1.5,1.9,2.2)): t=tn(.26); m.add(a+q,np.sin(2*np.pi*(1500*t-1500*t*t)+2*np.sin(2*np.pi*40*t))*np.sin(np.pi*t/.26),.05)
a=g("D2"); m.boom(a,.55); m.whoosh(a+.1,1.6,.55,150,2200)
a=g("E1"); [m.pop(a+.2+i*.13,300+70*(i%2),.06) for i in range(12)]; [m.add(a+1.5+q,np.sign(np.sin(2*np.pi*(620*tn(.13)-900*tn(.13)**2)))*ex(.13,9),.07) for q in(0,.2)]
m.out()
