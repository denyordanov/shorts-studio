import sys; sys.path[:0]=["."]
from snd import *
m=Mix("012_tornado",.8); g,e=m.g,m.e
ch=[(0,g("A1"),[45,52,57,60],900)]; seq=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]; t=g("A1")
while t<g("B1")-.1: k=int((t-g("A1"))/2.4)%4; ch.append((t,min(t+2.4,g("B1")),seq[k],1000)); t+=2.4
ch+=[(g("B1"),g("B2"),[38,45,50,52,57],420),(g("B2"),g("B3"),[48,55,60,63],1100)]; t=g("B3"); q=[[53,60,65,69],[48,55,60,64],[46,53,58,62],[48,55,60,64]]
while t<g("C1")-.1: k=int((t-g("B3"))/1.9)%4; ch.append((t,min(t+1.9,g("C1")),q[k],1300)); t+=1.9
ch+=[(g("C1"),g("C1")+2.8,[53,60,65,69,72],1700),(g("C1")+2.8,g("D1"),[50,57,62,65,69],1600),(g("D1"),g("D2"),[45,52,57,60],700),(g("D2"),m.END,[53,60,64,69],1400)]
m.pads(ch,a=.15); m.beat(g("A1"),g("B1")-.1,112,ch,kick=.22,arp=.045); m.beat(g("B3"),g("C1")-.1,112,ch,kick=.13,arp=.06); m.beat(g("C1"),g("D1")-.1,112,ch,kick=.18,arp=.05); m.beat(g("D1"),m.END-.5,112,ch,kick=.24,arp=.03)
def roar(a,b,v,f=230): d=b-a; n=int(d*sr); u=np.linspace(0,1,n); w=(lp(m.noise(d+.01)[:n],f)*2.4+bp(m.noise(d+.01)[:n],300,1500)*.35)*(1+.35*np.sin(2*np.pi*1.7*u*d)); m.add(a,w*np.clip(u*d*5+.25,0,1)*np.clip((1-u)*d*3,0,1),v)
roar(0,g("A1"),.75); roar(g("A1"),g("A1")+3.4,.4); roar(g("A2"),g("B1"),.25); roar(g("B2"),g("B3"),.4); roar(g("D1"),m.END,.38)
def moo(at,v=.16): t=tn(.8); f=165+30*np.sin(np.pi*t/.8); m.add(at,lp(((np.cumsum(f/sr))%1-.5),900)*np.sin(np.pi*t/.8)**.5,v*1.6)
m.thud(0,.8); moo(.35); [m.whoosh(.1+i*.4,.4,.3,250,2600) for i in range(4)]; m.boom(.02,.5)
a=g("A1"); m.add(a+1.6,bp(m.noise(.7),500,5000)*ex(.7,5),.4); [m.click(a+1.6+i*.05,.25,700,3500) for i in range(9)]; m.whoosh(a+1.8,3.6,.35,200,1800); [m.pop(a+3.0+i*.62,420+i*90,.12) for i in range(4)]; m.thud(a+5.6,.8); [m.ding(a+5.9+i*.13,f,.05,.8) for i,f in enumerate((1568,1318,1568,1318))]; m.ding(a+6.35,1046,.08)
def neigh(at,v=.1): t=tn(.9); f=900-380*t/.9+70*np.sin(2*np.pi*13*t); m.add(at,np.sin(2*np.pi*np.cumsum(f)/sr+1.2*np.sin(2*np.pi*np.cumsum(f)/sr*2))*np.sin(np.pi*t/.9)**.6,v)
a=g("A2"); neigh(a+.5); m.whoosh(a+1,2.3,.25,300,2000); L=e("A2")-a; m.thud(a+L-.45,.55); [m.thud(a+L-.35+i*.11,.22) for i in range(2)]; m.ding(a+L-.2,1318,.08)
a=g("B1"); d=g("B2")-a; n=int(d*sr); u=np.linspace(0,1,n); m.add(a,bp(m.noise(d+.01)[:n],500,900)*(1+.5*np.sin(2*np.pi*.4*u*d))*np.clip(u*6,0,1)*np.clip((1-u)*8,0,1),.07)
for i in range(7): q=a+1.3+i*.85; m.add(q,bp(m.noise(.5),1500,7000)*(m.r.random(int(.5*sr))>.985)*ex(.5,5),.55); m.add(q+.05,lp(m.noise(1),160)*ex(1,3),.5)
def cluck(at,f=620,v=.13): [m.add(at+q,np.sin(2*np.pi*(f*k*tn(dd)+260*tn(dd)**2)+2*np.sin(2*np.pi*f*k*1.01*tn(dd)))*np.sin(np.pi*tn(dd)/dd),v) for q,k,dd in((0,1,.08),(.13,1.05,.08),(.27,1.5,.22))]
a=g("B2"); cluck(a+.45); cluck(a+1.0,760,.08); cluck(a+1.5,540,.1)
a=g("B3"); cluck(a+.9,640,.1); m.add(a+1.1,hp(m.noise(.95),3500)*np.clip(tn(.95)*2,.1,1),.05); m.boom(a+2.05,1.1); m.add(a+2.05,lp(m.noise(1.2),1800)*ex(1.2,5),.9); m.thud(a+2.05,1.0); t=tn(1); m.add(a+2.2,np.sin(2*np.pi*(1500*t-500*t*t))*np.clip((1-t)*3,0,1)*np.clip(t*9,0,1),.05); m.thud(a+4.85,.35); m.pop(a+4.87,240,.2); [m.add(a+5.95+i*.28,np.sign(np.sin(2*np.pi*f*tn(.26)))*np.clip((.26-tn(.26))*10,0,1),.03) for i,f in enumerate((311,294,277))]
a=g("C1"); m.whoosh(a,2,.25,300,2200); m.wind(a,g("D1"),.5,.5,300,1500,.12); m.ding(a+.3,784,.06); m.count(a+1.7,22,.15,520,26,.03); [m.ding(a+5.0+i*.08,f,.06,1.2) for i,f in enumerate((1046,1318,1568))]
a=g("D1"); d=2.9; t=tn(d); f=430+190*np.clip(t/1.2,0,1); m.add(a,lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),1600)*np.clip(t*3,0,1)*np.clip((d-t)*2,0,1),.055); m.add(a+1.95,lp((np.cumsum(90+60*tn(.3))/sr)%1-.5,900)*np.sin(np.pi*tn(.3)/.3),.3); [m.click(a+2.45+i*.13,.22,500,2000) for i in range(5)]; m.thud(a+3.35,.8)
a=g("D2"); [m.whoosh(a+i*.55,.5,.22,500,3500) for i in range(4)]; [m.pop(a+1.2+i*.12,900+i*200,.05) for i in range(2)]
m.out()
