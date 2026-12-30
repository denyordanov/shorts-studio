import sys; sys.path[:0]=["."]
from common import *; from globe import globe
EP="007_sun_out"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.75
rn=random.Random(6); ST=[(rn.random()*W,rn.random()*1500,rn.random()**3,rn.random()*6) for _ in range(260)]
FLK=[(rn.random(),rn.random(),rn.random(),rn.random()*6) for _ in range(150)]
IC='#A9DDF5'; HOT='#FF7A3C'
def stars(cv,t,a=1,y1=1500):
    for x,y,s,ph in ST:
        if y<y1: cv.drawCircle(x,y,1.2+3.2*s,P('#FFFFFF',a*(.35+.5*s+.15*math.sin(t*3+ph))))
def sun(cv,x,y,r,t,a=1,face=0):
    glow(cv,x,y,r*2.6,'#FFB02E',.75*a); q=[]
    for i in range(48): an=i*math.pi/24+t*.12; rr_=r*(1.0+(.10+.03*math.sin(t*4+i))*(i%2)); q.append((x+math.cos(an)*rr_,y+math.sin(an)*rr_))
    cv.drawPath(poly(q),P('#FFC02E',a)); cv.drawCircle(x,y,r*.94,P('#FFD94A',a,shader=rad((x-r*.2,y-r*.25),r*1.3,[ci('#FFF6B0',a),ci('#FFC629',a),ci('#FF8A1E',a)])))
def flakes(cv,t,a,v=240):
    for x,y,s,ph in FLK: cv.drawCircle((x*W+40*math.sin(t*.9+ph)+t*30)%W,(y*1500+t*v*(.5+s))%1500-20,3+7*s,P('#FFFFFF',a*(.4+.5*s)))
def park(cv,t,L=1,sn=0,win=0,cone=0,bund=0,sunxy=(820,330),look=0,mood=0,sunon=1):
    """the same hill all video long. L = daylight, sn = snow cover"""
    m=lambda c,k=.86: mix(mix(c,'#EAF4FF',sn*.0),'#070A18',(1-L)*k); s=lambda c: mix(c,'#E8F2FC',sn)
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),[mix('#03040E','#3FA9E6',L),mix('#0C1230','#BFEBF7',L)]))); 
    if L<.9: stars(cv,t,1-L,1050)
    if sunon and L>.5: sun(cv,*sunxy,105,t)
    if L>.3: [cv.drawCircle(x+dx*k+t*9,y+dy*k,r*k,P('#FFFFFF',.93*L)) for x,y,k in((150,470,1.0),(560,620,.7)) for dx,dy,r in((-70,8,46),(0,-14,66),(72,6,50),(20,22,52))]
    cv.drawRect(R(0,900,W,300),P(shader=lin((0,900),(0,1100),[m(s('#3F8FC4')),m(s('#2B6EA6'))])))
    for c,b,am,ph in(('#7CC17A',960,46,2.2),('#5FAE62',1030,38,.4)):
        q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,b-am*math.sin(x/240+ph)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P(m(s(c))))
    # house
    cv.save(); cv.translate(215,1010); rr(cv,-120,-150,240,190,6,P(m('#F1E3C8'))); cv.drawPath(poly([(-150,-140),(0,-270),(150,-140)]),P(m(s('#D65A43')))); rr(cv,-26,-60,56,100,6,P(m('#7A4A32'))); 
    for x in(-92,50): cv.drawRect(R(x,-110,46,46),P('#FFE08A' if win else m('#8CCBE8'))); win and glow(cv,x+23,-87,110,'#FFD25A',.55*win)
    cv.drawRect(R(66,-262,34,80),P(m('#A24A38'))); cv.restore()
    # big tree
    cv.save(); cv.translate(880,1090); cv.drawPath(poly([(-34,20),(-20,-230),(20,-230),(34,20)]),P(m('#7A5233'))); [cv.drawCircle(x,y,r,P(m(mix(c,'#F2F8FF',sn*.75)))) for x,y,r,c in((-90,-270,96,'#3F9150'),(90,-280,100,'#3A8549'),(0,-360,130,'#4BA35B'),(10,-240,100,'#46994F'))]; cv.restore()
    q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,1170-34*math.sin(x/W*math.pi)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P(shader=lin((0,1140),(0,H),[m(s('#58B25C')),m(mix('#2F7A41','#9FB9D6',sn))])))
    for i in range(34): q_=random.Random(i*7+3); x=q_.uniform(0,W); y=q_.uniform(1200,1850); cv.drawCircle(x,y,7,P(m(['#FFFFFF','#FFD34D','#FF8A7A'][i%3]),1-sn))
    j=5*math.sin(t*60)*bund; cv.save(); cv.translate(540+j,1160); person(cv,0,0,330,'front',t,look=look,dark=(1-L)*.45)
    if bund: rr(cv,-60,-232,120,44,20,P(m('#D8452F'))); rr(cv,28,-214,38,110,14,P(m('#B5371F'))); [cv.drawCircle(18+30*((t*1.3+i/3)%1),-262-60*((t*1.3+i/3)%1),8+18*((t*1.3+i/3)%1),P('#FFFFFF',.5*(1-(t*1.3+i/3)%1),blur=5)) for i in range(3)]
    if cone: cv.drawPath(poly([(62,-128),(98,-128),(80,-66)]),P('#D9A05A')); cv.drawCircle(80,-138,24,P('#FF9DB5')); cv.drawCircle(80,-164,18,P('#FFF3DC'))
    cv.restore()
