import sys; sys.path[:0]=["."]
from common import *
EP="010_quicksand"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.8
SF=800; OR='#FF7A3C'; TE='#0E8F9A'
def pool(x0=150,x1=930,d=420):
    q=skia.Path(); q.moveTo(x0,SF); q.cubicTo(x0+40,SF+d*.9,x0+190,SF+d,(x0+x1)/2,SF+d); q.cubicTo(x1-190,SF+d,x1-40,SF+d*.9,x1,SF); q.close(); return q
_g=random.Random(5); GRN=[(_g.random()*W,SF+12+_g.random()*1100,_g.uniform(2,6),_g.random()) for _ in range(420)]
def sky(cv,t,ev=0):
    cv.drawRect(R(0,0,W,SF),P(shader=lin((0,0),(0,SF),[mix('#27B3E8','#3B2C7A',ev),mix('#BDF1F4','#FF9A5A',ev)]))); sx,sy=850,lerp(330,600,ev); glow(cv,sx,sy,330,mix('#FFF6C0','#FFD070',ev),.9); cv.drawCircle(sx,sy,74,P(mix('#FFFBE0','#FFE0A0',ev)))
    for i,(x,y,s) in enumerate(((180,470,1),(620,400,.7),(980,540,.8))): x=(x+t*14*(1+i*.3))%1300-110; [cv.drawCircle(x+a*s,y-b*s,c*s,P('#FFFFFF',.9-.35*ev)) for a,b,c in((-60,0,38),(-16,20,54),(42,8,46),(86,-4,30))]
def sea(cv,t,ev=0,top=690,edge=None):
    cv.drawRect(R(0,top,W,SF-top+4),P(shader=lin((0,top),(0,SF),[mix('#1389B8','#4A3A86',ev),mix('#3CC7CF','#C0628A',ev)])))
    for i in range(16): x=(i*171+t*(30+i*3))%1240-80; y=top+14+(i*29)%90; cv.drawLine(x,y,x+60+i%3*22,y,P('#FFFFFF',.5,stroke=4))
def ground(cv,ev=0):
    cv.drawRect(R(0,SF-6,W,H-SF+6),P(shader=lin((0,SF),(0,H),[mix('#F4D48E','#D49A72',ev),mix('#C98D48','#6E4258',ev)]))); [cv.drawLine(0,SF+150+i*170+20*math.sin(i),W,SF+120+i*170,P('#A86C30',.22,stroke=12)) for i in range(5)]
    for x,y,r,q in GRN: cv.drawCircle(x,y,r,P('#8A5A26' if q<.6 else '#FFF0C4',.35))
def sand(cv,t,a=.66,wet=0,q=None):
    q=q or pool(); cv.save(); cv.clipPath(q,True); cv.drawRect(R(0,SF,W,520),P(shader=lin((0,SF),(0,SF+430),['#B98A4C','#7C5228']),a=a)) if 0 else None
    p=P(shader=lin((0,SF),(0,SF+430),[ci('#C29253',a),ci('#7A5026',a+.12)])); cv.drawRect(R(0,SF,W,520),p)
    for i in range(60): r_=random.Random(i); x=150+r_.random()*780; y=SF+20+(r_.random()*400+t*12*r_.random())%400; cv.drawCircle(x,y,r_.uniform(3,7),P('#F0CD8C',.5))
    cv.restore(); cv.drawPath(q,P('#5E3B1A',.5,stroke=7))
def ripples(cv,t,x=540,r0=90,n=3,a=.8):
    for i in range(n): p=(t*.7+i/n)%1; cv.drawOval(R(x-r0-190*p,SF-10-20*p,2*(r0+190*p),20+40*p),P('#FFF0C8',a*(1-p),stroke=7))
def splash(cv,x,u,n=34,pw=900,c='#D2A360'):
    if 0<=u<1.4:
        for i in range(n): q=random.Random(i); vx=q.uniform(-420,420); vy=-q.uniform(.35,1)*pw; X,Y_=x+vx*u,SF+vy*u+1500*u*u; Y_<SF+10 and cv.drawCircle(X,Y_,q.uniform(8,24),P(mix(c,'#7A5026',q.random()*.7)))
