import sys; sys.path[:0]=["."]
from snd import *
m=Mix("013_venus",.8); g,e=m.g,m.e
ch=[(0,g("A1"),[46,53,58,62],900)]; A=[[45,52,57,60,64],[41,48,53,57,60],[43,50,55,58,62],[38,45,50,53,57]]; t=g("A1")
while t<g("A2")-.1: k=int((t-g("A1"))/2.3)%4; ch.append((t,min(t+2.3,g("A2")),A[k],1200)); t+=2.3
ch+=[(g("A2"),g("A2")+2,[41,48,53,56],700),(g("A2")+2,g("A3"),[36,43,48,51],380)]; t=g("A3"); B=[[48,55,60,63],[44,51,56,60],[46,53,58,62],[43,50,55,58]]
while t<g("B1")-.1: k=int((t-g("A3"))/2.2)%4; ch.append((t,min(t+2.2,g("B1")),B[k],1000)); t+=2.2
q=g("B1")+2.6; ch+=[(g("B1"),q,[45,52,57,61],900),(q,q+1.3,[48,55,60,64,67],2100),(q+1.3,g("B2"),[53,60,65,69,72],2100)]; t=g("B2"); D=[[50,57,62,65],[46,53,58,62],[43,50,55,58],[45,52,57,61]]
while t<g("B3")-.1: k=int((t-g("B2"))/2)%4; ch.append((t,min(t+2,g("B3")),D[k],850)); t+=2
ch+=[(g("B3"),g("C1"),[45,51,54,60],600),(g("C1"),g("C1")+2.7,[43,50,55,59,62],900),(g("C1")+2.7,g("C1")+5.4,[48,55,60,64,67],2000),(g("C1")+5.4,g("D1"),[53,60,65,69,72],2000),(g("D1"),g("D2"),[50,57,62,66,69],1900),(g("D2"),m.END,[46,53,58,61],900)]
m.pads(ch,a=.16); m.beat(g("A1"),g("A2"),104,ch,kick=.2); m.beat(g("A3"),g("B1"),104,ch,kick=.2,arp=.05); m.beat(q,g("B2")-.1,132,ch,kick=.2,arp=.07); m.beat(g("B2"),g("B3")-.1,104,ch,kick=.2,arp=.05); m.beat(g("C1")+2.7,g("D2")-.1,104,ch,kick=.17,arp=.06)
def rmb(a,b,v,f=260): d=b-a; n=int(d*sr); u=np.linspace(0,1,n); m.add(a,lp(m.noise(d+.01)[:n],f)*(1+.3*np.sin(2*np.pi*.9*u*d))*np.clip(u*d*6+.3,0,1)*np.clip((1-u)*d*3,0,1),v)
n=m.noise(.75); m.add(0,(lp(n,700)*1.6+bp(n,600,3000)*.5)*np.clip((.75-tn(.75))*8,0,1),.75); m.thud(.62,1.0); m.boom(.6,.7); m.add(.7,hp(m.noise(.9),3000)*ex(.9,4),.12); [m.thud(1.1+i*.14,.18) for i in range(3)]; t=tn(.35); m.add(1.5,np.sin(2*np.pi*(420*t+500*t*t))*np.sin(np.pi*t/.35),.12)
rmb(g("A1"),g("A2"),.2); rmb(g("B2"),g("C1"),.2)
a=g("A1"); t=tn(2.1); m.add(a+1.2,np.sin(2*np.pi*(260*t+190*t*t))*np.sin(np.pi*t/2.1)**.5,.07); m.add(a+2.9,hp(m.noise(1.5),3000)*np.sin(np.pi*tn(1.5)/1.5),.10); m.pop(a+3.3,220,.14); m.pop(a+3.7,190,.14)
a=g("A2"); m.add(a,bp(m.noise(.8),400,4500)*ex(.8,5),.4); m.whoosh(a+.5,2.3,.4,90,1100); [m.pop(a+.8+i*.17,300+(i*83)%300,.04) for i in range(12)]; t=tn(.35); m.add(a+2.85,np.sin(2*np.pi*(500*t-600*t*t))*ex(.35,5),.25); m.boom(a+2.85,.6)
a=g("A3"); d=g("B1")-a; n=m.noise(d); u=np.linspace(0,1,len(n)); m.add(a,bp(n,1800,7500)*np.clip(u*10,0,1)*np.clip((1-u)*14,0,1),.05); [m.click(a+.8+m.r.uniform(0,5.4),.07,3500,9000) for i in range(26)]; m.thud(a+5.45,.8); m.click(a+5.45,.4,300,2500)
a=g("B1"); m.whoosh(a+.3,.7,.2); m.pop(a+1,520,.15); m.whoosh(a+1,.8,.2); m.pop(a+1.8,440,.15); t=tn(.5); m.add(q,np.sign(np.sin(2*np.pi*(520*t+160*t*t)))*np.sin(np.pi*t/.5),.05); [m.pop(q+.1+i*.13,500+m.r.uniform(0,500),.08) for i in range(7)]; [m.ding(q+.05+i*.09,f,.05,1) for i,f in enumerate((1046,1318,1568,2093))]
a=g("B2"); m.whoosh(a,1.3,.35,200,1600); m.thud(a+1.3,.9); m.pop(a+1.75,900,.2); [m.add(a+2.85+i*.22,(np.sin(2*np.pi*520*tn(.25))+.5*np.sin(2*np.pi*1370*tn(.25)))*ex(.25,16),.08*(1-i*.25)) for i in range(3)]; [m.click(a+3.2+i*.25,.16,1800,5000) for i in range(8)]; [m.add(a+5.1+i*.3,np.sin(2*np.pi*1900*tn(.09))*np.clip((.09-tn(.09))*40,0,1),.05) for i in range(4)]
a=g("B3"); t=tn(.3); m.add(a,lp((120*t+160*t*t)%1-.5,1500),.18); m.thud(a+.3,.4); m.add(a+.3,(np.sin(2*np.pi*640*tn(.8))+.6*np.sin(2*np.pi*1730*tn(.8))+.3*np.sin(2*np.pi*2890*tn(.8)))*ex(.8,7),.2); [m.add(a+1.0+i*.25,np.sign(np.sin(2*np.pi*f*tn(.24)))*np.clip((.24-tn(.24))*10,0,1),.03) for i,f in enumerate((311,277))]
a=g("C1"); m.whoosh(a+.1,2.6,.45,200,2800); [(m.pop(a+x,620,.14),m.ding(a+x+.05,f,.07)) for x,f in((2.75,1046),(3.75,1318))]; m.wind(a+2.6,g("D1"),.3,.3,300,1100,.14); [m.ding(a+5.3+i*.09,f,.05,1.2) for i,f in enumerate((1318,1568,2093))]
a=g("D1"); [m.ding(a+.2+i*.35,[1046,1318,1568,1760][i%4],.03,1) for i in range(6)]; m.add(a+2.2,lp((np.cumsum(130+80*tn(.3))/sr)%1-.5,1200)*np.sin(np.pi*tn(.3)/.3),.2)
a=g("D2"); m.whoosh(a+.05,.7,.3,400,3000); m.add(a+.65,hp(m.noise(1.3),3500)*np.clip(tn(1.3)*6,0,1)*ex(1.3,2),.22); [m.pop(a+.7+i*.1,300+(i*71)%300,.08) for i in range(9)]
m.out()
