import sys; sys.path[:0]=["."]
from common import *
EP="011_whale"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.8
def cub(*a):
    q=skia.Path(); q.moveTo(*a[0]); [q.cubicTo(*z) if len(z)==6 else q.lineTo(*z) for z in a[1:]]; q.close(); return q
def sea(cv,t,top,bot,rays=.12,n=46):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),[top,bot])))
    for i in range(6): x=80+i*210+50*math.sin(t*.4+i*2); rays and cv.drawPath(poly([(x-30,-20),(x+60,-20),(x+270,1500),(x-60,1500)]),P('#FFFFFF',rays*(.5+.5*math.sin(t*.7+i)),blur=26))
    for i in range(n): q=random.Random(i); x=(q.random()*W+20*math.sin(t+i))%W; y=(q.random()*H-t*q.uniform(20,70))%H; cv.drawCircle(x,y,q.uniform(2,6),P('#DFF8FF',.35))
def bubbles(cv,t,x,y,n=12,w=90,h=420,a=.7):
    for i in range(n): q=random.Random(i+9); p=(t*q.uniform(.5,1)+q.random())%1; cv.drawCircle(x+q.uniform(-w,w)+14*math.sin(t*5+i),y-h*p,q.uniform(6,18),P('#E8FBFF',a*(1-p),stroke=4))
def tail(cv,c,t): an=10*math.sin(t*2.4); cv.save(); cv.translate(400,0); cv.rotate(an); cv.drawPath(cub((-30,-26),(40,-20,70,-60,150,-120),(190,-60,150,-20,110,0),(150,30,180,70,140,120),(70,60,40,30,-30,26)),P(c)); cv.restore()
def hump(cv,x,y,s,t,flip=1,xr=0,mouth=0):
    cv.save(); cv.translate(x,y); cv.scale(s*flip,s); c='#2F4A6B'; tail(cv,c,t); b=cub((-455,6),(-400,-70,-250,-140,-60,-140),(150,-140,300,-50,430,-24),(430,26),(300,60,120,150,-120,165),(-330,175,-440,90,-455,6)); cv.drawPath(b,P(c)); cv.save(); cv.clipPath(b,True); cv.drawPath(cub((-470,30),(-330,50,-240,60,-180,70),(-20,90,160,90,330,46),(300,220),(-470,260)),P('#DCE9F2')); [cv.drawPath(poly([(-450+i*6,60+i*20),(-250,92+i*20),(40,90+i*17)],False),P('#9DB7CC',stroke=5)) for i in range(5)]; cv.restore()
    cv.drawPath(poly([(-452,10),(-340,36),(-236,52),(-206,30)],False),P('#16283D',stroke=7)); [cv.drawCircle(-420+i*36,-46-i*13,8,P('#48678C')) for i in range(6)]; cv.drawCircle(-196,10,11,P('#0B1420')); cv.drawCircle(-199,7,4,P('#FFFFFF')); cv.drawPath(cub((120,-128),(150,-168,190,-168,214,-150),(196,-130,190,-116,190,-108)),P(c)); cv.save(); cv.translate(-110,80); cv.rotate(8*math.sin(t*1.6)); cv.drawPath(cub((-30,0),(10,90,80,190,190,250),(190,190,120,60,50,-6)),P('#F2F7FA')); cv.drawPath(cub((-30,0),(0,60,30,110,70,160),(70,80,60,20,50,-6)),P(c)); cv.restore()
    if xr>0: cv.drawOval(R(-424,-16,206,124),P('#7A1F2E',xr)); cv.drawOval(R(-424,-16,206,124),P('#FFC9B0',xr,stroke=8))
    cv.restore()