def stuck(cv,x,h,t,dep=.46,lo=0,pose='front',look=0,bob=10):
    """kid standing in the sand, dep = how much of the body is under"""
    person(cv,x,SF+h*dep+bob*math.sin(t*2.6),h,pose,t,look=look)
def s_open(cv,t):
    sh=14*math.exp(-t*2.2)*math.sin(t*70); cv.save(); z=1.12-.1*eo(pr(t,0,1.6)); cv.translate(540,SF); cv.scale(z,z); cv.translate(-540+sh,-SF); sky(cv,t); sea(cv,t); ground(cv); d=eo(pr(t+.25,0,1.5)); h=560
    faller(cv,540,SF-170+210*d,h,t,rot=6*math.sin(t*9),mood='scared',calm=.15); sand(cv,t,.74); ripples(cv,t*1.6,r0=110); splash(cv,540,t+.16,44,1250); splash(cv,540,t-.55,22,700); cv.restore()
    p=back(pr(t,.0,.22)); cv.save(); cv.translate(540,285); cv.scale(.7+.3*p,.7+.3*p); cv.rotate(-4); rr(cv,-330,-92,660,150,26,P('#E5383B')); text(cv,"QUICKSAND",0,38,'bc9',154,'#FFFFFF',1,'c'); cv.restore()
BW=[.3,.59,.11,0,.02,.3,.56,.1,0,.0,.28,.5,.1,0,-.02,0,0,0,1,0]
def s_movie(cv,t):
    u=t-g("H2"); p=skia.Paint(); p.setColorFilter(skia.ColorFilters.Matrix(BW)); cv.saveLayer(None,p); sky(cv,t); sea(cv,t); ground(cv); d=pr(u,0,.75); h=560; cv.save(); cv.clipRect(R(0,0,W,SF+330)); faller(cv,540,SF-60+420*d,h,t,rot=8*math.sin(t*10),mood='scared'); cv.restore(); sand(cv,t,1); ripples(cv,t*2,r0=50)
    if u>.55: p_=(u-.55); [cv.drawCircle(500+i*34,SF-14,22*math.sin(math.pi*((p_*1.6+i*.3)%1)),P('#F0D8A8',stroke=6)) for i in range(3)]
    for i in range(7): q=random.Random(int(t*12)*7+i); x=q.random()*W; cv.drawLine(x,0,x+q.uniform(-6,6),H,P('#FFFFFF',.25,stroke=2)); cv.drawCircle(q.random()*W,q.random()*1300,q.uniform(3,9),P('#111111',.6))
    cv.restore(); cv.drawRect(R(0,0,W,250),P('#000000')); cv.drawRect(R(0,1240,W,700),P('#000000'))
    k=pr(u,.6,.8); k>0 and text(cv,"THE END",540,560,'bc9',210*(.9+.1*back(k)),'#FFFFFF',k,'c',sh=20)
