import sys; sys.path[:0]=["."]
from common import *; from face import *; from globe import globe
EP="004_no_suit"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.65
rn=random.Random(8); ST=[(rn.random()*W,rn.random()*H,rn.random()**3,rn.random()*6) for _ in range(230)]
INK='#03040C'; TEAL='#5FE3D0'; HOT='#FF5A3C'
def space(cv,t,dx=0,dy=0,top=INK,bot='#0B1030'):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),[top,bot])))
    for x,y,s,ph in ST: cv.drawCircle((x+dx*(.3+s))%W,(y+dy*(.3+s))%H,1.1+3.2*s,P('#FFFFFF',.35+.5*s+.15*math.sin(t*3+ph)))
def limb(cv,t,y=1180,r=1900,sp=2.4,lon=20):
    """the edge of the Earth, seen from orbit"""
    cy=y+r; glow(cv,540,cy,r*1.13,'#4FB4FF',.75); q=skia.Path(); q.addCircle(540,cy,r); cv.save(); cv.clipPath(q,True); cv.drawRect(R(0,y-10,W,H),P(shader=lin((0,y),(0,H),['#3C8FD0','#0E3F78'])))
    globe(cv,lon+t*sp,18,540,cy,k=r/430)
    for i in range(16):
        q_=random.Random(i); x=(q_.random()*1700+t*26*(1+q_.random()*.3))%1700-300; yy=y+70+q_.random()*620; w=q_.uniform(120,360); [cv.drawOval(R(x+j*w*.22,yy+q_.uniform(-14,14),w*.5,22+q_.random()*20),P('#FFFFFF',.33,blur=7)) for j in range(4)]
    cv.restore(); cv.drawCircle(540,cy,r,P('#BFEAFF',.95,blur=5,stroke=9)); cv.drawCircle(540,cy,r+22,P('#6CC6FF',.35,blur=16,stroke=30))