def sperm(cv,x,y,s,t,flip=1,jaw=0,c='#4A4F63',xr=0,lit=0):
    cv.save(); cv.translate(x,y); cv.scale(s*flip,s); tail(cv,c,t)
    cv.save(); cv.translate(-170,104); cv.rotate(-24*jaw); cv.drawPath(cub((20,-16),(-80,-16,-200,-8,-236,-4),(-246,14,-200,26,-60,30),(20,40,40,20,20,-16)),P(mix(c,'#FFFFFF',.25))); [cv.drawPath(poly([(-222+i*26,-4),(-213+i*26,-30),(-204+i*26,-5)]),P('#FFF6DC')) for i in range(8)]; cv.restore()
    b=cub((-440,-40),(-446,-120,-400,-150,-300,-152),(-60,-160,160,-120,430,-24),(430,26),(280,90,60,160,-100,140),(-180,126,-200,96,-260,92),(-330,92),(-430,92,-436,30,-440,-40)); 
    if jaw>.3: cv.drawPath(cub((-400,70),(-170,60),(-150,140),(-370,150)),P('#7A2233'))
    cv.drawPath(b,P(c)); cv.save(); cv.clipPath(b,True); cv.drawOval(R(-480,40,900,220),P(mix(c,'#FFFFFF',.16))); [cv.drawPath(poly([(-60+j*70,-60+i*34+8*math.sin(j+i)) for j in range(6)],False),P(mix(c,'#000000',.25),.6,stroke=5)) for i in range(4)]; cv.restore(); cv.drawCircle(-176,58,11,P('#0B1420')); cv.drawCircle(-179,55,4,P('#FFFFFF')); cv.drawPath(cub((-90,110),(-70,170,-20,200,30,206),(30,160,0,120,-30,104)),P(mix(c,'#000000',.15)))
    cv.restore()
def s_open(cv,t):
    """inside the mouth looking out; the jaws shut"""
    o=1-eio(pr(t,.12,.95)); cv.save(); z=1.05+.05*t; cv.translate(540+8*math.sin(t*40)*(t>.85)*math.exp(-(max(0,t-.85))*5),780); cv.scale(z,z); cv.translate(-540,-780)
    cv.drawRect(R(-100,-100,W+200,H+200),P(shader=lin((0,0),(0,1400),['#8FF0FF','#1C7FC0']))); cv.drawCircle(540,420,120,P('#FFFFFF',.9,blur=60)); [cv.drawOval(R(150+i*230+t*60,520+i%2*120,60,22),P('#0E5B8C')) for i in range(4)]; bubbles(cv,t,540,900,14,360,600)
    up=lerp(1010,430,o); lo=lerp(960,1120,o); dk=1-o
    faller(cv,540,lo-150,420,t,rot=5*math.sin(t*9),mood='scared',calm=.2,dark=.55*dk)
    gum=mix('#C2344A','#5A1020',dk); q=skia.Path(); q.moveTo(-100,-100); q.lineTo(W+100,-100); q.lineTo(W+100,up+120); q.quadTo(540,up-130,-100,up+120); q.close(); 
    for i in range(27): x=-60+i*46; yy=up+120-250*(1-((x-540)/640)**2)*.5; L=330*(.75+.25*math.sin(i*1.7))*(.55+.45*o); cv.drawPath(poly([(x-19,yy-60),(x+19,yy-60),(x+5+6*math.sin(t*5+i),yy+L*.62),(x-5+6*math.sin(t*5+i),yy+L*.62)]),P(mix('#D9C79A','#3A2A1E',.25+.55*dk)))
    cv.drawPath(q,P(shader=lin((0,0),(0,up+100),[mix(gum,'#000000',.45),gum]))); [cv.drawArc(R(-200,-500+i*120,1480,up+240),30,120,False,P('#FF8FA0',.22*o+.06,stroke=12)) for i in range(4)]
    q=skia.Path(); q.moveTo(-100,H+100); q.lineTo(-100,lo-70); q.cubicTo(200,lo+70,360,lo-10,540,lo); q.cubicTo(720,lo-10,880,lo+70,W+100,lo-70); q.lineTo(W+100,H+100); q.close(); cv.drawPath(q,P(shader=lin((0,lo-60),(0,lo+600),[mix('#F0647A','#7A1A2C',dk),mix('#7A1428','#1E050C',dk)]))); cv.drawLine(540,lo+30,540,lo+700,P('#FFFFFF',.14,stroke=16)); [cv.drawCircle(130+(i*157)%830,lo+70+(i*83)%330,12,P('#FFFFFF',.13)) for i in range(20)]
    dk2=pr(t,.8,1.05); dk2 and cv.drawRect(R(-200,-200,W+400,H+400),P('#0A0206',.86*dk2)); cv.restore()
    if t>.95:
        bl=1-(1 if .0<((t-1.35)%1.1)<.09 else 0); k=back(pr(t,.95,1.15)); [(cv.drawOval(R(540+s*70-46*k,760-46*k*bl,92*k,max(6,92*k*bl)),P('#FFFFFF')),cv.drawCircle(540+s*70+16*math.sin(t*5),762,19*k*bl,P('#0A0206'))) for s in(-1,1)]