def clock(s_): return f"{int(s_)//60}:{int(s_)%60:02d}"
def s_pop(cv,t):
    if t<1.28:
        cv.drawRect(R(0,0,W,H),P('#04040E')); stars(cv,t); k=pr(t,.42,.56); r=430*(1+.05*math.sin(t*8))
        if k<1: cv.save(); cv.translate(540,760); z=(1+.25*k)*(1-k**3); cv.scale(z,z); cv.translate(-540,-760); sun(cv,540,760,r,t); cv.restore()
        if k>=1:
            u=pr(t,.55,1.15); cv.drawCircle(540,760,lerp(60,900,eo(u)),P('#FFE9A0',(1-u)*.8,stroke=26*(1-u)+2)); [cv.drawCircle(540+math.cos(i*.7)*lerp(80,620,eo(u))*(.6+.4*((i*7)%5)/5),760+math.sin(i*.7)*lerp(80,620,eo(u))*(.6+.4*((i*7)%5)/5),9*(1-u),P('#FFC629')) for i in range(26)]
        cv.save(); cv.translate(890,1130); globe(cv,20+t*30,18,0,0,k=.17); cv.restore()
    else: s_day(cv,t)
def s_day(cv,t):
    cd=500*(1-pr(t,1.28,g("A1")-.02)); park(cv,t,1,cone=1,look=math.sin(t*1.6)); hud(cv,"UNTIL YOU KNOW",clock(cd),t,'#FFFFFF' if cd>60 else '#FFE36A',at=1.3)
def s_dark(cv,t):
    u=t-g("A1"); on=1 if u<.62 else 0; w=pr(u,1.6,1.7)*(1 if (u>1.9 or int(u*30)%2) else .3); park(cv,t,on,win=w if not on else 0,cone=1,look=0 if u<1.2 else math.sin(u*5)); 
    if .62<u<.85: cv.drawRect(R(0,0,W,H),P('#000000',1-pr(u,.7,.85)))
    hud(cv,"SUNLIGHT","ON" if on else "OFF",t,'#FFFFFF' if on else '#FF6A5A',at=g("A1"))
