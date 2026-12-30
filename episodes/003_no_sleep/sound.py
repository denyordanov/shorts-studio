import sys; sys.path[:0]=["."]
from snd import *
m=Mix("003_no_sleep",.75); g,e=m.g,m.e
ch=[(0,2,[57,64,69],500),(2,7.1,[53,60,65,69,72],1200),(7.1,11.8,[50,57,62,65]),(11.8,17.1,[52,58,62,67]),(17.1,20,[57,60,64,69]),(20,22.6,[53,60,65,69,72],1700),(22.6,28.7,[45,52,57,60],500),(28.7,36.1,[50,57,62,65]),(36.1,39.7,[48,55,64,67,72],1700),(39.7,45.1,[53,60,64,69],900),(45.1,49.2,[50,57,60,65]),(49.2,55.8,[45,52,57,59]),(55.8,61.4,[44,51,56],450)]
m.pads(ch); m.beat(2,22.5,100,ch); m.beat(28.7,49,100,ch); m.beat(49.2,55.6,100,ch,arp=.03,kick=.2)
a=0
while a<m.END-.4: m.click(a,.13 if int(a*2)%2 else .19); a+=.5 if a<g("E2") else .75
m.pop(.02,260,.2); m.pop(.48,420,.1); m.whoosh(.75,.6,.25); m.boom(0,.4)
m.whoosh(g("H2")-.1,.5,.3); m.pop(g("H2")+.1,420,.18); [m.click(g("H2")+.8+i*.14,.12,3000,7000) for i in range(10)]; [m.ding(g("H2")+3.45+i*.09,f,.07) for i,f in enumerate((784,988,1175,1568))]
d=g("A2")-g("A1"); t=tn(d); f=62+9*np.sin(2*np.pi*.34*t); m.add(g("A1")-.05,lp((np.cumsum(f)/sr)%1-.5,420)*np.clip(t*5,0,1)*np.clip((d-t)*5,0,1),.24); [m.add(g("A1")+x,lp(np.sign(np.sin(2*np.pi*f*tn(.75)))+np.sign(np.sin(2*np.pi*f*1.26*tn(.75))),1500)*np.sin(np.pi*np.linspace(0,1,int(.75*sr))),.05) for x,f in((1.3,330),(3.2,300))]; m.count(g("A1")+1.4,10,.13,500,40)
for i in range(9): at=g("A2")+.6+i*.48; t=tn(.3); m.add(at,np.sin(2*np.pi*np.cumsum((420-i*9)*np.exp(-t*4)+60)/sr)*ex(.3,7),.10)
m.whoosh(g("B1")-.1,.4,.25); m.whoosh(g("B1")+1.0,.7,.3,500,5000); [m.ding(g("B1")+1.65+i*.1,f,.06) for i,f in enumerate((880,1108))]; t=tn(.2); m.add(g("B1")+1.62,np.sin(2*np.pi*(300*t+900*t*t))*np.sin(np.pi*t/.2),.12)
d=g("B3")-g("B2")+.2; n=m.noise(d); u=np.linspace(0,1,len(n)); m.add(g("B2")-.1,(bp(n,500,2200)*(1+.4*np.sin(2*np.pi*3.1*u*d))+.4*bp(m.noise(d),2500,5000))*np.clip(u*10,0,1)*np.clip((1-u)*6,0,1),.26); [m.click(g("B2")+m.r.uniform(0,2.2),.2,3000,8000) for _ in range(16)]
m.boom(g("B3"),.6); [(m.add(g("B3")+1.6+i*.34+.05,np.sin(2*np.pi*(210-i*11)*tn(.3))*ex(.3,13)+bp(m.noise(.3),900,3000)*ex(.3,60),.26)) for i in range(10)]; [m.add(g("B3")+x,np.sin(2*np.pi*(2600+400*np.sin(2*np.pi*22*tn(.12)))*tn(.12))*np.sin(np.pi*np.linspace(0,1,int(.12*sr))),.035) for x in(.2,.55,1.1,1.5,2.3)]
for i in range(6): [m.click(g("C1")+1.7+i*.62+j*.07,.26,2500,6500) for j in range(4)]
m.boom(g("C2")+.95,.35); t=tn(.7); m.add(g("C2")+1.0,np.sin(2*np.pi*np.cumsum(330*np.exp(-t*.9))/sr)*ex(.7,3),.13)
for i in range(12): at=g("C3")+i*.26; m.ding(at,[1318,1568,1760,2093,1175][i%5],.085,.5); m.click(at,.25,1500,4000)
m.count(g("C3"),28,.1,800,18,.035); [m.ding(g("C3")+2.5+i*.08,f,.09,.9) for i,f in enumerate((1046,1318,1568,2093))]
t=tn(2.2); [m.add(g("D1")+x,lp(m.noise(1.1),420)*np.sin(np.pi*np.linspace(0,1,int(1.1*sr)))**2,.30) for x in(.1,1.4,2.7)]; m.whoosh(g("D1")+2.3,2.1,.25,300,2500); [m.add(g("D1")+4.4+i*.14,np.sin(2*np.pi*(3000*tn(.1)+7000*tn(.1)**2))*np.sin(np.pi*np.linspace(0,1,int(.1*sr))),.05) for i in(0,1,3)]
m.whoosh(g("D2")-.1,.4,.25,1500,6000); m.thud(g("D2")+1.42,1.0)
d=e("E1")-g("E1"); [m.pop(g("E1")+i*.323,[620,700,560,660][i%4],.05) for i in range(int(d/.323))]; [m.add(g("E1")+1.6+i*.645,np.sin(2*np.pi*170*tn(.4))*ex(.4,8),.13) for i in range(7)]
m.boom(g("E2")-.05,.6); at=g("E2")+.2
while at<m.END-.5: [m.add(at+q,np.sin(2*np.pi*(44*tn(.22)+40*(1-np.exp(-tn(.22)*30))/30))*ex(.22,17),.5 if q==0 else .32) for q in(0,.17)]; at+=.8
d=m.END-g("E3"); t=tn(d); m.add(g("E3"),np.sin(2*np.pi*(196*t+7*t*t))*np.clip(t/2.5,0,1)*.6+np.sin(2*np.pi*(207*t+8*t*t))*np.clip(t/2.5,0,1)*.6,.07); m.boom(e("E3")+.12,.7)
m.out(cut=m.END-.35)