def s_diver(cv,t):
    u=t-g("A1"); sea(cv,t,'#1E8FBF','#06304F'); cv.drawPath(poly([(0,1180),(200,1130),(480,1175),(800,1120),(1080,1170),(1080,1920),(0,1920)]),P('#123B4A')); x=lerp(1900,560,eo(pr(u,0,1.3))) ; y=720+16*math.sin(t*1.3); hump(cv,x,y,1.22,t,xr=pr(u,1.3,1.7)); 
    if u>1.3: a=pr(u,1.3,1.6); cv.save(); cv.translate(x-392,y+58); cv.scale(a,a); faller(cv,0,6,108,t,mood='scared',calm=.3); cv.restore()
    for i in range(2): X=210+i*560; rr(cv,X,1120,170,90,12,P('#C98A3A',stroke=9)); [cv.drawLine(X+j*42,1120,X+j*42,1210,P('#C98A3A',stroke=5)) for j in range(1,4)]
    L=[(560,1195,1)]; 
    for X,Y_,s in L: X+=20*math.sin(t*2); cv.drawOval(R(X-50,Y_-22,110,44),P('#E5483A')); [(cv.drawCircle(X-84,Y_+j*32-10,22,P('#E5483A')),cv.drawLine(X-46,Y_,X-76,Y_+j*26,P('#E5483A',stroke=9))) for j in(-1,1)]; cv.drawPath(poly([(X+56,Y_),(X+96,Y_-26),(X+96,Y_+26)]),P('#C93A2E'))
    sec=int(30*pr(u,3.9,6.0)); hud(cv,"CAPE COD, 2021","TRUE STORY" if u<3.8 else f"00:{sec:02d}",t,at=g("A1")+.1)
def fist(cv,x,y,s,arm=1300):
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawPath(poly([(-74,70),(74,70),(150,arm),(-150,arm)]),P(Y)); cv.drawPath(poly([(20,70),(74,70),(150,arm),(40,arm)]),P(YD)); rr(cv,-84,60,168,50,20,P(YD)); rr(cv,-88,-84,176,164,56,P(SK)); [rr(cv,-90+i*46,-100,42,104,20,P(mix(SK,'#FFFFFF',.08))) for i in range(4)]; [cv.drawLine(-46+i*46,-76,-46+i*46,-6,P('#B97650',stroke=5)) for i in range(3)]; rr(cv,-66,-14,128,48,24,P(mix(SK,'#C98058',.25))); cv.restore()
def s_throat(cv,t):
    u=t-g("A2"); cv.drawRect(R(0,0,W,H),P(shader=rad((540,700),1200,['#E2566C','#A32238','#3E0A18']))); pu=1+.03*math.sin(t*4)
    for i in range(7): r=(560-i*56)*pu; cv.drawOval(R(540-r,700-r*.96,2*r,2*r*.96),P('#FFB0B8' if i%2 else '#6E1226',.20,stroke=18))
    r=168*pu; cv.drawCircle(540,700,r+36,P('#F58C9C')); cv.drawCircle(540,700,r,P(shader=rad((540,700),r,['#120106','#3A0814']))); 
    k=eo(pr(u,1.9,2.6)); fist(cv,540,lerp(1500,706,k)+8*math.sin(t*6),1.15)
    if k>.9: [cv.drawLine(540+math.cos(a)*(r+60),700+math.sin(a)*(r+60),540+math.cos(a)*(r+110),700+math.sin(a)*(r+110),P('#FFFFFF',pr(u,2.6,2.8),stroke=12)) for a in [i*.785+.39 for i in range(8)]]
    hud(cv,"HUMPBACK THROAT","YOUR FIST" if u>2.2 else "SMALL",t,at=g("A2")+.9); text(cv,"NOPE",1000,1170,'bc9',150,'#FFE07A',pr(u,3.6,3.8),'r',sh=14)