def door(cv,t,op):
    """round airlock hatch, op 0 shut .. 1 open"""
    cv.save(); hole=skia.Path(); hole.addCircle(540,800,400); cv.clipPath(hole,skia.ClipOp.kDifference,True)
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#66717F','#2E3642']))); [cv.drawLine(x,0,x,H,P('#222933',.8,stroke=5)) for x in(120,960)]; [cv.drawLine(0,y,W,y,P('#222933',.8,stroke=5)) for y in(230,1370,1660)]
    for i in range(40): cv.drawCircle([60,1020][i%2],60+i//2*98,8,P('#A9B4C0'))
    ring=skia.Path(); ring.addCircle(540,800,500); cv.save(); cv.clipPath(ring,True); [cv.drawPath(poly([(x,250),(x+62,250),(x-1040,1350),(x-1102,1350)]),P(Y)) if i%2==0 else cv.drawPath(poly([(x,250),(x+62,250),(x-1040,1350),(x-1102,1350)]),P('#15181D')) for i,x in enumerate(range(20,2240,62))]; cv.restore()
    cv.drawCircle(540,800,500,P('#1B2028',stroke=16)); cv.drawCircle(540,800,408,P('#1B2028',stroke=22)); r=.5+.5*math.sin(t*14); glow(cv,900,360,260,HOT,.7*r); cv.drawCircle(900,360,34,P(mix('#5a1712',HOT,r))); cv.drawRect(R(0,0,W,H),P(HOT,.10*r))
    cv.restore()
    if op<1:
        cv.save(); c=skia.Path(); c.addCircle(540,800,398); cv.clipPath(c,True)
        for s in(-1,1): cv.save(); cv.translate(s*400*op,0); cv.drawRect(R(540 if s>0 else 140,400,400,800),P(shader=lin((140,0),(940,0),['#8C98A6','#5C6774']))); cv.drawLine(540,400,540,1200,P('#1B2028',stroke=12)); rr(cv,540+s*150-60,700,120,200,16,P('#3A424E')); cv.restore()
        cv.restore()
def s_open(cv,t):
    op=eio(pr(t,.18,.62)); fly=pr(t,1.15,2.75); space(cv,t); limb(cv,t,980,1500)
    if fly>0: faller(cv,540+90*math.sin(fly*3),820-150*fly,lerp(560,150,eo(fly)),t,rot=fly*420,mood='scared')
    door(cv,t,op)
    if fly<=0: j=6*op*math.sin(t*60); person(cv,540+j,1330-60*pr(t,.9,1.15),620,'back',t)
    for i in range(int(26*op)):
        q=random.Random(i); u=(t*1.9+q.random())%1; a=q.uniform(0,6.28); d=lerp(900,120,u); cv.drawLine(540+math.cos(a)*d,800+math.sin(a)*d,540+math.cos(a)*(d+80),800+math.sin(a)*(d+80),P('#FFFFFF',.5*op*u*(1-pr(t,1.6,2.4)),stroke=5))
def ice(cv,x,y,s,a):
    for i in range(6):
        an=i*math.pi/3; dx,dy=math.cos(an)*s,math.sin(an)*s; cv.drawLine(x,y,x+dx,y+dy,P('#BFF0FF',a,stroke=9)); [cv.drawLine(x+dx*.6,y+dy*.6,x+dx*.6+math.cos(an+w)*s*.3,y+dy*.6+math.sin(an+w)*s*.3,P('#BFF0FF',a,stroke=7)) for w in(-1,1)]
def s_float(cv,t):
    u=t-g("H2"); space(cv,t,-t*30); limb(cv,t); faller(cv,540,850+18*math.sin(t*2),430,t,rot=10*math.sin(t*1.3),mood='wow',calm=.8)
    for k,(at,lab,x) in enumerate(((.12,"FREEZE",290),(1.15,"EXPLODE",790))):
        p=back(pr(u,at,at+.2)); c=pr(u,at+.42,at+.6)
        if p<=0: continue
        cv.save(); cv.translate(x,330); cv.scale(p,p); 
        if k==0: ice(cv,0,-10,86,1)
        else: cv.drawPath(poly([(math.cos(i*math.pi/9)*(100 if i%2 else 52),-10+math.sin(i*math.pi/9)*(100 if i%2 else 52)) for i in range(18)]),P(HOT)); cv.drawPath(poly([(math.cos(i*math.pi/9)*(56 if i%2 else 28),-10+math.sin(i*math.pi/9)*(56 if i%2 else 28)) for i in range(18)]),P('#FFD34D'))
        text(cv,lab,0,176,'bc9',84,'#FFFFFF',1,'c',sh=12)
        if c>0: cv.drawLine(-140,-110,-140+280*c,-110+300*c,P(HOT,stroke=26)); 
        if c>.5: k2=(c-.5)*2; cv.drawLine(140,-110,140-280*k2,-110+300*k2,P(HOT,stroke=26))
        cv.restore()
def s_thermos(cv,t):
    u=t-g("A1"); cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1250,['#1E4A63','#0C2236','#050B18']))); [cv.drawCircle(x,y,1+2.5*s,P('#fff' if 0 else '#ffffff',.4)) for x,y,s,_ in ST[:80]]
    k=eo(pr(u,0,.4)); z=pr(u,2.7,3.2); cv.save(); cv.translate(540,1262+500*(1-k)); cv.scale(.88,.88); 
    # cup
    rr(cv,-190,-1010,380,150,40,P('#C7472F')); cv.drawRect(R(-190,-930,380,26),P('#9C3322')); rr(cv,-250,-870,500,880,70,P(shader=lin((-250,0),(250,0),['#D9584085','#E76B4E','#A93A27']) if 0 else lin((-250,0),(250,0),['#C94B34','#EE7A5B','#9C3322'])))
    rr(cv,-205,-825,410,790,50,P('#07101F')); rr(cv,-150,-770,300,680,44,P(shader=lin((0,-770),(0,-90),['#FFB347','#C7541F'])))
    cv.save(); c=skia.Path(); c.addRoundRect(R(-150,-770,300,680),44,44); cv.clipPath(c,True); glow(cv,0,-420,360,'#FFF0B0',.7); [cv.drawCircle(-110+(i*53)%230,-120-((t*90+i*97)%640),6+i%3*4,P('#FFE9A8',.45)) for i in range(12)]; cv.restore()
    faller(cv,0,-420+12*math.sin(t*2),300,t,rot=5*math.sin(t*1.5),mood='calm',calm=1)
    for s in(-1,1):
        for i in range(4): p=(t*.9+i/4)%1; yy=-680+i*150; x0=s*(158+34*min(p*1.6,1)); cv.drawPath(poly([(x0-s*26,yy),(x0,yy-8),(x0-s*26,yy+22)],False),P('#FFC629',1-p,stroke=7))
    cv.restore()
    p=back(pr(u,.75,1.0)); 
    if p>0: cv.drawLine(708,745,850,600,P('#FFFFFF',p,stroke=5)); text(cv,"NOTHING",1010,580,'bc9',76*p,'#FFFFFF',1,'r',sh=10)
    hud(cv,"YOUR BODY","98.6°F",t,at=g("A1")+.2)