def duckring(cv,x,y,s):
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawOval(R(-190,-46,380,110),P('#FF6B6B')); [cv.drawArc(R(-190,-46,380,110),a,26,True,P('#FFFFFF')) for a in(20,80,140)]; cv.drawOval(R(-112,-34,224,58),P('#C94040')); cv.drawCircle(196,-60,52,P('#FF6B6B')); cv.drawCircle(212,-72,8,P('#1a1010')); cv.drawPath(poly([(240,-62),(286,-50),(240,-38)]),P('#FFC629')); cv.restore()
def s_float(cv,t):
    u=t-g("A1"); sky(cv,t); sea(cv,t); ground(cv); h=640; b=14*math.sin(t*2.6); k=back(pr(u,4.15,4.45)); stuck(cv,540,h,t,lerp(.62,.47,eo(pr(u,0,.7))),bob=14,look=math.sin(t*1.7)); sand(cv,t,.62); ripples(cv,t)
    if k>0: duckring(cv,540,SF-26+b,1.15*k); cv.save(); cv.clipRect(R(0,0,W,SF-10+b)); stuck(cv,540,h,t,.47,bob=14,look=math.sin(t*1.7)); cv.restore(); cv.save(); cv.clipRect(R(0,SF-16+b,W,400)); duckring(cv,540,SF-26+b,1.15*k); cv.restore()
    a=pr(u,.5,.8)*(1-pr(u,1.9,2.1)); a>0 and (cv.drawLine(150,SF-4,930,SF-4,P('#FFFFFF',a,stroke=9)),text(cv,"WAIST",930,SF-34,'bc9',84,'#FFFFFF',a,'r',sh=10))
    p=eo(pr(u,1.95,2.3))*(1-pr(u,4.0,4.2)); 
    for i,(s,v,c,hh) in enumerate((("SAND","2",'#8A5A2A',300),("YOU","1",Y,150))): X=110+i*680; y=SF-40; hg=hh*p; p>0 and (rr(cv,X,y-hg,180,hg,20,P(c)),text(cv,s,X+90,y-hg-18,'bc9',64,'#12303A',p,'c'),text(cv,"x"+v,X+90,y-hg/2+28,'bc9',96,'#FFFFFF' if i==0 else '#4A3000',p,'c'))
    hud(cv,"REAL LIFE","YOU FLOAT" if u>4.1 else "WAIST DEEP" if u<1.95 else "DENSITY",t,'#FFFFFF',at=g("A1"))
def car(cv,x,y,s,c='#E5383B'):
    cv.save(); cv.translate(x,y); cv.scale(s,s); q=skia.Path(); q.moveTo(-190,40); q.cubicTo(-196,-20,-170,-34,-120,-40); q.cubicTo(-90,-104,-50,-116,10,-116); q.cubicTo(70,-116,96,-80,118,-40); q.cubicTo(176,-34,196,-16,194,40); q.close(); cv.drawPath(q,P(c)); cv.drawPath(poly([(-98,-42),(-64,-94),(-8,-96),(-8,-42)]),P('#BDEBFF')); cv.drawPath(poly([(10,-42),(10,-96),(56,-92),(92,-42)]),P('#BDEBFF')); [(cv.drawCircle(a,42,40,P('#20242C')),cv.drawCircle(a,42,18,P('#C9D0DA'))) for a in(-108,112)]; cv.drawCircle(184,-4,12,P('#FFF3B0')); cv.restore()
def s_car(cv,t):
    u=t-g("A2"); sky(cv,t); sea(cv,t); ground(cv); h=520; pull=pr(u,.5,1.3); sw=math.sin(t*26)*5*pull*(u<4.4); drop=eo(pr(u,2.3,2.75)); cx,cy=770,lerp(-260,560,drop)+12*math.sin(u*9)*max(0,1-pr(u,2.7,3.6))*(u>2.7)
    person(cv,310+sw,SF+h*.46,h,'front',t,look=1.5 if u>2.3 else 0); sand(cv,t,.55,q=pool(60,700,420)); ripples(cv,t,310,80)
    # rope: boot -> pulley -> car
    if u>2.0: a=pr(u,2.0,2.3); cv.drawPath(poly([(352,SF+h*.40),(470,330),(cx,330),(cx,cy-120)],False),P('#6B4A2A',a,stroke=12)); [(cv.drawCircle(q,344,40,P('#37474F',a)),cv.drawCircle(q,344,14,P('#CFD8DC',a))) for q in(470,770)]
    car(cv,cx,cy,1.05)
    for i in range(6): q=(t*2+i/6)%1; pull and cv.drawLine(310+(-150 if i%2 else 150)+(-60 if i%2 else 60)*q,SF-250+i*34,310+(-190 if i%2 else 190)+(-60 if i%2 else 60)*q,SF-262+i*34,P('#FFFFFF',(1-q)*(u<2.2),stroke=9))
    text(cv,"ONE LEG",310,SF+360,'bc9',80,'#FFFFFF',pr(u,2.7,3),'c',sh=12); text(cv,"ONE CAR",770,SF-60,'bc9',80,'#12303A',pr(u,2.9,3.2),'c'); text(cv,"=",548,640,'bc9',170,'#12303A',pr(u,3.0,3.3),'c') if 0 else None
