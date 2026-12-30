import sys; sys.path[:0]=["."]
from common import *
EP="003_no_sleep"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.75
rn=random.Random(5)
def eye(cv,x,y,w,h,op,px=0,py=0,ir='#2f8f8a',red=0,c='#FFFDF4'):
    """one big cartoon eye, op = how open 0..1"""
    q=skia.Path(); q.moveTo(x-w,y); q.cubicTo(x-w*.5,y-h*1.25*op,x+w*.5,y-h*1.25*op,x+w,y); q.cubicTo(x+w*.5,y+h*1.15*op,x-w*.5,y+h*1.15*op,x-w,y); q.close()
    if op>.04:
        cv.drawPath(q,P(c)); cv.save(); cv.clipPath(q,True)
        for i in range(int(14*red)): r_=random.Random(i+int(x)); an=r_.uniform(0,6.28); a=(x+math.cos(an)*w*.98,y+math.sin(an)*h*.9); b=(x+math.cos(an+.12)*w*.62,y+math.sin(an+.12)*h*.55); m=((a[0]+b[0])/2+r_.uniform(-12,12),(a[1]+b[1])/2+r_.uniform(-12,12)); cv.drawPath(poly([a,m,b],False),P('#E0483C',.75*min(1,red),stroke=3.5))
        cv.drawCircle(x+px,y+py,h*.56,P(ir)); cv.drawCircle(x+px,y+py,h*.56,P('#0b2f33',.5,stroke=5)); cv.drawCircle(x+px,y+py,h*.27,P('#0a0a0a')); cv.drawCircle(x+px+h*.18,y+py-h*.2,h*.12,P('#ffffff')); cv.drawPath(q,P('#000000',.18,blur=10,stroke=20)); cv.restore()
    cv.drawPath(poly([(x-w,y),(x-w*.5,y-h*.93*op),(x,y-h*.95*op-4),(x+w*.5,y-h*.93*op),(x+w,y)],False) if op<=.04 else q,P('#1a0d0a',stroke=9))