def s_lungs(cv,t):
    u=t-g("A2"); bang=2.95; b=pr(u,bang,bang+.5); fz=1 if u<bang else 0; cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1200,['#12333A','#071A20','#02070A']))); 
    for y in range(0,H,64): cv.drawLine(0,y,W,y,P(TEAL,.06,stroke=2))
    for x in range(0,W,64): cv.drawLine(x,0,x,H,P(TEAL,.06,stroke=2))
    sh=pr(u,1.6,bang)*9*fz; cv.save(); cv.translate(540+sh*math.sin(t*70),905); cv.scale(.86,.86)
    q=skia.Path(); q.moveTo(-120,-330); q.cubicTo(-330,-300,-400,-160,-400,480); q.lineTo(400,480); q.cubicTo(400,-160,330,-300,120,-330); q.close(); cv.drawPath(q,P(TEAL,.10)); cv.drawPath(q,P(TEAL,.7,stroke=8)); cv.drawOval(R(-150,-640,300,340),P(TEAL,.10)); cv.drawOval(R(-150,-640,300,340),P(TEAL,.7,stroke=8)); [cv.drawCircle(s*52,-490,20,P(TEAL)) for s in(-1,1)]
    if fz: [cv.drawCircle(s*104,-425,34+18*pr(u,1,2.6),P('#FF9A8A',.8)) for s in(-1,1)]; cv.drawLine(-26,-400,26,-400,P(TEAL,stroke=10))
    else: cv.drawOval(R(-34,-428,68,70),P('#FF9A8A'))
    cv.drawLine(0,-320,0,-190,P(TEAL,stroke=22)); s_=.72+.5*eio(pr(u,.3,bang)); col=mix('#FF9AA8',HOT,pr(u,1.4,bang))
    for s in(-1,1):
        cv.drawLine(0,-190,s*90,-120,P(TEAL,stroke=18)); cv.save(); cv.translate(s*(150+22*s_),40); cv.scale(s*s_,s_)
        if fz:
            q=skia.Path(); q.moveTo(-70,-190); q.cubicTo(40,-250,150,-60,150,150); q.cubicTo(140,250,-20,230,-90,170); q.cubicTo(-110,60,-100,-120,-70,-190); q.close(); cv.drawPath(q,P(col)); cv.drawOval(R(10,-130,50,110),P('#FFFFFF',.35)); cv.drawPath(q,P('#FFFFFF',.35,stroke=5))
        else:
            for i in range(11): a=i*.57; d=60+340*eo(b); cv.save(); cv.translate(math.cos(a)*d,math.sin(a)*d+200*b*b); cv.rotate(i*40+b*300); cv.drawPath(poly([(-26,-14),(24,-20),(12,24)]),P(HOT,1-.75*b)); cv.restore()
        cv.restore()
    cv.restore()
    if u>bang: cv.drawRect(R(0,0,W,H),P('#FFFFFF',.75*(1-pr(u,bang,bang+.22))))
    hud(cv,"HOLDING YOUR BREATH","BAD IDEA" if u>1.5 else "3... 2..." if u>.75 else "3...",t,HOT if u>1.5 else '#FFFFFF',at=g("A2"))