def devil(cv,x,y,s,rot=0):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); b='#2B2B33'; cv.drawLine(92,10,150,-26,P(b,stroke=22)); cv.drawOval(R(-100,-56,206,118),P(b)); [cv.drawLine(a,40,a,76,P(b,stroke=26)) for a in(-58,-20,46,80)]; cv.drawOval(R(-40,14,54,26),P('#F4F4F4')); cv.drawOval(R(-176,-90,124,104),P(b)); [(cv.drawCircle(a,-88,24,P(b)),cv.drawCircle(a,-86,13,P('#E2877F'))) for a in(-142,-86)]; cv.drawOval(R(-196,-42,56,42),P('#3E3E48')); cv.drawCircle(-192,-28,11,P('#E2877F')); cv.drawCircle(-136,-48,9,P('#FFFFFF')); cv.drawCircle(-138,-48,5,P('#000000')); cv.drawArc(R(-188,-24,50,24),20,110,False,P('#FFFFFF',stroke=5)); cv.restore()
def s_lab(cv,t):
    u=t-g("B1"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#0FA3A3','#0A5C6E']))); [rr(cv,60+i*330,520,290,18,6,P('#0A6E78')) for i in range(3)]; [(rr(cv,90+i*84,450-(i%3)*16,46,70+(i%3)*16,12,P(['#FFC629','#FF7A6B','#BDF1F4','#FFFFFF'][i%4],.85))) for i in range(11)]
    cv.drawRect(R(0,1170,W,800),P('#F3E7D0')); cv.drawRect(R(0,1170,W,20),P('#D9C7A4')); person(cv,215,1172,560,'side',t,hold=True)
    X0,X1,YT,YB=430,990,640,1170; top=790; cyc=[(1.0,1.6),(2.0,2.5)]; push=max([math.sin(math.pi*pr(u,a,b+.35))**.6 if a<u<b+.35 else 0 for a,b in cyc]); dr=eo(pr(u,.0,.5)); y=lerp(300,top-16,dr)+push*190+(9*math.sin(t*4) if not push else 0); devil(cv,720,y,1.15,rot=10*math.sin(t*3)*(1-push))
    cv.drawRect(R(X0,top,X1-X0,YB-top),P(shader=lin((0,top),(0,YB),[ci('#C29253',.72),ci('#7A5026',.92)]))); [cv.drawCircle(X0+20+(i*67)%(X1-X0-40),top+20+(i*41)%(YB-top-30),5,P('#F0CD8C',.6)) for i in range(50)]
    if push>0: cv.drawLine(720,-60,720,y-70,P(YD,stroke=54)); cv.drawCircle(720,y-66,36,P(SK))
    cv.drawPath(poly([(X0,YT),(X0,YB),(X1,YB),(X1,YT)],False),P('#E8FFFF',.9,stroke=14)); cv.drawLine(X0+34,YT+40,X0+34,YB-60,P('#FFFFFF',.45,stroke=12))
    hud(cv,"TOY TASMANIAN DEVIL","PUSHED" if push>.3 else "FLOATS",t,'#FFFFFF' if push<=.3 else '#FFC9A0',at=g("B1"))
def s_cinema(cv,t):
    u=t-g("B2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#4A0E1E','#1C060E']))); [cv.drawRect(R(i*90,0,45,H),P('#000000',.14)) for i in range(13)]; cols=['#F2A541','#3FA7A0','#E2604A','#7A6BC4','#D8D0B8']; hi=17; z=eio(pr(u,2.5,3.1))
    for i in range(35):
        r,c=divmod(i,7); x=105+c*126; y=400+r*142; p=back(pr(u,.1+i*.03,.35+i*.03)); cv.save(); cv.translate(x+57,y+62); cv.scale(p,p); rr(cv,-55,-64,110,128,10,P(mix(cols[(i*3+r)%5],'#2A1016',.62*z if i!=hi else 0))); q=random.Random(i)
        k=(i*5)%4; w=P('#FFFFFF',.85-.6*z)
        if i!=hi: (cv.drawCircle(0,-8,26,w) if k==0 else cv.drawPath(poly([(0,-40),(32,24),(-32,24)]),w) if k==1 else cv.drawRect(R(-26,-34,52,56),w) if k==2 else cv.drawPath(poly([(-30,-30),(30,-30),(0,24)]),w)); rr(cv,-36,40,72,9,4,w)
        cv.restore()
    r,c=divmod(hi,7); x,y=105+c*126+57,400+r*142+62
    if u>.7: s=1+2.5*back(z); cv.save(); cv.translate(lerp(x,540,z),lerp(y,760,z)); cv.scale(s,s); cv.rotate(-3*z); rr(cv,-55,-64,110,128,10,P('#FFE9B8')); cv.save(); cv.clipRect(R(-55,-64,110,128)); cv.drawCircle(20,-30,20,P('#FF7A3C')); cv.drawLine(0,40,0,-6+3*math.sin(t*8),P(Y,stroke=15)); [cv.drawLine(0,-8+3*math.sin(t*8),a,-26+3*math.sin(t*8)+abs(a)*.4,P(SK,stroke=5)) for a in(-9,-3,3,9)]; cv.drawRect(R(-55,14,110,60),P('#B98A4C')); cv.drawOval(R(-26,8,52,14),P('#8A5A2A')); text(cv,"QUICKSAND!",0,50,'bc9',23,'#FFFFFF',z,'c'); cv.restore(); cv.restore()
    hud(cv,"1960s MOVIES","1 IN 35",t,'#FFC629',at=g("B2")+.1); person(cv,930,1250,230,'back',t)
def s_out(cv,t):
    u=t-g("C1"); sky(cv,t); sea(cv,t); ground(cv); a1=eio(pr(u,1.1,1.8)); a2=eio(pr(u,4.3,5.3)); wg=pr(u,2.0,2.5)*(1-a2); h=600; an=-52*a1-36*a2; wt=pr(u,3.3,4.6)
    sand(cv,t,1); q=skia.Path(); 
    cv.save(); cv.translate(560,SF+10-20*a2); cv.rotate(an+3*math.sin(t*6)*wg); cv.translate(0,h*.44)
    if wt>0: cv.drawOval(R(-130*wt,-h*.46,260*wt,h*.54),P('#57C7E8',.85*wt*(1-.6*a2),blur=14))
    person(cv,0,0,h,'side',t*1.3,walk=.95*wg); cv.restore()
    cv.save(); cv.clipPath(pool(),True); cv.drawRect(R(0,SF+4,W,520),P(shader=lin((0,SF),(0,SF+430),[ci('#C29253',.42),ci('#7A5026',.6)]))); 
    for i in range(18): q_=random.Random(i); p=(t*.8+q_.random())%1; X=540+q_.uniform(-40,300); wt>0 and cv.drawCircle(X,SF+20+230*p,11,P('#9BE8FF',wt*(1-p)*(1-a2)))
    cv.restore(); ripples(cv,t,560,120)
    st=0 if u<1.0 else 1 if u<2.1 else 2 if u<4.2 else 3; hud(cv,["HOW TO GET OUT","STEP 1","STEP 2","RESULT"][st],["STAY CALM","LEAN BACK","WIGGLE","FREE"][st],t,'#FFFFFF',at=g("C1"))
def s_wide(cv,t):
    u=t-g("D1"); z=lerp(3.0,1,eio(pr(u,.9,2.1))); cv.save(); cv.translate(330,830); cv.scale(z,z); cv.translate(-330,-830); ev=.35*pr(u,.9,2.3); sky(cv,t,ev)
    cv.drawRect(R(0,690,W,900),P('#F4D48E')); cv.drawRect(R(0,690,W,1300),P(shader=lin((0,690),(0,1500),[mix('#F4D48E','#E0A878',ev),'#D9A45E']))); q=skia.Path(); q.moveTo(1080,690); q.lineTo(560,690); q.cubicTo(700+14*math.sin(t*2),820,620,960,800+18*math.sin(t*1.6),1120); q.cubicTo(880,1300,840,1500,980,1920); q.lineTo(1080,1920); q.close(); cv.drawPath(q,P('#FFFFFF',stroke=34)); cv.drawPath(q,P(shader=lin((0,690),(0,1500),['#1389B8','#3CC7CF'])))
    [cv.drawLine(860+(i*67)%200,760+i*62+8*math.sin(t*2+i),930+(i*67)%200,760+i*62+8*math.sin(t*2+i),P('#FFFFFF',.6,stroke=5)) for i in range(12)]
    cv.drawOval(R(210,815,240,56),P('#A87640')); cv.save(); cv.clipRect(R(0,0,W,838)); person(cv,330,905,150,'front',t,look=1.4 if u>1.2 else 0); cv.restore(); cv.drawOval(R(282,826,96,24),P('#8A5A2A')); 
    cv.drawLine(140,1120,140,960,P('#7A4A22',stroke=16)); rr(cv,40,900,230,100,12,P('#FFFFFF')); text(cv,"BEACH",155,972,'bc9',74,'#0E8F9A',1,'c')
    for i in range(3): x=400+i*150+t*30; y=480+i*46; f=14*math.sin(t*9+i); cv.drawPath(poly([(x-34,y-f),(x,y),(x+34,y-f)],False),P('#25323A',stroke=7))
    cv.restore()
def water(cv,t,lv,edge=-200):
    """flat rising water over the sand, lv = height in px above the surface"""
    q=skia.Path(); q.moveTo(W,SF+6); q.lineTo(edge,SF+6); [q.lineTo(x,SF-lv*min(1,max(0,(x-edge)/260))+9*math.sin(x*.016+t*3)) for x in range(int(edge),W+20,20)]; q.close(); cv.drawPath(q,P('#1FA6C4',.72)); [cv.drawLine(x,SF-lv*min(1,max(0,(x-edge)/260))+9*math.sin(x*.016+t*3),x+20,SF-lv*min(1,max(0,(x+20-edge)/260))+9*math.sin((x+20)*.016+t*3),P('#FFFFFF',.9,stroke=10)) for x in range(int(edge),W+20,20)]
def s_tide(cv,t):
    u=t-g("D2"); ev=lerp(.45,1,pr(u,0,1.8)); sky(cv,t,ev); sea(cv,t,ev); ground(cv,ev*.7); h=560; stuck(cv,540,h,t,.46,look=2.2); sand(cv,t,.66); water(cv,t,lerp(40,110,pr(u,.2,1.8)),lerp(1000,-260,eio(pr(u,0,1.5)))); hud(cv,"HIGH TIDE","COMING",t,'#FFFFFF',at=g("D2"))
def s_last(cv,t):
    u=t-g("E1"); sky(cv,t,1); sea(cv,t,1); ground(cv,.7); h=560; lv=lerp(110,150,pr(u,0,2.3)); w=pr(u,.15,.4); cv.save(); cv.translate(540,SF); cv.rotate(7*math.sin(t*19)*w); cv.translate(-540,-SF); person(cv,540,SF+h*.46,h,'front',t*2.2,walk=w); cv.restore(); sand(cv,t,.6); water(cv,t,lv)
    x=lerp(1180,800,eo(pr(u,.5,2.2))); y=SF-lv+10*math.sin(t*3); cv.save(); cv.translate(x,y); cv.rotate(6*math.sin(t*3)); cv.drawOval(R(-70,-62,150,80),P('#FFD93B')); cv.drawCircle(-52,-84,42,P('#FFD93B')); cv.drawPath(poly([(-90,-88),(-128,-76),(-90,-66)]),P('#FF7A3C')); cv.drawCircle(-62,-94,7,P('#1a1010')); cv.drawOval(R(-4,-46,66,40),P('#F2B91E')); cv.restore()
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("H2",s_open),("A1",s_movie),("A2",s_float),("B1",s_car),("B2",s_lab),("C1",s_cinema),("D1",s_out),("D2",s_wide),("E1",s_tide)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_last(cv,t)
    finish(cv,f,v=.26,g=.10); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