def s_moon(cv,t):
    u=t-g("A2"); k=pr(u,.75,.95); mr=back(pr(u,1.75,2.05)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1300),['#04061A','#101A44']))); stars(cv,t,1,1000)
    cx,cy,r=540,620,250
    if mr>0: cv.save(); cv.translate(cx,cy); cv.rotate(18); cv.scale(mr,mr); rr(cv,-38,r+20,76,330,34,P('#C98A3A')); rr(cv,-24,r+30,20,300,10,P('#E9B566')); cv.drawCircle(0,0,r+44,P('#C98A3A')); cv.drawCircle(0,0,r+26,P('#E9B566')); cv.restore()
    glow(cv,cx,cy,520,'#DCE6FF',.55*(1-k)); cv.drawCircle(cx,cy,r,P(mix('#F2F0E2','#0D1024',k))); [cv.drawCircle(cx+x,cy+y,q,P(mix('#CFCBB8','#080A18',k))) for x,y,q in((-90,-70,52),(70,-110,34),(100,60,62),(-40,90,40),(-130,60,26),(10,-10,24))]; cv.drawCircle(cx,cy,r,P('#5A6AA8',.6*k,stroke=5))
    if mr>.5: [cv.drawLine(cx-120+i*60,cy+60,cx-20+i*60,cy-80,P('#FFFFFF',.28,stroke=16)) for i in range(2)]
    cv.drawRect(R(0,1080,W,900),P(shader=lin((0,1080),(0,1700),['#0C1740','#050818']))); [cv.drawLine(540-q*(60+i*13),1110+i*34,540+q*(60+i*13),1110+i*34,P('#E8ECFF',.5*(1-k)*(1-i/12),stroke=9)) for i in range(12) for q in[.6+.4*math.sin(t*3+i*1.7)]]
    person(cv,200,1180,220,'back',t,dark=.35); hud(cv,"THE MOON","OFF" if k>.5 else "ON",t,'#FF6A5A' if k>.5 else '#FFFFFF',at=g("A2"))
def s_jup(cv,t):
    u=t-g("A3"); L=e("A3")-g("A3"); off=pr(u,2.45,2.6); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1300),['#0A0618','#241338']))); stars(cv,t,1,1000)
    if off<1:
        cv.save(); c=skia.Path(); c.addCircle(660,560,230); glow(cv,660,560,430,'#F2B27A',.5*(1-off)); cv.saveLayerAlpha(None,int(255*(1-off))); cv.clipPath(c,True); cv.drawRect(R(400,300,520,520),P('#E8C49A')); [cv.drawRect(R(400,y+8*math.sin(t+y),520,h),P(c_)) for y,h,c_ in((345,34,'#C98A5C'),(415,54,'#F4E2C4'),(490,46,'#B8704A'),(575,30,'#F4E2C4'),(620,58,'#C98A5C'),(710,40,'#A8633F'))]; sx=660+((t*60)%620)-310; cv.drawOval(R(sx-60,600,120,64),P('#C4502F')); cv.drawOval(R(sx-40,612,80,40),P('#E27A52')); cv.drawRect(R(400,300,520,520),P('#000000',1,shader=rad((590,480),330,[ci('#000000',0),ci('#000000',.7)],[.4,1]))); cv.restore(); cv.restore()
    else: cv.drawCircle(660,560,230,P('#4A3A68',.8,stroke=4))
    q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,1150-50*math.sin(x/W*math.pi*1.2)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P('#0C0716')); person(cv,250,1150,280,'back',t,dark=.3)
    cv.save(); cv.translate(420,1000); cv.rotate(-52); rr(cv,-120,-30,270,60,14,P('#5C5F86')); rr(cv,130,-38,40,76,10,P('#8A8FC0')); rr(cv,-150,-18,40,36,8,P('#8A8FC0')); cv.restore(); [cv.drawLine(420,1010,420+x,1140,P('#8A8FC0',stroke=11)) for x in(-60,0,60)]
    mn=int(70*pr(u,.2,2.4)); hud(cv,"JUPITER",f"+{mn} MIN" if off<.5 else "GONE",t,'#FFFFFF' if off<.5 else '#FF6A5A',at=g("A3"))