def s_spit(cv,t):
    u=t-g("A3")+.05; y0=860; cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,y0),['#FF9E6B','#FFE2B0']))); glow(cv,820,560,300,'#FFFFFF',.8); cv.drawCircle(820,560,80,P('#FFFFFF')); cv.save(); cv.translate(330,y0+150); cv.rotate(52); cv.scale(1.35,1.35); c='#2F4A6B'
    cv.drawPath(cub((-430,-20),(-330,-150,-120,-170,60,-150),(60,90),(-120,80,-260,20,-430,-20)),P(c)); cv.drawPath(cub((-400,70),(-280,40,-120,70,60,80),(60,240),(-140,260,-340,200,-400,70)),P('#DCE9F2')); cv.drawPath(cub((-400,40),(-300,0,-100,60,40,70),(40,110),(-120,90,-280,50,-400,70)),P('#C2344A')); cv.drawCircle(-60,20,12,P('#0B1420')); cv.restore()
    p=pr(u,.05,1.35); x=lerp(290,900,p); y=560-760*p+900*p*p; [cv.drawCircle(290+(x-290)*(i/16)*1.0+18*math.sin(i*3),560-760*p*i/16+900*(p*i/16)**2+12*math.cos(i*5),30-i,P('#E8FBFF',.75*(i/16))) for i in range(16)]; faller(cv,x,y,360,t,rot=560*p,mood='wow')
    cv.drawRect(R(0,y0+170,W,1200),P(shader=lin((0,y0+170),(0,H),['#2A9CC4','#0A3A5E']))); [cv.drawLine((i*173+t*60)%1200-80,y0+200+(i*47)%300,(i*173+t*60)%1200,y0+200+(i*47)%300,P('#FFFFFF',.4,stroke=6)) for i in range(16)]; [cv.drawCircle(120+i*44,y0+172+10*math.sin(t*8+i),30,P('#F4FDFF')) for i in range(12)]; text(cv,"PTOO",80,480,'bc9',170,'#C2344A',pr(u,.1,.2)*(1-pr(u,1.3,1.5)),'l')
def s_bad(cv,t):
    u=t-g("B1"); sea(cv,t,'#062436','#01060D',0,30); k=pr(u,.5,1.5); cv.save(); z=lerp(1.25,1,eio(pr(u,0,2.2))); cv.translate(540,720); cv.scale(z,z); cv.translate(-540,-720)
    cv.drawOval(R(-260,150,1600,1100),P(mix('#020C14','#3B4054',k))); 
    for i in range(9): cv.drawArc(R(120-i*38,420-i*40,840+i*76,560+i*80),200,140,False,P(mix('#020C14','#272B3B',k),stroke=14)); cv.drawArc(R(120-i*38,420-i*40,840+i*76,560+i*80),30,110,False,P(mix('#020C14','#272B3B',k),stroke=14))
    o=eio(pr(u,.75,1.15)); w,h_=250,160*o; cv.drawOval(R(540-w,700-h_,2*w,2*h_),P('#E9D9A8')); o>.05 and (cv.save(),cv.clipPath((lambda q:(q.addOval(R(540-w,700-h_,2*w,2*h_)),q)[1])(skia.Path()),True),cv.drawCircle(540,712,112,P('#7A4B1E')),cv.drawCircle(540,712,60,P('#0A0503')),cv.drawCircle(582,668,24,P('#FFFFFF')),cv.restore()); cv.drawOval(R(540-w,700-h_,2*w,2*h_),P('#171A26',k,stroke=20)); cv.restore()
    faller(cv,300,1060+14*math.sin(t*2),260,t,rot=-8+5*math.sin(t*1.5),mood='scared',calm=.7); bubbles(cv,t,300,920,8,40,320)