def bigface(cv,t,op=1,lx=0,ly=0,red=0,bags=0,mouth='flat',cy=800,k=1.0,dark=0,eyesonly=False):
    m=lambda c: mix(c,'#050716',dark); cv.save(); cv.translate(540,cy); cv.scale(k,k)
    if not eyesonly:
        q=skia.Path(); q.moveTo(-640,1300); q.cubicTo(-560,440,-300,350,0,350); q.cubicTo(300,350,560,440,640,1300); q.close(); cv.drawPath(q,P(m(YD)))
        hd=skia.Path(); hd.moveTo(0,-455); hd.cubicTo(250,-440,345,-190,330,40); hd.cubicTo(318,250,180,390,0,390); hd.cubicTo(-180,390,-318,250,-330,40); hd.cubicTo(-345,-190,-250,-440,0,-455); hd.close(); cv.drawPath(hd,P(m(Y))); cv.save(); cv.clipPath(hd,True); cv.drawOval(R(120,-560,460,1040),P(m(YD),.6)); cv.restore()
        cv.drawOval(R(-240,-300,480,604),P(m('#2b1510'))); f=skia.Path(); f.addOval(R(-210,-232,420,510)); cv.drawPath(f,P(shader=lin((-200,0),(200,0),[m('#F7C19A'),m('#D98F66')])))
        h=skia.Path(); h.moveTo(-216,-70); h.cubicTo(-215,-230,-110,-296,10,-292); h.cubicTo(130,-290,216,-220,216,-70); h.cubicTo(180,-120,150,-165,118,-188); h.cubicTo(100,-150,60,-128,20,-140); h.cubicTo(30,-160,34,-175,30,-190); h.cubicTo(-30,-130,-150,-140,-216,-70); h.close(); cv.drawPath(h,P(m('#3f2015')))
        if bags>0: [cv.drawArc(R(s*96-66,4+j*15,132,62),15,150,False,P(m('#8a4f6a'),bags*(.75-.25*j),stroke=9)) for s in(-1,1) for j in(0,1)]
    for s in(-1,1): 
        eye(cv,s*96,-10,72,60,op if not isinstance(op,tuple) else op[(s+1)//2],lx,ly,red=red,c=m('#FFFDF4') if not eyesonly else '#FFFDF4')
        if not eyesonly: cv.drawPath(poly([(s*96-56,-96-(6*s)),(s*96,-110),(s*96+56,-96+(6*s))],False),P(m('#3f2015'),stroke=18))
    if not eyesonly:
        cv.drawArc(R(-16,46,42,36),20,140,False,P(m('#B06A47'),stroke=11))
        if mouth=='flat': cv.drawPath(poly([(-46,150),(0,146),(46,152)],False),P(m('#6b2a20'),stroke=14))
        elif mouth=='grin': cv.drawArc(R(-74,84,148,96),15,150,False,P(m('#6b2a20'),stroke=15))
        elif mouth=='wob': cv.drawPath(poly([(-64+i*16,150+9*math.sin(i*1.6+t*5)) for i in range(9)],False),P(m('#6b2a20'),stroke=13))
        elif mouth=='o': cv.drawOval(R(-24,122,48,54),P(m('#5a1d18')))
    cv.restore()
def bedroom(cv,t,l=0,hue=0):
    """l: 0 night, 1 morning"""
    w1=mix(mix('#1a1f4a','#7d5fae',l),'#c0467e',hue); w2=mix(mix('#2a2f6a','#f0a58a',l),'#f07a5a',hue); cv.drawRect(R(0,0,W,1130),P(shader=lin((0,0),(0,1130),[w1,w2])))
    for x in range(-20,W,108): cv.drawRect(R(x,0,44,1130),P('#ffffff',.03))
    rr(cv,640,360,320,360,10,P(mix('#0b0f2a','#5a3f7a',l))); cv.drawRect(R(658,378,284,324),P(shader=lin((0,378),(0,702),[mix('#0a1338','#7ec8f0',l),mix('#31458c','#ffe0a8',l)]))); 
    if l<.6: cv.drawCircle(862,452,42,P('#F6F1D6',1-l)); [cv.drawCircle(680+(i*67)%240,400+(i*41)%180,2.5,P('#fff' if 0 else '#ffffff',1-l)) for i in range(12)]
    else: glow(cv,800,640,240,'#fff0b0',l); 
    cv.drawLine(800,378,800,702,P(mix('#0b0f2a','#5a3f7a',l),stroke=12)); cv.drawLine(658,540,942,540,P(mix('#0b0f2a','#5a3f7a',l),stroke=12))
    rr(cv,120,430,250,190,8,P(mix('#3a2f5a','#b9796a',l))); cv.drawPath(poly([(145,600),(215,500),(262,560),(300,520),(345,600)]),P(mix('#5a4f8a','#ffe0b8',l))); 
    cv.drawRect(R(0,1130,W,900),P(shader=lin((0,1130),(0,1750),[mix('#20204a','#8a5a5a',l),mix('#0c0c20','#3f2a38',l)])))
def bed(cv,t,l=0,asleep=0,face=True,kick=0):
    d=.45*(1-l); m=lambda c: mix(c,'#0b0f2e',d); rr(cv,70,760,70,460,18,P(m('#7a4630'))); rr(cv,960,930,60,290,18,P(m('#7a4630'))); rr(cv,90,1020,900,150,20,P(m('#8f5538'))); rr(cv,110,935,860,130,34,P(m('#F2EDE2'))); rr(cv,140,850,300,130,50,P(m('#FFFFFF'))); 
    hx_,hy=300,838; br=5*math.sin(t*1.6)
    cv.save(); cv.translate(hx_,hy); cv.rotate(-78 if asleep>.5 else -14); cv.drawOval(R(-88,-98,176,190),P(m(Y))); cv.drawOval(R(-64,-66,128,136),P(m('#3f2015'))); cv.drawOval(R(-57,-46,114,116),P(m(SK)))
    for s in(-1,1):
        if asleep>.5: cv.drawArc(R(s*25-15,0,30,18),10,160,False,P(m('#3f2015'),stroke=6))
        else: cv.drawOval(R(s*25-20,-18,40,42),P(m('#ffffff'))); cv.drawCircle(s*25+4*math.sin(t*2.3),4,9,P('#0d0d0d'))
    if asleep>.5: cv.drawArc(R(-12,30,24,18),20,140,False,P(m('#8a3a2a'),stroke=5))
    else: cv.drawLine(-14,44,14,42,P(m('#8a3a2a'),stroke=5))
    cv.restore()
    q=skia.Path(); q.moveTo(330,1075); q.cubicTo(350,870-br,470,830-br*1.4,620,860-br); q.cubicTo(780,890,900,900,975,935); q.lineTo(985,1090); q.lineTo(330,1090); q.close(); cv.drawPath(q,P(shader=lin((0,840),(0,1090),[m('#3E7CB8'),m('#2a5688')]))); cv.save(); cv.clipPath(q,True); [cv.drawCircle(380+(i*97)%620,870+(i*61)%210,15,P(m('#FFD35A'),.9)) for i in range(26)]; cv.restore()
def wallclock(cv,x,y,r,h):
    cv.drawCircle(x+6,y+12,r+10,P('#000000',.3,blur=12)); cv.drawCircle(x,y,r+10,P('#B5432E')); cv.drawCircle(x,y,r-4,P('#FFF8E6')); [cv.drawLine(x+math.cos(i*math.pi/6)*(r-14),y+math.sin(i*math.pi/6)*(r-14),x+math.cos(i*math.pi/6)*(r-(34 if i%3==0 else 24)),y+math.sin(i*math.pi/6)*(r-(34 if i%3==0 else 24)),P('#2a1a16',stroke=6)) for i in range(12)]
    for a,l,w in((h/12,.5,11),(h,.76,7)): an=a*2*math.pi-math.pi/2; cv.drawLine(x,y,x+math.cos(an)*r*l,y+math.sin(an)*r*l,P('#2a1a16',stroke=w))
    cv.drawCircle(x,y,9,P('#B5432E'))
def hrs(cv,t,h,at=0,lab="HOURS AWAKE",c='#FFFFFF'): hud(cv,lab,f"{int(h)}",t,c,at=at,size=150)
def s_open(cv,t):
    # black -> eyes -> room
    a=back(pr(t,.02,.22)); k=eio(pr(t,.75,1.25)); cv.drawRect(R(0,0,W,H),P('#04050F'))
    if k<1:
        bl=1-.95*(1-abs(pr(t,.45,.6)*2-1)) if .45<t<.6 else 1
        cv.save(); cv.translate(540,820); cv.scale(2.1-.9*k,2.1-.9*k); cv.translate(-540,-820); bigface(cv,t,op=max(.02,a*bl),lx=14*math.sin(t*6),red=.5,cy=830,eyesonly=True); cv.restore()
    if k>0:
        cv.saveLayerAlpha(None,int(255*k)); bedroom(cv,t); bed(cv,t); wallclock(cv,510,560,86,3+t*.2); cv.restore()
    hrs(cv,t,16+pr(t,1.0,1.8)*2,at=.9)
def s_fair(cv,t):
    u=t-g("H2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),['#7a5a3a','#c79a62']))); 
    for i in range(9): cv.drawPath(poly([(i*135-60,150),(i*135+75,150),(i*135+8,250)]),P(['#C2452F','#E9DCB8','#3f6f7a'][i%3]))
    cv.drawLine(0,150,W,150,P('#4a3422',stroke=7)); cv.drawRect(R(0,1130,W,900),P(shader=lin((0,1130),(0,1700),['#8a5f38','#3a2616']))); cv.drawRect(R(120,1010,840,44),P('#5a3a22')); cv.drawRect(R(150,1054,30,190),P('#4a2e1a')); cv.drawRect(R(900,1054,30,190),P('#4a2e1a'))
    p=back(pr(u,.05,.45)); cv.save(); cv.translate(540,1010); cv.scale(1,max(.01,p)); cv.translate(-540,-1010)
    cv.drawPath(poly([(150,520),(330,470),(330,1010),(150,1010)]),P('#D9CBA4')); cv.drawPath(poly([(930,520),(750,470),(750,1010),(930,1010)]),P('#CDBE95')); cv.drawRect(R(330,470,420,540),P('#EFE3C2'))
    text(cv,"CAN YOU",540,570,'bc9',84,'#2f3a4a',al='c'); text(cv,"QUIT SLEEP?",540,652,'bc9',84,'#C2452F',al='c')
    k=pr(u,.8,2.2); cv.drawLine(375,900,375,710,P('#2f3a4a',stroke=6)); cv.drawLine(375,900,710,900,P('#2f3a4a',stroke=6)); pts=[(375+i*33,740+13*i+ (18 if i%2 else 0)) for i in range(int(1+10*k))]; len(pts)>1 and cv.drawPath(poly(pts,False),P('#C2452F',stroke=9))
    for y in range(600,960,44): cv.drawLine(180,y-10,300,y-26,P('#8a7a58',.7,stroke=6)); cv.drawLine(780,y-26,900,y-10,P('#8a7a58',.7,stroke=6))
    cv.restore()
    person(cv,860,1262,360,'front',t,look=-2+math.sin(t*3)); r=back(pr(t,g("H2")+3.4,g("H2")+3.8))
    if r>0: cv.save(); cv.translate(330,470); cv.rotate(8*math.sin(t*4)); cv.scale(r,r); cv.drawPath(poly([(-36,40),(-52,170),(-22,146),(-2,176),(2,46)]),P('#2b5f9e')); cv.drawPath(poly([(36,40),(52,170),(22,146),(2,176),(-2,46)]),P('#34699f')); [cv.drawCircle(58*math.cos(i*math.pi/6),58*math.sin(i*math.pi/6),20,P('#3B7CC4')) for i in range(12)]; cv.drawCircle(0,0,52,P('#FFE8A8')); text(cv,"1ST",0,20,'bc9',56,'#2b5f9e',al='c'); cv.restore()
    cv.drawRect(R(0,0,W,H),P('#b5782a',.10)); hud(cv,"SAN DIEGO","1963",t,at=g("H2"))
def s_drive(cv,t):
    u=t-g("A1"); sw=math.sin(u*2.1)*170*min(1,u)+math.sin(u*5.3)*24; tilt=5*math.sin(u*2.1+.5)
    def world(a,dx):
        cv.saveLayerAlpha(None,int(255*a)); cv.save(); cv.translate(540+dx,800); cv.rotate(tilt); cv.scale(1.16,1.16); cv.translate(-540,-800)
        cv.drawRect(R(-200,-200,W+400,1000),P(shader=lin((0,-100),(0,780),['#0b1030','#3b2a6a','#c0507a']))); [cv.drawRect(R(i*92-160,780-60-(i*53)%190,74,60+(i*53)%190),P('#171638')) for i in range(17)]; [cv.drawRect(R(i*46-150,740-(i*37)%120,9,13),P('#FFD27A',.8)) for i in range(32)]
        cv.drawRect(R(-200,775,W+400,1300),P('#14142c')); v=540-sw*.3; cv.drawPath(poly([(v-12,775),(v+12,775),(1500-sw*1.5,1920),(-420-sw*1.5,1920)]),P(shader=lin((0,775),(0,1500),['#3a3856','#1c1a30'])))
        for i in range(12):
            z=.45+((i-(u*7)%1))*.8
            if z<.3: continue
            y1,y2=775+520/z,775+520/(z+.33); x=lambda yy: v+(540-sw*1.5-v)*((yy-775)/1145); cv.drawPath(poly([(x(y1)-13/z,y1),(x(y1)+13/z,y1),(x(y2)+13/(z+.33),y2),(x(y2)-13/(z+.33),y2)]),P('#FFE08A',.95))
        for i in range(3):
            z=.7+((i*1.6-u*1.25)%4.4); y=775+330/z; xx=v-(200+0*sw)/z-sw*.9*(y-775)/900; [cv.drawCircle(xx+s*34/z,y-46/z,13/z,P('#FFFFFF')) for s in(-1,1)]; glow(cv,xx,y-46/z,190/z,'#FFF6D0',.75)
        cv.restore(); cv.restore()
    world(1,0); world(.45,30+22*math.sin(u*3))
    cv.drawRect(R(0,1090,W,900),P(shader=lin((0,1090),(0,1500),['#23202e','#0c0a14']))); cv.drawPath(poly([(0,1100),(W,1100)],False),P('#4a4560',stroke=12))
    cv.save(); cv.translate(540,1250); cv.rotate(sw*.13); cv.drawCircle(0,0,250,P('#0a0a10',stroke=52)); cv.drawCircle(0,0,250,P('#3a3648',stroke=34)); cv.drawLine(-235,20,235,20,P('#3a3648',stroke=40)); rr(cv,-74,-36,148,100,30,P('#4a4560')); 
    for s in(-1,1): cv.drawLine(s*330,320,s*242,-30,P(YD if s>0 else Y,stroke=84)); cv.drawCircle(s*238,-52,46,P(SK))
    cv.restore(); lid=.5-.5*math.cos(u*2.6); d=eio(lid)*330; cv.drawRect(R(0,-10,W,d),P('#1a0c10',.9)); cv.drawRect(R(0,1920-d*.9,W,d),P('#1a0c10',.9))
    k=eo(pr(u,1.4,2.8)); hud(cv,"HOURS AWAKE","24",t,at=g("A1"),size=150); text(cv,"LIKE A BLOOD ALCOHOL OF",1000,172,'bc7',40,'#ffffff',.85*pr(u,1.3,1.5),'r',track=3,sh=8); text(cv,f"{.10*k:.2f}%",1000,300,'bc9',150,'#FF5A4A',pr(u,1.3,1.5),'r',sh=14)
BR=[(-150,-40,118,'FRONT'),(-40,-128,122,''),(86,-104,118,''),(150,10,108,''),(-52,28,126,''),(66,66,104,'')]
def brain(cv,x,y,k,on,t,c='#FF8FB0'):
    cv.save(); cv.translate(x,y); cv.scale(k,k); cv.drawRect(R(20,110,60,130),P(mix(c,'#5a2a44',.45))); [cv.drawOval(R(*q),P(mix(c,'#2a1838',.62))) for q in((-278,-232,560,330),(-190,-60,430,250),(-60,-20,300,200))]
    for i,(bx,by,r,_) in enumerate(BR): 
        a=on(i); col=mix('#2a2444',c,a); 
        if a>.5: cv.drawCircle(bx,by,r+18,P(c,.35*a,blur=26))
        cv.drawCircle(bx,by,r,P(mix(col,'#000000',.22))); cv.drawCircle(bx-5,by-7,r-9,P(col))
        for j in range(3): cv.drawArc(R(bx-r*.66+j*13,by-r*.6+j*r*.38,r*1.15,r*.5),190,150,False,P(mix(col,'#000000',.34),stroke=9))
        if a<.3: text(cv,"z",bx-8+12*math.sin(t*2+i),by-14-((t*40+i*30)%70),'bc9',76,'#BFD0FF',1-((t*40+i*30)%70)/70)
    cv.restore()
def s_micro(cv,t):
    u=t-g("A2"); off=lambda i: 1-eio(pr(math.sin(t*2.4+i*2.1),.05,.5))*eio(pr(u,.4,1.2)); 
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1400),['#24305e','#6a4a86']))); 
    brain(cv,540,505,.78,off,t); bl=pr(t,g("A2")+3.1,g("A2")+3.4)
    bigface(cv,t,op=1,lx=0,ly=0,red=1,bags=1,mouth='flat',cy=1075,k=.78); 
    hud(cv,"HOURS AWAKE",f"{int(lerp(24,60,eo(pr(u,0,4))))}",t,at=g("A2"),size=150)
    n=sum(off(i)<.5 for i in range(6)); text(cv,"ASLEEP" if n>=3 else "AWAKE",1000,300,'bc9',120,'#9FB4FF' if n>=3 else '#7CFF9B',1,'r',sh=14); text(cv,"BRAIN",1000,172,'bc7',44,'#ffffff',.8,'r',track=5,sh=8)