def s_fly(cv,t):
    u=t-g("B1"); go=1.75; cv.drawRect(R(0,0,W,H),P(shader=rad((540,700),1200,['#12183E','#060818']))); stars(cv,t); cx,cy,r=430,900,330
    n=60; [cv.drawArc(R(cx-r,cy-r,2*r,2*r),i*6,3.2,False,P('#8FA6FF',.55,stroke=6)) for i in range(n)]; cv.drawCircle(cx,cy,70,P('#8FA6FF',.35,stroke=5)); text(cv,"NO SUN",cx,cy+24,'bc9',62,'#8FA6FF',.8,'c')
    an=lerp(200,360,pr(u,0,go)) if u<go else 360; a=math.radians(an); x,y=cx+math.cos(a)*r,cy+math.sin(a)*r
    if u>=go: d=(u-go)*260; y=cy+0+0; x=cx+r; y=cy+min(d,0) ; y=cy-0+0; y=cy+0; y=cy+0; 
    if u>=go:
        d=eio(pr(u,go,go+.5))*60+max(0,u-go-.2)*118; y=cy-d*-1*0-d; 
        cv.drawLine(cx+r,cy,cx+r,y+70,P(HOT,stroke=12)); [cv.drawPath(poly([(cx+r-34,yy+30),(cx+r,yy),(cx+r+34,yy+30)],False),P(HOT,.9*(1-k_/3),stroke=12)) for k_ in range(3) for yy in[y-150-k_*46-20*math.sin(t*6)]]; [cv.drawLine(x+q,y+90+(i*61+t*700)%360,x+q,y+150+(i*61+t*700)%360,P('#FFFFFF',.35,stroke=5)) for i,q in enumerate((-70,-34,0,34,70))]
    globe(cv,t*40,18,x,y,k=.24); person(cv,x,y-98,96,'front',t,look=math.sin(t*4))
    if u>=go: hud(cv,"EARTH, STRAIGHT AHEAD","67,000 MPH",t,at=g("B1")+go,size=128)
    else: hud(cv,"EARTH","NO LEASH",t,at=g("B1"))
def s_cold(cv,t):
    u=t-g("C1"); a=eio(pr(u,.3,1.9)); b=eio(pr(u,2.7,3.9)); f=lerp(59,0,a)-100*b; park(cv,t,.36,sn=max(a,.15),win=1,bund=1,look=0); flakes(cv,t,.9*a,240+300*b); cv.drawRect(R(0,0,W,H),P('#8FC8FF',.10*a+.10*b))
    x,y0,y1=985,420,1000; cv.drawRoundRect(R(x-26,y0,52,y1-y0+30),26,26,P('#FFFFFF',.92)); cv.drawCircle(x,y1+56,52,P('#FFFFFF',.92)); h=(f+130)/200*(y1-y0); c=mix('#4AA8FF','#FF5A3C',pr(f,-40,60)); cv.drawRoundRect(R(x-12,y1-h,24,h+40),12,12,P(c)); cv.drawCircle(x,y1+56,38,P(c)); [cv.drawLine(x-26,y0+40+i*70,x-8,y0+40+i*70,P('#22304a',.6,stroke=4)) for i in range(8)]
    hud(cv,"1 WEEK" if b<=0 else "1 YEAR",f"{int(round(f))}°F",t,IC if f<32 else '#FFFFFF',at=g("C1"))