def s_sperm(cv,t):
    u=t-g("B2"); sea(cv,t,'#0B3B5A','#020C18',.05); jaw=.5+.5*math.sin(t*2.6); sperm(cv,620-30*u,690+12*math.sin(t*1.4),1.18,t,jaw=jaw); p=pr(u,1.0,2.4); faller(cv,lerp(140,330,p)-30*u*.4,985-60*p,210,t,rot=14*math.sin(t*2),mood='scared',calm=.4)
    hud(cv,"THE ONLY ONE","SPERM WHALE",t,'#FFE07A' if 0 else '#FFFFFF',at=g("B2")+1.6); 
def squid(cv,x,y,s,t,rot=0):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); c='#E0524A'; [cv.drawPath(poly([(40+j*22,(i-3.5)*13+14*math.sin(t*6+i+j*.8)*(j/8)) for j in range(9)],False),P(mix(c,'#000000',.1*(i%2)),stroke=13)) for i in range(8)]; cv.drawPath(cub((60,-50),(-40,-70,-180,-40,-250,0),(-180,40,-40,70,60,50)),P(c)); cv.drawPath(poly([(-190,-20),(-270,-80),(-262,0),(-270,80),(-190,20)]),P(c)); cv.drawCircle(30,-10,21,P('#FFF3D0')); cv.drawCircle(33,-10,11,P('#160606')); cv.restore()
def beak(cv,x,y,s,rot):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); cv.drawPath(cub((-30,-16),(0,-34,34,-20,40,18),(20,4,0,6,-26,20)),P('#4A2413')); cv.drawPath(cub((-30,-16),(0,-34,34,-20,40,18),(24,-8,0,-14,-30,-4)),P('#8A4A24')); cv.restore()
_b=random.Random(8); PILE=sorted([(540+_b.gauss(0,230),_b.random(),_b.uniform(0,360),_b.uniform(.8,1.5)) for _ in range(420)],key=lambda z:z[1])
def s_stomach(cv,t):
    u=t-g("C1"); w=3.35
    if u<w:
        cv.drawRect(R(0,0,W,H),P(shader=rad((540,720),1150,['#5A1626','#2A0812','#0C0206']))); cs=[(250,560,190,150),(660,640,210,165),(330,900,180,130),(740,1040,170,120)]; cv.drawPath(poly([(a,b) for a,b,_,_ in cs],False),P('#C24A5E',stroke=90)); cv.drawLine(-60,430,250,560,P('#C24A5E',stroke=90))
        for i,(a,b,rx,ry) in enumerate(cs): k=back(pr(u,.35+i*.2,.6+i*.2)); pu=1+.03*math.sin(t*3+i); cv.drawOval(R(a-rx*k*pu,b-ry*k*pu,2*rx*k*pu,2*ry*k*pu),P('#F08A98')); cv.drawOval(R(a-rx*k*pu+22,b-ry*k*pu+22,max(0,2*rx*k*pu-44),max(0,2*ry*k*pu-44)),P('#8E1F36')); k>.5 and text(cv,str(i+1),a+rx*.55,b+ry*.5,'bc9',110,'#FFE07A',k,'c',sh=8)
        p=eio(pr(u,1.5,3.1)); squid(cv,lerp(-300,640,p),lerp(360,630,p),.72,t,rot=196-10*p); faller(cv,250,560,190,t,rot=10*math.sin(t*3),mood='scared',calm=.6); hud(cv,"STOMACHS","4" if u>.9 else str(max(1,int(1+(u-.3)/.2))),t,'#FFE07A',at=g("C1")+.3)
    else:
        v=u-w; cv.drawRect(R(0,0,W,H),P(shader=rad((540,700),1150,['#7A2033','#34101A','#0C0206']))); n=int(420*eo(pr(v,.1,2.2))); top=1280
        for i,(x,z_,ro,s) in enumerate(PILE[:n]): hh=520*math.exp(-((x-540)/270)**2); y=1290-z_*hh; top=min(top,y) if abs(x-540)<70 else top; beak(cv,x,y,s*1.25,ro)
        person(cv,540,top+14,300,'front',t,look=math.sin(t*3)); hud(cv,"SQUID BEAKS, ONE WHALE",f"{int(18000*eo(pr(v,.1,2.2))):,}",t,'#FFE07A',at=g("C1")+w)