def s_sign(cv,t):
    u=t-g("B1"); k=eio(pr(u,1.0,1.7)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1130),['#0e1438','#4a3a80','#e07a86']))); cv.drawCircle(200,470,60,P('#FFF3D0')); glow(cv,200,470,220,'#FFF3D0',.4)
    for i in range(7): cv.drawRect(R(i*170-40,760-(i*97)%210,150,600),P('#1c1a42')); [cv.drawRect(R(i*170-20+(j%3)*42,790-(i*97)%210+(j//3)*54,20,28),P('#FFD27A',.85 if (i*j)%3 else .15)) for j in range(15)]
    cv.drawRect(R(0,1130,W,900),P('#3a355c')); cv.drawRect(R(0,1130,W,22),P('#6a6492')); cv.drawRect(R(0,1270,W,700),P('#201d38'))
    x=740; sway=8*math.sin(t*4)*k; cv.save(); cv.translate(x,1190); cv.rotate(sway); cv.drawOval(R(-70,-12,140,26),P('#000000',.4,blur=8)); cv.drawRect(R(-11,-560,22,560),P(mix('#9aa0ae','#2f6a9e',k)))
    if k>0: 
        rr(cv,-78*k,-410,156*k,260,60*k,P('#2f6a9e',k)); [cv.drawLine(s*20*k,-160,s*24*k,-8,P('#22324a',k,stroke=36)) for s in(-1,1)]; wv=math.sin(t*9)*24; cv.drawPath(poly([(60*k,-370),(130*k,-430),(150*k+wv,-540)],False),P('#2f6a9e',k,stroke=36)); cv.drawCircle(150*k+wv,-556,22,P(SK,k)); cv.drawLine(-60*k,-370,-110*k,-230,P('#2f6a9e',k,stroke=36))
    q=skia.Path(); 
    for i in range(8): an=math.pi/8+i*math.pi/4; (q.moveTo if i==0 else q.lineTo)(math.cos(an)*118,-540+math.sin(an)*118)
    q.close(); cv.drawPath(q,P('#D8362A')); cv.drawPath(q,P('#ffffff',stroke=11)); text(cv,"STOP",0,-512,'bc9',84,'#ffffff',1-k,'c')
    if k>0: [ (cv.drawCircle(s*40,-560,24,P('#ffffff',k)),cv.drawCircle(s*40-7,-558,11,P('#111111',k))) for s in(-1,1)]; cv.drawArc(R(-50,-540,100,56),15,150,False,P('#ffffff',k,stroke=11))
    cv.restore(); person(cv,330,1235,400,'side',t,walk=0); b=back(pr(u,1.6,1.9))
    if b>0: cv.save(); cv.translate(330,745); cv.scale(b,b); rr(cv,-150,-80,300,120,40,P('#ffffff')); cv.drawPath(poly([(-10,30),(40,30),(8,84)]),P('#ffffff')); text(cv,"OH, HI!",0,10,'bc9',84,'#24305e',al='c'); cv.restore()
    hud(cv,"HOURS AWAKE","96",t,at=g("B1"),size=150)
def s_foot(cv,t):
    u=t-g("B2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,900),['#0c1f4a','#2f6fb0']))); 
    for r_ in range(7):
        for i in range(24): q=random.Random(r_*50+i); y=470+r_*62-12*abs(math.sin(t*7+q.random()*6)); cv.drawCircle(i*48+(r_%2)*24,y,25,P(mix(q.choice(['#E8C39A','#C98A62','#8a5a3c']),'#0c1f4a',.35-.03*r_))); cv.drawRect(R(i*48+(r_%2)*24-26,y+20,52,50),P(mix(q.choice(['#D8432F','#F0C23A','#3E8E6B','#E9E4D6']),'#0c1f4a',.35-.03*r_)))
    for i in range(10): q=random.Random(int(t*12)*20+i); x,y=q.uniform(0,W),q.uniform(440,880); glow(cv,x,y,64,'#ffffff',.9); cv.drawCircle(x,y,6,P('#fff' if 0 else '#ffffff'))
    cv.drawRect(R(0,900,W,1100),P(shader=lin((0,900),(0,1500),['#4FA552','#1f5f30']))); [cv.drawLine(540+(i-4)*150,900,540+(i-4)*420,1920,P('#ffffff',.75,stroke=9)) for i in range(9)]
    for x,s in((120,1),(960,-1)): 
        cv.drawPath(poly([(x-70,0),(x+70,0),(540+s*-1*60,1200),(540+s*-1*160,1200)]),P('#ffffff',.05))
    b=abs(math.sin(u*5))*70; y=1235-b; person(cv,540,y,470,'front',t,walk=0,look=0); h=470/100; cv.save(); cv.translate(540,y); cv.scale(h,h)
    cv.drawOval(R(-19,-105,38,36),P('#D8362A')); cv.drawRect(R(-3,-105,6,18),P('#ffffff')); cv.drawOval(R(-10,-90,20,17),P(SK)); [cv.drawCircle(s*4,-83,1.6,P('#20140f')) for s in(-1,1)]; cv.drawArc(R(-5,-84,10,7),20,140,False,P('#6b2a20',stroke=1.4)); [cv.drawLine(-13,yy,13,yy,P('#E9E4D6',stroke=2)) for yy in(-76,)]; text(cv,"1",0,-38,'bc9',30,'#D8362A',al='c')
    cv.drawLine(20,-66,34,-96,P(YD,stroke=9)); cv.save(); cv.translate(37,-106); cv.rotate(-35); cv.drawOval(R(-13,-8,26,16),P('#8a4a26')); cv.drawLine(-6,0,6,0,P('#ffffff',stroke=1.6)); cv.restore(); cv.restore()
    for i in range(40): q=random.Random(i); cv.save(); cv.translate(q.uniform(0,W)+30*math.sin(t*2+i),(q.random()*1900+t*q.uniform(200,420))%1900); cv.rotate(t*200+i*40); cv.drawRect(R(-9,-5,18,10),P(q.choice([Y,'#FF5A4A','#54D0FF','#ffffff']))); cv.restore()
    hud(cv,"HOURS AWAKE","96",t,at=0,size=150)
def s_rats(cv,t):
    u=t-g("B3"); n=10*eio(pr(u,1.6,5.0)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1500),['#12201f','#1d3a36','#0a1413'])))
    for i in range(10):
        r_,c=divmod(i,2); x=290+c*500; y=520+r_*160; a=1-pr(n,i,i+.6); 
        rr(cv,x-215,y-124,430,140,14,P(mix('#0c1716','#2f5f56',a))); 
        if a>0: glow(cv,x,y-100,230,'#B8FFE0',.4*a)
        b=3*math.sin(t*5+i)*a; cc=mix('#1a2a28','#D9D5CC',a); cv.save(); cv.translate(x,y); 
        cv.drawPath(poly([(78,-18),(130,-10),(168,-34),(196,-18)],False),P(mix('#1a2a28','#E8A0A0',a),stroke=8)); cv.drawOval(R(-70,-76-b,160,76+b),P(cc)); cv.drawOval(R(-128,-62,92,56),P(cc)); cv.drawCircle(-74,-66,19,P(cc)); cv.drawCircle(-74,-66,11,P(mix('#1a2a28','#E8A0A0',a))); cv.drawCircle(-128,-32,7,P(mix('#1a2a28','#E8A0A0',a)))
        if a>.5: cv.drawCircle(-100,-42,8,P('#D8362A')); cv.drawCircle(-102,-44,2.5,P('#ffffff'))
        else: cv.drawLine(-108,-42,-92,-42,P('#4a6a64',stroke=5))
        cv.restore(); [cv.drawLine(x-215+j*43,y-124,x-215+j*43,y+16,P('#7fa8a0',.20+.3*a,stroke=4)) for j in range(11)]
    hud(cv,"LAB RATS, 1980s",f"DAY {int(1+31*eio(pr(u,1.4,5.0)))}",t,'#D6FFF0',at=g("B3"))
def s_board(cv,t):
    u=t-g("C1"); cv.drawRect(R(0,0,W,H),P('#6a4a30')); rr(cv,60,360,960,790,10,P('#8a623e')); cv.drawRect(R(90,390,900,730),P(shader=lin((0,390),(0,1120),['#21473c','#173228']))); [cv.drawOval(R(100+(i*173)%800,420+(i*97)%620,240,70),P('#ffffff',.03,blur=20)) for i in range(12)]
    nums=["100","93","86","79","72","65"]; st=g("C1")+1.7; sp=.62; k=(t-st)/sp
    for i,n in enumerate(nums):
        a=pr(k,i,i+.35)
        if a>0:
            r_,c=divmod(i,3); x=240+c*300; y=590+r_*190; text(cv,n,x,y,'bc9',150,'#F3F1E4' if i<5 or t<g("C2")+1 else '#FF9A8A',a,'c'); 
            if i: text(cv,"-7",x-150,y-104,'bc7',44,'#9FD0BC',a*.8,'c')
    if t>g("C2")+1.0: 
        q=t-g("C2")-1.0; text(cv,"?",540+20*math.sin(t*2),1040,'bc9',230,'#FFC629',eo(q/.3),'c')
        for i in range(3): text(cv,"58"if i==0 else "...",840 if i==0 else 0,970,'bc9',1,'#000000',0)
    person(cv,250,1330,430,'back',t,look=2*math.sin(t*1.4)); 
    if t<st+sp*5.6: cv.drawLine(330,1140,372,1075+8*math.sin(t*22),P(YD,stroke=40)); cv.drawCircle(380,1052+8*math.sin(t*22),18,P(SK)); cv.drawLine(384,1040+8*math.sin(t*22),396,1012+8*math.sin(t*22),P('#ffffff',stroke=11))
    hud(cv,"HOURS AWAKE","264",t,at=g("C1"),size=150)
BP=[(330,560),(560,500),(740,610),(450,720)]
def s_pin(cv,t):
    u=t-g("C3"); cv.drawRect(R(0,0,W,H),P('#120a26')); rr(cv,120,350,840,1100,60,P('#C23A5A')); rr(cv,150,380,780,1060,44,P(shader=lin((0,380),(0,1400),['#2a1a6a','#5a2a9a','#1a1450'])))
    for i in range(30): an=i/30*2*math.pi; x=540+math.cos(an)*404; y=890+math.sin(an)*520; x=max(134,min(946,x)); y=max(366,min(1420,y)); on=(i+int(t*9))%3==0; cv.drawCircle(x,y,10,P('#FFE07A' if on else '#7a2a44')); on and glow(cv,x,y,34,'#FFE07A',.7)
    seq=[(540,1130),(330,560),(560,500),(740,610),(450,720),(560,500),(330,560),(740,610),(560,500),(450,720),(540,1130),(740,610),(330,560)]; k=u/.26; i=int(k)%(len(seq)-1); f=k-int(k); bx=lerp(seq[i][0],seq[i+1][0],f); by=lerp(seq[i][1],seq[i+1][1],f)-60*math.sin(f*math.pi)
    for j,(x,y) in enumerate(BP): h=max(0,1-min(abs(k-q) for q in range(int(k)-1,int(k)+1) if q>=0 and seq[q%(len(seq)-1)]==(x,y))*1.4) if any(q>=0 and seq[q%(len(seq)-1)]==(x,y) for q in range(int(k)-1,int(k)+1)) else 0; glow(cv,x,y,170,['#54F0FF','#FF6AD5','#FFC629','#7CFF9B'][j],.35+.65*h); cv.drawCircle(x,y,76+9*h,P('#ffffff')); cv.drawCircle(x,y,60+9*h,P(['#1f9fb5','#c43a9a','#d99a12','#2f9a55'][j])); text(cv,"100",x,y+18,'bc9',52,'#ffffff',al='c')
    fl=20*max(0,math.sin(u*9)); 
    for s in(-1,1): cv.save(); cv.translate(540+s*190,1130); cv.rotate(s*(24-2.4*fl)); cv.drawLine(0,0,-s*130,0,P('#FFC629',stroke=36)); cv.drawCircle(0,0,12,P('#5a2a12')); cv.restore()
    for q in range(5): cv.drawCircle(bx-(bx-seq[i][0])*q*.12,by-(by-seq[i][1])*q*.12,25-3*q,P('#ffffff',.25))
    cv.drawCircle(bx,by,28,P(shader=rad((bx-8,by-10),40,['#ffffff','#9aa6b4','#4a5260'])))
    sc=int(260000*eo(pr(u,0,2.8))); rr(cv,560,150,440,160,16,P('#0a0614')); text(cv,f"{sc:,}",980,268,'bc9',118,'#FF6A3A',al='r'); hud(cv,"HOURS AWAKE","240",t,at=g("C3"),size=150)
    w=back(pr(u,2.5,2.8)); 
    if w>0: cv.save(); cv.translate(540,860); cv.rotate(-6); cv.scale(w,w); text(cv,"KID WINS",0,40,'bc9',210,'#ffffff',al='c',sh=26); cv.restore()
def s_sleep(cv,t):
    u=t-g("D1"); k=eio(pr(u,2.3,4.4)); l=k; bedroom(cv,t,l); aw=pr(u,4.3,4.5); bed(cv,t,l,asleep=1 if aw<.5 else 0); wallclock(cv,510,560,86,2+14.4*k)
    if aw<.5:
        for i in range(3): q=(t*.5+i/3)%1; text(cv,"Z",400+q*150+20*math.sin(q*6),770-q*230,'bc9',70+60*q,'#ffffff',(1-q)*.9)
    if u<2.3: hrs(cv,t,264,at=g("D1"))
    else: hud(cv,"HOURS ASLEEP",f"{int(14*k)}",t,'#9FE0FF',at=g("D1")+2.3,size=150)
def s_book(cv,t):
    u=t-g("D2"); cv.drawRect(R(0,0,W,H),P(shader=rad((540,800),1000,['#3a5a4a','#16261f']))); cv.save(); cv.translate(540,800); cv.rotate(-3); cv.scale(.94+.03*u,.94+.03*u)
    rr(cv,-430,-370,860,740,16,P('#5a1f1a')); [cv.drawPath(poly([(0,-350+j*2),(s*405,-340),(s*405,340),(0,350)]),P(mix('#F6EED8','#D9CBA4',.0 if s<0 else .12))) for s in(-1,1) for j in(0,)]; cv.drawLine(0,-350,0,350,P('#a8987a',stroke=8)); cv.drawRect(R(0,-345,60,690),P(shader=lin((0,0),(60,0),[ci('#000000',.22),ci('#000000',0)])))
    text(cv,"LONGEST TIME",-200,-250,'bc9',62,'#3a2a22',al='c'); text(cv,"WITHOUT SLEEP",-200,-190,'bc9',62,'#3a2a22',al='c'); [cv.drawLine(-350,-120+i*46,-60-(i*37)%90,-120+i*46,P('#8a7a62',.6,stroke=9)) for i in range(9)]; cv.drawRect(R(70,-270,280,280),P('#CDBE95')); cv.save(); cv.clipRect(R(70,-270,280,280)); person(cv,210,30,250,'front',t); cv.restore(); [cv.drawLine(76,64+i*46,340-(i*53)%80,64+i*46,P('#8a7a62',.6,stroke=9)) for i in range(5)]
    k=pr(u,1.35,1.6)
    if k>0: cv.save(); cv.rotate(-13); z=1+(1-eo(k))*1.8; cv.scale(z,z); cv.drawRect(R(-370,-96,740,180),P('#C0281F',min(1,k*2),stroke=18)); text(cv,"NO LONGER ACCEPTED",0,24,'bc9',92,'#C0281F',min(1,k*2),'c'); cv.restore()
    cv.restore(); hud(cv,"RECORD CLOSED","1997",t,at=g("D2"))
def s_naps(cv,t):
    u=t-g("E1"); a=eio(pr(u,0,1)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1500),['#070a1e','#1a1a48']))); 
    for y in range(400,1180,60): cv.drawLine(0,y,W,y,P('#54F0FF',.07,stroke=2))
    for x in range(0,W,60): cv.drawLine(x,400,x,1180,P('#54F0FF',.07,stroke=2))
    w=int((t*1.55)%6); on=lambda i: 1 if i!=w or u<1.6 else 1-min(1,abs(((t*1.55)%1)-.5)<.42)
    brain(cv,540,690,1.16,on,t,c='#6AD8FF')
    for j in range(2):
        q=skia.Path()
        for x in range(0,W+8,8): p=x/W*7+t*2.6; nap=(int(t*1.55+x/240)%6)==j*3; v=(44*math.sin(p*2.1) if nap else 13*math.sin(p*13)+9*math.sin(p*23+j)); (q.moveTo if x==0 else q.lineTo)(x,1070+j*90+v)
        cv.drawPath(q,P(['#7CFF9B','#FFC629'][j],.95,stroke=5)); cv.drawPath(q,P(['#7CFF9B','#FFC629'][j],.4,blur=9,stroke=12))
    hud(cv,"HIS BRAIN","AWAKE?",t,at=g("E1")); n=1 if u>1.6 else 0; text(cv,"PARTS ASLEEP",1000,172,'bc7',44,'#ffffff',.8,'r',track=5,sh=8); text(cv,str(n),1000,300,'bc9',150,'#9FB4FF',1,'r',sh=14)