def s_tree(cv,t):
    u=t-g("C2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1100),['#050818','#1B2A56']))); stars(cv,t,.9,900); cv.drawRect(R(0,1060,W,900),P(shader=lin((0,1060),(0,1750),['#5A4334','#1C1210']))); q=skia.Path(); q.moveTo(0,1110); [q.lineTo(x,1040-24*math.sin(x/170+1)) for x in range(0,W+20,20)]; q.lineTo(W,1110); q.close(); cv.drawPath(q,P('#E2EDF8'))
    tr=skia.Path(); tr.moveTo(420,1080); tr.cubicTo(470,900,470,700,440,560); tr.lineTo(640,560); tr.cubicTo(610,700,610,900,660,1080); tr.close(); 
    for a,b,c_,d,w in((520,700,300,470,60),(560,680,800,440,60),(540,620,520,330,56),(300,470,210,360,34),(300,470,360,330,30),(800,440,880,320,34),(800,440,730,300,30)): cv.drawLine(a,b,c_,d,P('#6B4630',stroke=w)); cv.drawLine(a-6,b-w*.42,c_-6,d-w*.42,P('#E2EDF8',.9,stroke=9))
    roots=[((470,1080),(330,1190),(200,1230)),((520,1090),(470,1260),(400,1420)),((560,1090),(620,1270),(700,1430)),((610,1080),(760,1180),(900,1220))]
    for a,b,c_ in roots: r=skia.Path(); r.moveTo(*a); r.quadTo(*b,*c_); cv.drawPath(r,P('#6B4630',stroke=40))
    cv.drawPath(tr,P('#6B4630')); cut=skia.Path(); cut.addRoundRect(R(488,640,104,400),50,50); cv.drawPath(cut,P('#2A1710')); lv=.92-.10*pr(u,1,4); cv.save(); cv.clipPath(cut,True); cv.drawRect(R(488,1040-400*lv,104,420),P(shader=lin((0,640),(0,1040),['#FFD85A','#FF9A2E']))); [cv.drawCircle(500+(i*37)%84,1030-((t*70+i*53)%360),6+i%3*3,P('#FFF3B8',.8)) for i in range(12)]; cv.restore(); glow(cv,540,860,300,'#FFC02E',.35+.08*math.sin(t*3))
    for a,b,c_ in roots:
        for i in range(4): p=(1-((t*.45+i/4)%1)); x=(1-p)**2*a[0]+2*(1-p)*p*b[0]+p*p*c_[0]; y=(1-p)**2*a[1]+2*(1-p)*p*b[1]+p*p*c_[1]; cv.drawCircle(x,y,10,P('#FFD85A',.95)); glow(cv,x,y,40,'#FFC02E',.4)
    person(cv,850,1062,230,'side',t,dark=.25); flakes(cv,t,.55,120); yr=int(1+39*eio(pr(u,1.6,4.2))); hud(cv,"TREE STILL ALIVE",f"YEAR {yr}",t,'#FFD85A',at=g("C2"))
def fish(cv,x,y,s,c,t):
    cv.save(); cv.translate(x,y); cv.scale(s,abs(s)); w=8*math.sin(t*9+x); cv.drawPath(poly([(-46,0),(-86,-30+w),(-86,30+w)]),P(mix(c,'#000000',.15))); cv.drawOval(R(-56,-30,112,60),P(c)); cv.drawCircle(30,-6,7,P('#ffffff')); cv.drawCircle(32,-6,4,P('#111111')); cv.restore()
def s_ocean(cv,t):
    u=t-g("D1"); fz=eio(pr(u,.2,1.5)); bl=eio(pr(u,2.0,2.8)); yr=pr(u,4.6,7.4); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,600),['#04061A','#152453']))); stars(cv,t,1,520); cv.drawRect(R(0,560,W,H),P(shader=lin((0,560),(0,H),['#1C6FA8','#0A2F62','#04122E']))); [cv.drawOval(R(140+i*330-60,960+i*40,280,60),P('#4FB0E0',.12,blur=18)) for i in range(3)]
    for i,(y,s,c,v) in enumerate(((880,1.0,'#FF9A4A',70),(1010,-.8,'#7CE0C8',-90),(1120,.7,'#F7D65A',110),(1230,-1.1,'#E87AA0',-60),(1560,.9,'#8FB4FF',80))): fish(cv,(i*260+t*v)%1300-110,y+14*math.sin(t*2+i),s,c,t)
    th=lerp(6,190,fz); cv.drawRect(R(0,560,W,th),P(shader=lin((0,560),(0,560+th),['#F2FAFF','#9FD6F2']))); [cv.drawLine(x,560,x+30*math.sin(x),560+th*.7,P('#7FBFE0',.6*fz,stroke=4)) for x in range(60,W,140)]
    if bl>0:
        off=lerp(-1150,0,bl); cv.save(); cv.translate(off,0); q=skia.Path(); q.moveTo(-10,540); q.lineTo(W+10,540); q.lineTo(W+10,740); [q.quadTo(x-45,790,x-90,740) for x in range(W+10,0,-90)]; q.lineTo(-10,740); q.close(); cv.drawPath(q,P('#C9524A')); cv.save(); cv.clipPath(q,True); [cv.drawRect(R(x*110+(j%2)*55-55,540+j*70,55,70),P(['#F3E3C2','#4F86C2','#E9A84A'][(x+j)%3],.95)) for x in range(-1,12) for j in range(4)]; [cv.drawLine(0,540+j*70,W,540+j*70,P('#ffffff',.5,stroke=3)) for j in range(4)]; cv.restore(); cv.drawPath(q,P('#7E2F2A',.6,stroke=6)); cv.restore()
    person(cv,840,562-22*bl,240,'front',t,look=math.sin(t*2),dark=.2)
    if u<4.5: hud(cv,"THE OCEAN","FROZEN" if fz>.6 else "FREEZING",t,IC,at=g("D1"))
    else: hud(cv,"STILL LIQUID FOR",f"{int(lerp(1,100000,eio(yr))):,} YRS" if yr<1 else "100,000s YRS",t,IC,at=g("D1")+4.5,size=124)