def lump(cv,x,y,s,wax=1):
    for i in range(9): beak(cv,x+math.cos(i*2.4)*50*s*(i/9),y+math.sin(i*2.4)*36*s*(i/9),s*1.1,i*47)
    if wax>0: q=cub((x-130*s*wax,y+20*s),(x-140*s*wax,y-80*s*wax,x-40*s,y-116*s*wax,x+30*s*wax,y-96*s*wax),(x+130*s*wax,y-80*s*wax,x+160*s*wax,y+10*s,x+110*s*wax,y+66*s*wax),(x+30*s,y+100*s*wax,x-110*s*wax,y+96*s*wax,x-130*s*wax,y+20*s)); cv.drawPath(q,P('#B9AE9C',min(1,.35+.65*wax))); cv.save(); cv.clipPath(q,True); cv.drawOval(R(x-30*s,y-10*s,220*s,200*s),P('#8F8472',.6*wax)); [cv.drawCircle(x-90*s+(i*53)%190*s,y-60*s+(i*37)%120*s,7*s,P('#E8DFCF',.7*wax)) for i in range(14)]; cv.restore()
def s_amber(cv,t):
    u=t-g("C2"); a=2.45
    if u<a: cv.drawRect(R(0,0,W,H),P(shader=rad((540,740),1100,['#8A2A3C','#3A101C','#0C0206']))); cv.save(); cv.translate(540,740); cv.rotate(8*math.sin(t*1.4)); lump(cv,0,0,2.5,eio(pr(u,.7,2.2))); cv.restore(); hud(cv,"WAX","COATED" if u>1.7 else "WRAPPING",t,'#F1E6D2',at=g("C2"))
    else:
        v=u-a; cv.drawRect(R(0,0,W,760),P(shader=lin((0,0),(0,760),['#7FD6EC','#FFF1D6']))); cv.drawRect(R(0,640,W,300),P('#2FA3BE')); wv=40*math.sin(t*1.3); cv.drawPath(cub((0,900+wv*.4),(260,850+wv,700,930-wv*.5,1080,870+wv*.4),(1080,H),(0,H)),P('#F0D6A0')); cv.drawPath(poly([(x,905+.4*wv+14*math.sin(x*.012+t)) for x in range(-20,1120,40)],False),P('#FFFFFF',.9,stroke=22)); d=eo(pr(v,0,.7)); lump(cv,lerp(900,420,d),1070,1.35); person(cv,850,1230,400,'front',t,look=-1.6)
        k=back(pr(v,2.9,3.2)); cv.save(); cv.translate(420,560); cv.scale(k,k); cv.rotate(-5+3*math.sin(t*3)); rr(cv,-330,-110,660,220,30,P('#1F8A4C')); rr(cv,-312,-92,624,184,22,P('#FFFFFF',.8,stroke=6)); text(cv,"TENS OF",0,-12,'bc9',84,'#FFFFFF',1,'c'); text(cv,"THOUSANDS $",0,70,'bc9',92,'#FFE07A',1,'c'); cv.restore(); hud(cv,"PER POUND" if v>2.2 else "AMBERGRIS","$ $ $" if v>2.9 else "1 LB" if v>2.2 else "ON THE BEACH",t,'#123B4A',at=g("C2")+a)
def bottle(cv,x,y,s,t):
    cv.save(); cv.translate(x,y); cv.scale(s,s); rr(cv,-150,-150,300,330,46,P('#FFFFFF',.28)); rr(cv,-128,-70,256,230,34,P(shader=lin((0,-70),(0,160),['#FFD98A','#D98A2A']))); rr(cv,-150,-150,300,330,46,P('#FFFFFF',.9,stroke=9)); rr(cv,-50,-206,100,60,10,P('#E9C46A')); rr(cv,-74,-290,148,92,16,P('#F7E0A0')); rr(cv,-92,-6,184,96,8,P('#FFFFFF')); text(cv,"EAU DE",0,34,'bc7',34,'#6B4A1A',1,'c',track=4); text(cv,"WHALE",0,78,'bc9',52,'#6B4A1A',1,'c'); cv.drawLine(-118,-110,-118,90,P('#FFFFFF',.7,stroke=12)); cv.restore()