def s_tongue(cv,t):
    u=t-g("B1"); space(cv,t,t*20); limb(cv,t,1500,2200); z=1+.05*u; cv.save(); cv.translate(540,820); cv.scale(z,z); cv.translate(-540,-820); bigface(cv,t,op=1,lx=12*math.sin(t*2),ly=22,mouth='none',cy=760,k=1.02)
    cv.save(); cv.translate(540,760); cv.scale(1.02,1.02); q=skia.Path(); q.addOval(R(-86,96,172,120)); cv.drawPath(q,P('#4a1210')); k=eo(pr(u,0,.35)); tg=skia.Path(); tg.moveTo(-58,140); tg.cubicTo(-66,140+190*k,-40,160+230*k,0,160+230*k); tg.cubicTo(40,160+230*k,66,140+190*k,58,140); tg.close(); cv.drawPath(tg,P('#F0707E')); cv.drawLine(0,150,0,150+150*k,P('#C94A5E',stroke=6)); rr(cv,-60,98,120,24,8,P('#FFFFFF'))
    n=int(46*pr(u,.6,1.6))
    for i in range(n): q_=random.Random(i); p=(t*q_.uniform(.7,1.5)+q_.random())%1; x=q_.uniform(-52,52)*(1+p*1.4); y=170+q_.random()*200*k-p*q_.uniform(60,380); r=q_.uniform(6,19)*(1-.4*p); cv.drawCircle(x,y,r,P('#D8F4FF',.55*(1-p))); cv.drawCircle(x,y,r,P('#FFFFFF',.95*(1-p),stroke=4))
    cv.restore(); cv.restore()
    hud(cv,"AIR PRESSURE","ZERO",t,at=g("B1")); p=pr(u,1.8,2.1); text(cv,"SPIT BOILS AT",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=4,sh=8); text(cv,"BODY TEMP",1000,280,'bc9',108,HOT,p,'r',sh=14)