def s_iceland(cv,t):
    u=t-g("D2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1000),['#050818','#1C2C5C']))); stars(cv,t,1,820); cv.drawPath(poly([(-60,1000),(260,560),(380,700),(560,480),(860,1000)]),P('#26345E')); cv.drawPath(poly([(180,670),(260,560),(330,641),(290,690),(240,650)]),P('#E8F2FC')); cv.drawPath(poly([(470,592),(560,480),(640,620),(580,650),(530,610)]),P('#E8F2FC'))
    cv.drawRect(R(0,980,W,1000),P(shader=lin((0,980),(0,H),['#4A3A3A','#6A2A1E','#D8481E']))); cv.drawRect(R(0,960,W,50),P('#E8F2FC'))
    for i in range(5): p=skia.Path(); x=130+i*210; p.moveTo(x,H); [p.lineTo(x+26*math.sin(y/70+t*2+i),y) for y in range(H,1180,-20)]; cv.drawPath(p,P('#FFB04A',.55,stroke=20)); cv.drawPath(p,P('#FF6A2E',.35,blur=16,stroke=46))
    # houses with warm pipes
    for i,(x,c) in enumerate(((150,'#D65A43'),(390,'#4F8AC2'),(925,'#E9B04A'))):
        cv.drawLine(x,1010,x,1230,P('#FF8A3C',stroke=14)); rr(cv,x-88,820,176,150,6,P('#F1E3C8')); cv.drawPath(poly([(x-108,826),(x,730),(x+108,826)]),P(c)); [cv.drawRect(R(x+q,860,44,44),P('#FFE08A')) for q in(-62,18)]; glow(cv,x,880,190,'#FFC04A',.4); [cv.drawCircle(x+44+20*math.sin(t+j),720-((t*60+j*60)%180),16+((t*60+j*60)%180)*.12,P('#FFFFFF',.25*(1-((t*60+j*60)%180)/180),blur=7)) for j in range(3)]
    # hot spring with you in it
    q=skia.Path(); q.addOval(R(520,945,300,120)); cv.drawPath(q,P('#8A8478')); cv.save(); cv.translate(670,1010+5*math.sin(t*2)); c=skia.Path(); c.addRect(R(-200,-300,400,298)); cv.clipPath(c); person(cv,0,96,240,'front',t,look=math.sin(t*1.4)); cv.restore(); cv.drawOval(R(540,972,260,84),P('#5FD0E6',.93)); [cv.drawCircle(560+j*50+14*math.sin(t*2+j),960-((t*70+j*47)%230),20+((t*70+j*47)%230)*.16,P('#FFFFFF',.34*(1-((t*70+j*47)%230)/230),blur=9)) for j in range(6)]
    n=int(87*eo(pr(u,1.6,3.0))); hud(cv,"ICELAND","COZY",t,'#FFC98A',at=g("D2")); p=pr(u,1.5,1.8); text(cv,"ROCK-HEATED HOMES",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=3,sh=8); text(cv,f"{n}%",1000,300,'bc9',136,HOT,p,'r',sh=14)
def s_vent(cv,t):
    u=t-g("E1"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#020611','#06182C','#0A1A22']))); [cv.drawCircle(x,(y-t*20)%1500,1.5+3*s,P('#BFE8FF',.25)) for x,y,s,_ in ST[:90]]
    glow(cv,560,1130,620,'#FF7A2E',.30+.05*math.sin(t*4)); q=skia.Path(); q.moveTo(0,H); q.lineTo(0,1190); q.cubicTo(200,1150,350,1190,430,1120); q.lineTo(480,780); q.lineTo(520,770); q.lineTo(600,775); q.lineTo(640,790); q.lineTo(710,1130); q.cubicTo(820,1190,960,1150,W,1180); q.lineTo(W,H); q.close(); cv.drawPath(q,P(shader=lin((0,760),(0,1500),['#4A3A3E','#1A1216']))); cv.drawOval(R(486,760,150,34),P('#FF8A3C'))
    for i in range(16): p=(t*.45+i/16)%1; cv.drawCircle(560+math.sin(i*2+t*1.4)*(20+90*p),770-p*560,26+80*p,P('#20242E',.55*(1-p),blur=16))
    # microbes that do not care
    for i,(x,y,r,c) in enumerate(((250,1010,74,'#7CF0B4'),(830,980,88,'#FFB45A'),(370,820,50,'#FF8FC0'),(900,760,46,'#8FC4FF'),(170,800,42,'#E2F07A'))):
        a=pr(u,.5+i*.12,.8+i*.12); by=10*math.sin(t*2+i); cv.save(); cv.translate(x,y+by); cv.scale(back(a),back(a)); glow(cv,0,0,r*2.2,c,.35); [cv.drawLine(math.cos(k*.9+i)*r*.9,math.sin(k*.9+i)*r*.9,math.cos(k*.9+i)*r*1.35+6*math.sin(t*6+k),math.sin(k*.9+i)*r*1.35,P(c,.8,stroke=7)) for k in range(7)]; cv.drawOval(R(-r,-r*.86,2*r,r*1.72),P(c)); cv.drawOval(R(-r*.7,-r*.66,r*.7,r*.4),P('#ffffff',.45)); [cv.drawArc(R(s*r*.34-r*.17,-r*.10,r*.34,r*.24),10,160,False,P('#1a2a2a',stroke=max(4,r*.07))) for s in(-1,1)]; cv.drawArc(R(-r*.2,r*.16,r*.4,r*.24),20,140,False,P('#1a2a2a',stroke=max(4,r*.07))); cv.restore()
    hud(cv,"SUNLIGHT NEEDED","ZERO",t,'#7CF0B4',at=g("E1")); k=back(pr(u,3.5,3.75)); 
    if k>0: cv.save(); cv.translate(800,560); cv.scale(k,k); cv.drawPath(poly([(0,60),(64,60),(76,150)]),P('#FFFFFF')); rr(cv,-225,-72,450,144,44,P('#FFFFFF')); text(cv,"WHAT SUN?",0,34,'bc9',92,'#0A1A22',1,'c'); cv.restore()
def s_loop(cv,t):
    u=t-g("E2"); L=END-g("E2"); z=pr(t,END-.75,END-.02)**2*1.0; k=math.exp(lerp(0,math.log(430/105),z)); cv.save(); cv.translate(lerp(820,540,z),lerp(330,760,z)); cv.scale(k,k); cv.translate(-820,-330); park(cv,t,1,cone=1,look=lerp(0,1.6,pr(u,.6,1.2))); cv.restore()
    if z>0: cv.drawRect(R(0,0,W,H),P('#04040E',eio(pr(z,.5,1)))); cv.save(); cv.translate(0,0); sun(cv,lerp(820,540,z),lerp(330,760,z),105*k,t*(1-z),a=1); cv.restore()
    if z<.3: hud(cv,"UNTIL YOU KNOW",clock(80-u*6),t,'#FFE36A',at=g("E2"))
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("H2",s_pop),("A1",s_day),("A2",s_dark),("A3",s_moon),("B1",s_jup),("C1",s_fly),("C2",s_cold),("D1",s_tree),("D2",s_ocean),("E1",s_iceland),("E2",s_vent)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_loop(cv,t)
    finish(cv,f,v=.36,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