def sparkle(cv,x,y,r,c='#FFFFFF',a=1): cv.drawPath(poly([(x,y-r),(x+r*.22,y-r*.22),(x+r,y),(x+r*.22,y+r*.22),(x,y+r),(x-r*.22,y+r*.22),(x-r,y),(x-r*.22,y-r*.22)]),P(c,a))
def s_perf(cv,t):
    u=t-g("D1"); cv.drawRect(R(0,0,W,H),P(shader=rad((540,700),1100,['#FFE9F0','#F4A9C0','#B8507A']))); k=back(pr(u,0,.3)); bottle(cv,540,780,1.55*k,t)
    for i in range(16): q=random.Random(i); p=(t*.8+q.random())%1; cv.drawCircle(620+420*p*q.uniform(.4,1),330-150*p*q.uniform(-.6,1),18+50*p,P('#FFFFFF',.55*(1-p)*pr(u,.6,.9),blur=10))
    [sparkle(cv,170+(i*311)%760,420+(i*197)%760,34*abs(math.sin(t*3+i)),a=.9) for i in range(8)]
def lady(cv,x,y,h,t,c='#C2264E'):
    s=h/100; cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawOval(R(-24,-4,48,8),P('#000000',.3,blur=3)); [rr(cv,q*8-4,-30,8,28,3,P('#D99A72')) for q in(-1,1)]; [rr(cv,q*8-5,-6,11,7,3,P('#1a1018')) for q in(-1,1)]; cv.drawOval(R(-17,-102,34,46),P('#4A2413')); cv.drawPath(cub((-13,-70),(-16,-50,-28,-36,-27,-22),(0,-16),(27,-22),(28,-36,16,-50,13,-70)),P(c)); [cv.drawLine(q*14,-66,q*25,-42,P('#F0B48C',stroke=7)) for q in(-1,1)]; cv.drawOval(R(-10.5,-95,21,24),P('#F0B48C')); cv.drawArc(R(-12,-99,24,20),180,180,True,P('#4A2413')); [cv.drawArc(R(q*4.5-3,-86,6,5),190,160,False,P('#20140f',stroke=1.5)) for q in(-1,1)]; cv.drawArc(R(-4,-82,8,6),20,140,False,P('#A02038',stroke=1.6)); cv.restore()
def s_smell(cv,t,last=False):
    u=t-g("D2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#241046','#7A2A6A','#F0857A'],[0,.45,.75]))); [(rr(cv,i*124-30,560+(i*97)%230,112,800,6,P('#1B0C36')),[cv.drawRect(R(i*124-12+(j%3)*30,600+(i*97)%230+(j//3)*54,16,26),P('#FFD98A',.9 if (i*7+j*5)%4 else .15)) for j in range(24)]) for i in range(10)]; cv.drawRect(R(0,1230,W,900),P('#160A2A')); x=430; lady(cv,x,1240,560,t)
    for i in range(9): p=(t*.4+i/9)%1; a=i*.7; X=x+math.cos(a)*(150+210*p); Y_=960+math.sin(a)*120-280*p; sparkle(cv,X,Y_,30*math.sin(math.pi*p),['#FFE07A','#FFFFFF','#FF9DC0'][i%3])
    hud(cv,"SMELLS","AMAZING",t,'#FFE07A',at=g("D2")+1.4)
    k=pr(t,g("D3")-.05,g("D3")+.35)
    if k>0:
        cv.saveLayerAlpha(None,int(225*k)); sperm(cv,560,560-20*k+10*math.sin(t*2),.72,t,jaw=.2,c='#8FA0D8'); cv.restore(); squid(cv,900,820,.42,t,rot=180+6*math.sin(t*3)) if 0 else None
    px=lerp(1250,850,eo(pr(u,1.5,2.2))); person(cv,px,1240,400,'front',t,walk=1-pr(u,2.0,2.2),look=-1.6)
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("A1",s_open),("A2",s_diver),("A3",s_throat),("B1",s_spit),("B2",s_bad),("C1",s_sperm),("C2",s_stomach),("D1",s_amber),("D2",s_perf)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_smell(cv,t)
    finish(cv,f,v=.30,g=.11); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