def s_end(cv,t):
    u=t-g("E2"); v=t-g("E3"); k=pr(t,g("E3"),e("E3")); cv.save(); cv.translate(540,860); z=1+.06*u+.10*k; cv.scale(z,z); cv.translate(-540,-860); cv.drawRect(R(-100,-100,W+200,H+200),P(shader=rad((540,800),1050,['#4a3a86','#1c1a4a','#06071a'])))
    for i in range(26): q=random.Random(i); y=(q.random()*1700-t*70*k*(1+q.random()))%1700; cv.drawRect(R(q.uniform(0,W),y,14,14),P('#9FB4FF',.5*k))
    cl_=eio(pr(t,e("E3")-.35,e("E3")+.12)); lt=1-.8*(1-abs(pr(u,.35,1.0)*2-1)) if .35<u<1.0 else 1; op=(max(.02,(1 if v>0 else lt)*(1-cl_)),max(.02,1-cl_)); bigface(cv,t,op=op,lx=0 if v>0 else 10*math.sin(u*3),ly=0,red=.8,bags=.8,mouth='flat' if v<0 else 'o' if v<1.2 else 'flat',cy=830,k=1.12); cv.restore()
    b=eio(pr(t,e("E3")-.05,e("E3")+.25)); cv.drawRect(R(0,0,W,H),P('#04050F',b))
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("H2",s_open),("A1",s_fair),("A2",s_drive),("B1",s_micro),("B2",s_sign),("B3",s_foot),("C1",s_rats),("C3",s_board),("D1",s_pin),("D2",s_sleep),("E1",s_book),("E2",s_naps)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_end(cv,t)
    finish(cv,f,v=.45,g=.13); draw_caps(cv,t,C,None)
def post(a,t):
    # the longer awake, the more the picture swims
    k=.35*pr(t,g("A1"),g("A1")+1)*(t<g("B1"))+ .8*(g("B1")-.05<t<g("B3")-.05)+.5*(g("C1")<t<g("C3"))+.9*pr(t,g("E3"),e("E3"))
    if k<=0: return a
    ys=np.arange(H); sh=(np.sin(ys/110+t*2.6)*9*k).astype(int); b=a[:1210].copy(); ix=(np.arange(W)[None,:]+sh[:1210,None]).clip(0,W-1); r_=np.arange(1210)[:,None]; o=int(5*k)
    a[:1210,:,0]=b[r_,(ix+o).clip(0,W-1),0]; a[:1210,:,1]=b[r_,ix,1]; a[:1210,:,2]=b[r_,(ix-o).clip(0,W-1),2]; return a
if __name__=="__main__": main(EP,draw,END,post)