def s_1966(cv,t):
    u=t-g("B2"); fall=eio(pr(u,3.6,4.6)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#8d9a86','#4b5648']))); [cv.drawCircle(50+(i*122)%1000,110 if i<9 else 1290,15,P('#39423a')) for i in range(18)]
    cv.drawCircle(540,790,470,P('#2f382f')); cv.drawCircle(540,790,430,P(shader=rad((540,700),480,['#cfd8b8','#7e8b72','#3b463a']))); c=skia.Path(); c.addCircle(540,790,425); cv.save(); cv.clipPath(c,True); cv.drawRect(R(0,1050,W,400),P('#56614f')); [cv.drawLine(x,1050,540+(x-540)*2.2,1260,P('#3b463a',stroke=4)) for x in range(140,960,90)]
    cv.save(); cv.translate(540+250*fall,1130-30*fall); cv.rotate(-84*fall); m='#E4E8E6'; [rr(cv,s*46-32,-170,64,170,22,P(m if s<0 else '#BFC7C5')) for s in(-1,1)]; [rr(cv,s*48-40,-30,80,34,12,P('#4a4f4c')) for s in(-1,1)]; rr(cv,-104,-400,208,260,50,P(m)); cv.drawRect(R(20,-380,60,220),P('#BFC7C5',.7)); [cv.drawLine(s*96,-350,s*(134+20*fall),-230-80*fall,P(m if s<0 else '#BFC7C5',stroke=50)) for s in(-1,1)]; rr(cv,-54,-330,108,70,12,P('#7c8783')); [cv.drawCircle(-30+i*30,-295,9,P(['#e25a45','#f0c24a','#7fd08a'][i])) for i in range(3)]; cv.drawCircle(0,-470,98,P(m)); cv.drawOval(R(-70,-530,140,112),P('#2a3833')); cv.drawOval(R(-52,-518,60,34),P('#ffffff',.35))
    cv.restore()
    off=pr(u,1.2,1.5); hx0,hy0=540-104,850; ex,ey=lerp(hx0,250,off)+30*math.sin(t*22)*off,lerp(hy0,980,off)+44*math.cos(t*27)*off; h=skia.Path(); h.moveTo(120,640); h.cubicTo(180,900,300,760,ex,ey); cv.drawPath(h,P('#c9764a',stroke=26)); cv.drawCircle(ex,ey,19,P('#5a3626'))
    if off>0:
        for i in range(24): q=random.Random(i); p=(t*2.2+q.random())%1; cv.drawCircle(ex+p*q.uniform(20,280),ey+p*q.uniform(-120,60),10+44*p,P('#ffffff',.38*(1-p)*(1-pr(u,3.2,4.2)),blur=8))
    cv.restore(); cv.drawCircle(540,790,430,P('#1f261f',stroke=22)); cv.drawArc(R(150,400,780,780),200,60,False,P('#ffffff',.28,stroke=26))
    cv.drawRect(R(0,0,W,H),P('#b88a4a',.16)); hud(cv,"HOUSTON, NASA","1966",t,'#FFF3D6',at=g("B2"))
    p=pr(u,4.4,4.7); al=.5+.5*math.sin(t*16)
    if u>1.4: cv.drawCircle(940,230,38,P(mix('#5a1712',HOT,al))); glow(cv,940,230,170,HOT,.6*al)
def hand(cv,x,y,s,c1,c2):
    """fat cartoon hand, s = size"""
    cv.save(); cv.translate(x,y); cv.scale(s,s); 
    for i,(dx,l,a) in enumerate(((-72,150,-14),(-26,186,-4),(22,178,5),(68,140,15))): cv.save(); cv.translate(dx,-60); cv.rotate(a); rr(cv,-23,-l,46,l+40,23,P(c1)); rr(cv,-12,-l+10,24,28,11,P('#ffffff',.4)); cv.restore()
    cv.save(); cv.translate(96,20); cv.rotate(52); rr(cv,-25,-140,50,170,25,P(c2)); cv.restore(); rr(cv,-104,-100,208,220,72,P(c1)); [cv.drawArc(R(*q),a,b,False,P(c2,.8,stroke=7)) for q,a,b in(((20,-30,150,190),165,75),((-80,-120,150,110),25,75))]; cv.restore()
def s_hand(cv,t):
    u=t-g("C1"); 
    if u<1.55:
        space(cv,t,-t*30); limb(cv,t); k=eio(pr(u,.1,1.4)); cv.save(); cv.translate(540,760); cv.scale(1+.55*k,1+.14*k); cv.translate(-540,-760); faller(cv,540,760+14*math.sin(t*2),470,t,rot=8*math.sin(t*1.3),mood='scared',calm=.7); cv.restore(); hud(cv,"YOUR BODY","SWELLING",t,at=g("C1")); return
    v=u-1.55; jump=t>=g("C2")-.05; w=t-g("C2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#03050F','#0C2A5C','#6FB6E6'])))
    if not jump:
        q=skia.Path(); q.moveTo(0,1500); [q.lineTo(x,1330-120*math.sin(x/W*math.pi)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.lineTo(0,H); q.close(); cv.drawPath(q,P(shader=lin((0,1200),(0,H),['#CFEBFA','#5E93B8']))); k=eio(pr(v,3.9,5.7)); z=.92+.92*k; j=7*math.sin(t*46)*k*(1-pr(v,5.6,6.1)); 
        rr(cv,540-110-20*k,1010,220+40*k,500,40,P('#6E7F56')); rr(cv,540-128-14*k,985,256+28*k,60,20,P('#C9A24A')); hand(cv,540+j,900,z*1.25,mix('#E8B48E','#E06A5C',k),mix('#C98A64','#B8443C',k))
        if k<.98:
            pass
        hud(cv,"19 MILES UP","1960",t,at=g("C1")+1.55); p=pr(v,4.3,4.6); text(cv,"HAND SIZE",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=5,sh=8); text(cv,f"x{1+k:.1f}",1000,300,'bc9',136,HOT,p,'r',sh=14)
    else:
        q=skia.Path(); [(q.moveTo if x==0 else q.lineTo)(x,1420-90*math.sin(x/W*math.pi)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.lineTo(0,H); q.close(); cv.drawPath(q,P('#B98E62')); [cv.drawOval(R(i*150-60,1470+(i*53)%200,220,40),P('#FFFFFF',.55,blur=8)) for i in range(8)]
        y0=-150*eio(pr(w,.1,1.4)); cv.save(); cv.translate(230,0); q=skia.Path(); q.moveTo(330,40+y0); q.cubicTo(150,-420+y0,930,-420+y0,750,40+y0); q.quadTo(600,300+y0,540,400+y0); q.quadTo(480,300+y0,330,40+y0); cv.drawPath(q,P('#E9EEF2',.93)); [cv.drawLine(x,380+y0,x,470+y0,P('#dddddd',stroke=4)) for x in(490,590)]; rr(cv,450,460+y0,180,130,12,P('#59624a')); cv.drawRect(R(450,500+y0,180,14),P('#C9A24A')); cv.restore()
        y=640+eio(pr(w,.05,1.6))*520; cv.save(); cv.translate(760-180*pr(w,0,1.6),y); cv.rotate(-30+w*70); [cv.drawLine(s*20,40,s*44,120,P('#5C6B45',stroke=34)) for s in(-1,1)]; rr(cv,-50,-70,100,130,26,P('#73845A')); cv.drawLine(-44,-50,-110,-90,P('#73845A',stroke=30)); cv.drawLine(44,-50,104,-96,P('#5C6B45',stroke=30)); cv.drawCircle(114,-106,36,P('#E06A5C')); cv.drawCircle(-116,-96,17,P('#C9A24A')); cv.drawCircle(0,-108,48,P('#EDEFE8')); cv.drawOval(R(-32,-130,64,46),P('#20303a')); cv.restore()
        for i in range(16): q_=random.Random(i); x=q_.random()*W; yy=(q_.random()*2400-w*2600)%2400-300; cv.drawLine(x,yy,x,yy+180,P('#ffffff',.35,stroke=4))
        hud(cv,"JUMPED","ANYWAY",t,at=g("C2"))
def s_fade(cv,t):
    u=t-g("D1"); space(cv,t,-t*25); limb(cv,t,1240); k=pr(u,0,2.1); faller(cv,540,770+12*math.sin(t*2),430,t*(1-.7*k),rot=-14*k*3,mood='wow' if k<.62 else 'out',calm=.85+.15*k); r=lerp(1500,250,eio(k)); cv.drawRect(R(0,0,W,H),P('#000000',1,shader=rad((540,740),r,[ci('#000000',0),ci('#000000',.0),ci('#000000',.97)],[0,.45,1])))
    n=max(0,10-int(u*5.2)); hud(cv,"AWAKE FOR",f"{n} s",t,'#FFFFFF' if n>3 else HOT,at=g("D1"))
def s_rescue(cv,t):
    u=t-g("D2"); inside=u>3.15
    if not inside:
        k=eio(pr(u,.35,1.25)); pl=eio(pr(u,1.3,3.1)); space(cv,t,-t*25); limb(cv,t,1240); x0,y0=lerp(540,980,pl),lerp(770,560,pl); 
        rr(cv,960,240,420,700,60,P('#B9C3CC')); rr(cv,960,240,420,120,40,P('#D9E0E6')); cv.drawCircle(1090,600,150,P('#1B2028')); glow(cv,1090,600,260,'#FFE7A0',.8); cv.drawCircle(1080,600,120,P('#FFE7A0'))
        cv.save(); faller(cv,x0,y0,430*(1-.35*pl),t*.2,rot=-42+60*pl,mood='out',calm=1); cv.restore(); ax,ay=lerp(1100,x0+120*(1-.35*pl),k),lerp(560,y0-60,k); cv.drawLine(1100,600,ax,ay,P('#EFF3F5',stroke=64)); cv.drawLine(1100,626,ax,ay+18,P('#AEB8C0',stroke=14)); cv.drawCircle(ax-6,ay,46,P('#D2703C')); [cv.drawLine(ax-20,ay-22+i*22,ax-62,ay-24+i*22,P('#D2703C',stroke=20)) for i in range(3)]
        n=min(87,int(10+77*eio(pr(u,.3,3.1)))); hud(cv,"SECONDS OUTSIDE",str(n),t,TEAL,at=g("D2")); w=300*n/90; rr(cv,80,330,300,22,11,P('#ffffff',.25)); rr(cv,80,330,w,22,11,P(TEAL)); text(cv,"90",400,356,'bc9',44,'#ffffff',.9)
    else:
        v=u-3.15; cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#E9DCC4','#A98F6E']))); [rr(cv,60+i%3*330,430+i//3*300,300,270,24,P('#D8C6A6')) for i in range(9)]; cv.drawCircle(540,500,170,P('#7F6A4E')); cv.save(); c=skia.Path(); c.addCircle(540,500,146); cv.clipPath(c,True); cv.drawRect(R(390,350,300,300),P(INK)); globe(cv,20+t*4,18,620,640,k=.45); cv.restore(); y=1000+16*math.sin(t*2.2); person(cv,540,y+230,520,'front',t,look=math.sin(t*2)); 
        q=skia.Path(); q.moveTo(400,y-120); q.cubicTo(330,y+60,340,y+180,380,y+250); q.lineTo(700,y+250); q.cubicTo(740,y+180,750,y+60,680,y-120); q.quadTo(540,y-50,400,y-120); q.close(); cv.drawPath(q,P('#C9CED3')); cv.save(); cv.clipPath(q,True); [cv.drawPath(poly([(340+i*70,y-140),(390+i*70,y-140),(350+i*70,y+260)]),P('#FFFFFF' if i%2 else '#9AA3AB',.6)) for i in range(7)]; cv.restore()
        p=back(pr(v,.25,.5)); cv.save(); cv.translate(800,820); cv.rotate(8); cv.scale(p,p); rr(cv,-120,-58,240,116,20,P('#2F9E6B')); text(cv,"OK-ISH",0,30,'bc9',86,'#FFFFFF',1,'c'); cv.restore(); hud(cv,"PROBABLY","FINE",t,'#3A2A1A',at=g("D2")+3.15)
def boot(cv,x,y,s,rot,fire=0):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); q=skia.Path(); q.moveTo(-60,-120); q.lineTo(40,-120); q.lineTo(44,10); q.cubicTo(110,16,150,40,150,84); q.lineTo(-62,84); q.close(); cv.drawPath(q,P('#A34A2C')); cv.save(); cv.clipPath(q,True); cv.drawRect(R(-70,-124,46,220),P('#7E3520')); cv.drawOval(R(60,24,60,26),P('#ffffff',.3)); cv.restore(); rr(cv,-70,78,232,28,12,P('#3A1D14')); rr(cv,-70,-138,120,34,14,P(Y)); [cv.drawLine(-14,-70+i*30,36,-78+i*30,P('#FFE9C8',stroke=7)) for i in range(3)]; cv.restore()
def s_boot(cv,t):
    u=t-g("E1"); space(cv,t,-t*160); limb(cv,t,1120,1700,sp=16); 
    for i in range(12): q=random.Random(i); x=(q.random()*1800-t*2600)%1800-400; y=q.uniform(300,1150); cv.drawLine(x,y,x+260,y,P('#ffffff',.22,stroke=3))
    boot(cv,540+30*math.sin(t),750+22*math.sin(t*1.7),1.5*eo(pr(u,0,.3)),u*95-20); n=int(17000*eo(pr(u,1.2,3.4))); hud(cv,"SPEED OF YOUR BOOT",f"{n:,} MPH",t,at=g("E1"),size=124)
def s_glove(cv,t):
    u=t-g("E2"); burn=pr(u,4.3,6.6); space(cv,t,-t*18,top='#080611',bot='#2A1830'); limb(cv,t,1180-120*burn,1900,lon=-100)
    if u<4.2:
        cv.save(); cv.translate(290-60*u*.4,760); cv.rotate(-16); cv.drawPath(poly([(-60,-330),(60,-330),(210,170),(-210,170)]),P('#30343C')); cv.drawPath(poly([(10,-330),(60,-330),(210,170),(60,170)]),P('#1C1F26')); rr(cv,-70,-400,140,90,16,P('#4A505B')); cv.drawPath(poly([(-210,170),(210,170),(250,360),(-250,360)]),P('#E8E3D6')); cv.drawPath(poly([(60,170),(210,170),(250,360),(80,360)]),P('#BDB6A6')); rr(cv,-60,-90,56,120,14,P('#FFE7A0')); cv.save(); cv.translate(60,-40); cv.rotate(38); rr(cv,-6,-120,26,190,8,P('#4A505B')); cv.restore(); cv.restore()
        p=eo(pr(u,.7,3.8)); x,y=lerp(420,800,p),lerp(700,520,p); cv.save(); cv.translate(x,y); cv.rotate(u*48); hand(cv,0,0,.62,'#F2F2EE','#C9CCCB'); cv.drawRect(R(-52,58,104,26),P('#D2703C')); cv.restore()
    else:
        k=eio(burn); x,y=lerp(200,850,k),lerp(420,1010,k); an=math.degrees(math.atan2(590,650)); cv.save(); cv.translate(x,y); cv.rotate(an)
        for i in range(26): q=random.Random(i); p=(t*3+q.random())%1; cv.drawCircle(-p*620*min(1,burn*3),q.uniform(-34,34)*(1-p*.6),lerp(60,8,p),P(mix('#FFF3B0',HOT,p*1.3),.75*(1-p),blur=8))
        glow(cv,0,0,220,'#FFB84D',.9); cv.save(); cv.rotate(60); hand(cv,0,0,.5*(1-.7*k),mix('#FFFFFF','#FF8A3C',k),'#FFD070'); cv.restore(); cv.restore()
    hud(cv,"GEMINI 4","1965",t,'#FFF3D6',at=g("E2"))
def s_star(cv,t):
    u=t-g("E3"); L=END-g("E3"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1400),['#070B26','#1C2F6B','#6C5AA0'])))
    for x,y,s,ph in ST: cv.drawCircle(x,y*.66,1.2+3*s,P('#ffffff',.4+.4*s+.2*math.sin(t*3+ph)))
    p=pr(u,.35,1.75); 
    if 0<p<1:
        x,y=lerp(980,180,p),lerp(120,640,p); q=skia.Path(); n=22
        for i in range(n): f=i/n; cv.drawLine(x+f*420,y-f*273,x+(f+1/n)*420,y-(f+1/n)*273,P(mix('#FFFFFF','#FFC629',f),(1-f)*min(1,p*6)*(1-pr(p,.8,1)),stroke=16*(1-f)+2))
        glow(cv,x,y,130,'#FFF6C8',(1-pr(p,.85,1))); boot(cv,x,y,.20,140+p*200)
    for c,b,am,ph in(('#22305F',1010,60,1),('#141D40',1120,46,3)):
        q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,b-am*math.sin(x/250+ph)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P(c))
    q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,1200-110*math.exp(-((x-540)/330)**2)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P('#0B1128'))
    zz=eio(pr(t,g("E4")-.12,g("E4")+.25)); cv.save(); cv.translate(540,1100); cv.scale(1+1.0*zz,1+1.0*zz); cv.translate(-540,-1100-40*zz); person(cv,540,1108,330,'back',t,dark=.12,sock=1); cv.restore()
    if zz>.2: k=back(pr(t,g("E4")+.1,g("E4")+.35)); cv.save(); cv.translate(840,1130); cv.scale(k,k); cv.drawLine(-90,-30,-185,-96,P('#FFFFFF',stroke=7)); text(cv,"ONE SOCK",0,50,'bc9',84,'#FFFFFF',1,'c',sh=12); cv.restore()
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("H2",s_open),("A1",s_float),("A2",s_thermos),("B1",s_lungs),("B2",s_tongue),("C1",s_1966),("D1",s_hand),("D2",s_fade),("E1",s_rescue),("E2",s_boot),("E3",s_glove)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_star(cv,t)
    finish(cv,f,v=.42,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
