import sys; sys.path[:0]=["."]
from common import *
EP="013_venus"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.8
AC='#B6F23C'; HOT='#FFE27A'
def cub(*a):
    q=skia.Path(); q.moveTo(*a[0]); [q.cubicTo(*z) if len(z)==6 else q.lineTo(*z) for z in a[1:]]; q.close(); return q
def clouds(cv,t,y,c='#F7C65A',n=12,sp=16,a=.75,h=110): [[cv.drawOval(R((q.random()*1500+t*sp*(1+i%2)+j*100)%1750-380,y+q.random()*120+18*math.sin(j*2+i),330,h),P(mix(c,'#C97A22' if i%3 else '#FFF0B8',.25),a)) for j in range(4)] for i in range(n//3) for q in [random.Random(i+2)]]
def venus(cv,t,gy=1130,top='#E88A1C',mid='#F9C24A',far=1):
    cv.drawRect(R(0,0,W,gy+10),P(shader=lin((0,0),(0,gy),[top,mid,'#FFE59A'],[0,.6,1]))); cv.drawCircle(760,430,200,P('#FFF6CC',.55,blur=70)); clouds(cv,t,40)
    far and (cv.drawPath(cub((-20,gy),(120,gy-60,200,gy-210,330,gy-220),(400,gy-226,430,gy-200,470,gy-206),(600,gy-180,640,gy-40,760,gy)),P('#C9721E',.75)),cv.drawPath(cub((560,gy),(700,gy-40,800,gy-130,900,gy-130),(1000,gy-130,1040,gy-60,1120,gy)),P('#D98426',.7)))
    cv.drawRect(R(0,gy,W,H-gy),P(shader=lin((0,gy),(0,H),['#C4641A','#4E1E0A'])))
    for i in range(34): q=random.Random(i); x=q.random()*1180-50; y=gy+14+q.random()**1.5*720; s=.5+(y-gy)/400; cv.drawPath(poly([(x-60*s,y),(x-34*s,y-15*s),(x+30*s,y-17*s),(x+64*s,y+2*s),(x+20*s,y+16*s),(x-36*s,y+13*s)]),P('#8A3C10' if i%2 else '#DB7F2C',.55))
    for i in range(7): x=90+i*160; cv.drawPath(poly([(x+10*math.sin(t*3+j*.8+i),gy-10-j*34) for j in range(8)],False),P('#FFF2C4',.16,stroke=16,blur=6))
def rocket(cv,x,y,s,t,fl=0,r=0,open_=0):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s)
    if fl>0: [cv.drawPath(cub((-a,0),(-a*1.1,l*.5,-a*.3,l*.8,0,l),(a*.3,l*.8,a*1.1,l*.5,a,0)),P(c)) for a,l,c in((62,(300+40*math.sin(t*40))*fl,'#FF5A2C'),(42,(210+30*math.sin(t*53))*fl,'#FFC629'),(22,(120+20*math.sin(t*61))*fl,'#FFFFFF'))]
    [cv.drawPath(poly([(q*70,-150),(q*150,-20),(q*150,30),(q*60,-30)]),P('#D8352F')) for q in(-1,1)]; b=cub((-86,-10),(-130,-260,-90,-460,0,-580),(90,-460,130,-260,86,-10)); cv.drawPath(b,P('#F6F1E8')); cv.save(); cv.clipPath(b,True); cv.drawRect(R(30,-600,120,620),P('#CFC6B8',.7)); cv.drawRect(R(-150,-600,300,150),P('#D8352F')); cv.drawRect(R(-150,-66,300,26),P('#D8352F')); cv.restore(); cv.drawCircle(0,-360,46,P('#4A5A66')); cv.drawCircle(0,-360,34,P('#9FE0F2')); rr(cv,-42,-250,84,180,40,P('#4A5A66')); rr(cv,-34,-242,68,166,34,P('#1B2228' if open_ else '#DDD4C4')); rr(cv,-66,-12,132,26,8,P('#4A5A66')); cv.restore()
def s_open(cv,t):
    LD=.62; cv.save(); sh=18*math.exp(-max(0,t-LD)*5)*math.sin(t*80)*(t>LD); cv.translate(0,sh); venus(cv,t); y=lerp(930,1150,min(1,(t/LD))**2) if t<LD else 1150; rocket(cv,440,y,1.22,t,min(1,(1185-y)/1.22/340)*(1-pr(t,LD,LD+.12)),open_=t>1.0)
    for i in range(22): q=random.Random(i); sd=1 if i%2 else -1; p=pr(t+.25,0,1.9); x=440+sd*(60+q.uniform(150,620)*eo(p)); cv.drawCircle(x,1150-q.random()*110*p,(50+90*q.random())*(.5+p),P('#F2C07A',.85*(1-p),blur=8))
    k=eo(pr(t,1.0,1.5)); 
    if t>1.0: person(cv,lerp(440,800,k),1190+20*k,lerp(260,430,k),'front',t,walk=1-pr(t,1.4,1.6),look=-1.2*math.sin((t-1.5)*3))
    cv.restore(); p=back(pr(t,1.45,1.7)); cv.save(); cv.translate(800,640); cv.scale(p,p); cv.rotate(5); rr(cv,-170,-66,340,120,18,P('#FFFFFF')); text(cv,"MARS?",0,30,'bc9',110,'#D8352F',1,'c'); cv.restore()
def s_heat(cv,t):
    u=t-g("A1"); venus(cv,t); person(cv,300,1210,470,'front',t,look=.8); 
    for i in range(7): p=(t*1.1+i/7)%1; cv.drawPath(cub((220+i*26,770+300*p-16),(236+i*26,770+300*p+6,230+i*26,770+300*p+18,220+i*26,770+300*p+18),(210+i*26,770+300*p+18,204+i*26,770+300*p+6,220+i*26,770+300*p-16)),P('#BDEBFF',pr(u,.8,1.2)*(1-p)))
    ht=eo(pr(u,1.2,3.3)); x=540; rr(cv,x-34,430,68,560,34,P('#FFFFFF')); cv.drawCircle(x,1010,66,P('#FFFFFF')); cv.drawCircle(x,1010,48,P('#E5261F')); rr(cv,x-18,lerp(960,455,ht),36,1010-lerp(960,455,ht),16,P('#E5261F')); [cv.drawLine(x+40,480+i*56,x+66,480+i*56,P('#FFFFFF',stroke=7)) for i in range(9)]
    m=eio(pr(u,2.9,4.4)); X,Y_=800,1180; w=lerp(130,210,m); hh=lerp(110,26,m); cv.drawPath(cub((X-w,Y_),(X-w*.96,Y_-hh*.6,X-w*.8,Y_-hh,X-w*.7,Y_-hh),(X+w*.7,Y_-hh),(X+w*.8,Y_-hh,X+w*.96,Y_-hh*.6,X+w,Y_)),P('#7D8790')); cv.drawOval(R(X-w*1.1,Y_-20,w*2.2,44*max(.2,m)),P('#7D8790',m)); cv.drawOval(R(X-w*.5,Y_-hh+4,w*.7,hh*.25),P('#DCE3E8',.7)); text(cv,"LEAD",X,Y_-hh-26,'bc9',90,'#5A2408',1,'c')
    hud(cv,"THIS IS VENUS",f"{int(870*ht)}°F",t,'#FFFFFF',at=g("A1")+.1)
def s_deep(cv,t):
    u=t-g("A2"); p=eio(pr(u,.5,2.9)); L=3600; cam=p*(L-0)
    for a,b,c1,c2 in((0,1500,'#39C2DE','#136A9C'),(1500,3100,'#136A9C','#0A2A4A'),(3100,5600,'#0A2A4A','#C4641A')): cv.drawRect(R(0,a-cam,W,b-a+2),P(shader=lin((0,a-cam),(0,b-cam),[c1,c2])))
    [cv.drawCircle((i*137)%W+10*math.sin(t*2+i),((i*263)%4600)-cam,5+i%5*3,P('#E8FBFF',.45,stroke=4)) for i in range(60)]
    y=520-cam; [cv.drawOval(R(120+i*120+20*math.sin(t*3+i),y+i%3*50,70,32),P('#FFD28A')) for i in range(5)]; y=1560-cam; cv.save(); cv.translate(640,y); rr(cv,-230,-70,460,140,70,P('#F2C230')); rr(cv,-60,-130,120,80,16,P('#D99E1A')); cv.drawLine(20,-130,20,-180,P('#D99E1A',stroke=14)); [cv.drawCircle(a,0,26,P('#BDEBFF')) for a in(-120,-30,60)]; cv.restore(); y=2560-cam; cv.save(); cv.translate(380,y); cv.drawPath(cub((-260,0),(-240,-110,60,-130,220,-20),(300,-90),(290,80),(220,20),(60,110,-220,120,-260,0)),P('#31465E')); cv.drawCircle(-170,-20,10,P('#FFFFFF')); cv.restore()
    gy=4720-cam; cv.drawRect(R(0,gy,W,1500),P(shader=lin((0,gy),(0,gy+800),['#C4641A','#4E1E0A']))); sq=eo(pr(u,2.8,3.05)); wob=.03*math.sin(t*14)*(1-pr(u,3.1,4)); cv.save(); cv.translate(540,gy+80); cv.scale(1+.24*sq+wob,1-.30*sq-wob); person(cv,0,0,440,'front',t); cv.restore()
    if sq>0: [cv.drawPath(poly([(x-34,gy-500+40*math.sin(t*6)),(x,gy-440+40*math.sin(t*6)),(x+34,gy-500+40*math.sin(t*6))],False),P('#FFFFFF',sq*.9,stroke=20)) for x in(390,540,690)]
    hud(cv,"LIKE BEING UNDER",f"{int(3000*p):,} FT",t,at=g("A2")+.1)
def drop(cv,x,y,s,c,a=1): cv.drawPath(cub((x,y-34*s),(x+12*s,y-6*s,x+18*s,y+4*s,x+18*s,y+12*s),(x+18*s,y+34*s,x-18*s,y+34*s,x-18*s,y+12*s),(x-18*s,y+4*s,x-12*s,y-6*s,x,y-34*s)),P(c,a))
def s_rain(cv,t):
    u=t-g("A3"); venus(cv,t,top='#A8761A',mid='#E8B43C'); clouds(cv,t,190,'#D9C24A',12,30,.95,150)
    for i in range(44):
        q=random.Random(i); p=(t*q.uniform(.55,.95)+q.random())%1; x=40+q.random()*1000; y=400+p*330
        if p<.82: drop(cv,x,y,.95*(1-.55*p),AC,1)
        else: k=(p-.82)/.18; [cv.drawCircle(x+a*26*k,y-20*k-abs(a)*6,9+15*k,P('#F4FFD0',.7*(1-k),blur=4)) for a in(-1,0,1)]
    a=pr(u,2.6,2.9); cv.drawPath(poly([(x,775+8*math.sin(x*.02+t*3)) for x in range(60,1030,24)],False),P('#FFFFFF',.75*a,stroke=7)); text(cv,"DRY BELOW HERE",1000,842,'bc9',58,'#5A2A08',a,'r')
    person(cv,360,1215,420,'front',t,look=math.sin(t*1.5)*(u<5)); k=pr(u,5.4,5.55)
    if k>0: cv.save(); cv.translate(560,1060); cv.rotate(-12); s=1+1.2*(1-k); cv.scale(s,s); rr(cv,-250,-76,500,140,18,P('#D8352F',k,stroke=14)); text(cv,"USELESS",0,42,'bc9',146,'#D8352F',k,'c'); cv.restore()
    hud(cv,"ACID RAIN","NEVER LANDS" if u>2.7 else "YES, ACID",t,'#FFFFFF' if u>2.7 else AC,at=g("A3")+.6)
def s_bday(cv,t):
    u=t-g("B1"); pt=pr(u,2.5,2.9); cv.drawRect(R(0,0,W,H),P(shader=rad((540,640),1300,[mix('#3A2266','#F0559A',pt),mix('#120A2A','#6A2A8A',pt)]))); [cv.drawCircle((i*197)%W,(i*311)%1300,2+i%4,P('#FFFFFF',.7*(1-pt))) for i in range(70)]
    if pt<1:
        a=1-pt; 
        for i,(n,v,c,y) in enumerate((("1 DAY",243,'#FFC14A',560),("1 YEAR",225,'#7CC4FF',860))): k=eo(pr(u,.3+i*.7,1.0+i*.8)); w=850*v/243*k; text(cv,n,110,y-34,'bc9',96,'#FFFFFF',a*pr(u,.2+i*.7,.4+i*.7)); rr(cv,110,y,w,130,26,P(c,a)); k>.5 and text(cv,f"{int(v*k)} EARTH DAYS",140,y+90,'bc9',72,'#2A1440',a)
        hud(cv,"ON VENUS","DAY > YEAR",t,at=g("B1")+1.3)
    if pt>0:
        for i in range(60): q=random.Random(i); y=(q.random()*1400+t*q.uniform(160,330))%1500-60; cv.save(); cv.translate(q.random()*W+30*math.sin(t*3+i),y); cv.rotate(t*200+i*40); cv.drawRect(R(-11,-6,22,12),P(['#FFC629','#7CF0A0','#7CC4FF','#FFFFFF','#FF8A5A'][i%5],pt)); cv.restore()
        for i in range(4): x=130+i*270; y=520+30*math.sin(t*2+i)+(i%2)*90; cv.drawPath(poly([(x+10*math.sin(t*2+j+i),y+90+j*36) for j in range(7)],False),P('#FFFFFF',.7*pt,stroke=5)); cv.drawOval(R(x-62,y-80,124,160),P(['#FF6B6B','#FFD93B','#7CC4FF','#7CF0A0'][i],pt)); cv.drawOval(R(x-36,y-56,28,40),P('#FFFFFF',.5*pt))
        k=back(pr(u,2.55,2.9)); cv.save(); cv.translate(350,1215); cv.scale(k,k); h=430; jy=-abs(math.sin(t*6))*34; person(cv,0,jy,h,'front',t); cv.drawPath(poly([(-46,-h*.965+jy),(46,-h*.965+jy),(0,-h*1.24+jy)]),P('#7CF0A0')); cv.drawCircle(0,-h*1.25+jy,16,P('#FFFFFF')); cv.restore()
        cv.save(); cv.translate(760,1215); cv.scale(k,k); rr(cv,-170,-150,340,150,20,P('#FFF3E2')); rr(cv,-120,-260,240,120,18,P('#FFC9DC')); [cv.drawCircle(-150+i*50,-150,26,P('#FF8AB4')) for i in range(7)]; [(cv.drawRect(R(a-8,-330,16,74),P('#7CC4FF')),drop(cv,a,-352+4*math.sin(t*17+a),.7,'#FFC629')) for a in(-70,0,70)]; cv.restore(); hud(cv,"HAPPY BIRTHDAY","AGAIN",t,'#FFFFFF',at=g("B1")+2.9)
def lander(cv,x,y,s,t,arm=0,cap=1):
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawOval(R(-210,-40,420,70),P('#6E7A80')); cv.drawOval(R(-210,-52,420,60),P('#AEB9BE')); [cv.drawPath(poly([(-206+i*35,-10),(-189+i*35,20),(-172+i*35,-10)]),P('#E8EEF0')) for i in range(12)]; [cv.drawLine(a,-30,a*.62,-150,P('#7D888E',stroke=14)) for a in(-150,0,150)]; cv.drawCircle(0,-220,112,P('#C9D2D6')); cv.save(); q=skia.Path(); q.addCircle(0,-220,112); cv.clipPath(q,True); cv.drawOval(R(-10,-340,200,260),P('#96A2A8',.7)); cv.restore(); rr(cv,-96,-392,192,90,14,P('#B4BEC3')); cv.drawOval(R(-176,-420,352,56),P('#D9E0E3')); cv.drawLine(0,-420,0,-500,P('#8A959B',stroke=10)); cv.drawCircle(0,-506,15,P('#E5261F')); text(cv,"СССР",0,-200,'bc9',60,'#C2281E',1,'c'); cv.drawCircle(-96,-250,26,P('#2A3338')); cap and cv.drawCircle(-98,-250,30,P('#3E4A50'))
    a=math.radians(lerp(-80,38,arm)); bx,by=170,-60; ex,ey=bx+math.cos(a)*190,by+math.sin(a)*190; cv.drawLine(bx,by,ex,ey,P('#5A666C',stroke=18)); cv.drawLine(ex,ey,ex+26,ey+30,P('#E8EEF0',stroke=12)); cv.drawCircle(bx,by,18,P('#3E4A50')); cv.restore(); return
def s_venera(cv,t):
    u=t-g("B2"); gy=1130; venus(cv,t,gy); d=pr(u,0,1.3); y=lerp(-200,1180,d**.9) if d<1 else 1180; x=440; s=1.05; cap=u<1.75
    if d<1: cv.drawPath(cub((x-210,y-640),(x-200,y-860,x+200,y-860,x+210,y-640),(x,y-690)),P('#E85A2C')); [cv.drawLine(x+a,y-644,x,y-520,P('#FFF3DA',stroke=5)) for a in(-200,-70,70,200)]
    lander(cv,x,y,s,t,0,cap); k=pr(u,1.3,2.2); 0<k<1 and [cv.drawCircle(x+(i-5)*60*(1+k),1190-30*k,50+30*k,P('#F2C07A',.8*(1-k),blur=8)) for i in range(11)]
    if not cap:
        v=u-1.75; px=min(1,v/1.1); X=lerp(x-98*s,800,px); Y_=lerp(y-250*s,1214,px)-330*math.sin(math.pi*px); cv.save(); cv.translate(X,Y_); cv.rotate(720*px); cv.scale(1,1 if px<1 else .42); cv.drawCircle(0,0,40,P('#3E4A50')); cv.drawCircle(0,0,26,P('#5E6C73')); cv.restore()
    person(cv,920,1080,250,'front',t,look=-1.3); 
    txt="57:00" if u<2.9 else None; mn=57-min(50,int(max(0,u-2.9)*12)); u>1.3 and hud(cv,"SOVIET ROBOT, 1982" if u<2.7 else "TIME TO LIVE" if u<5 else "ITS ONLY JOB","LANDED" if u<2.7 and u>1.3 else "VENERA 14" if u<=1.3 else f"{mn} MIN" if u<5 else "POKE GROUND",t,at=g("B2")+1.35)
def s_cap(cv,t):
    u=t-g("B3"); venus(cv,t,980); cv.save(); z=1.05+.05*u; cv.translate(560,1060); cv.scale(z,z); cv.translate(-560,-1060); cv.drawOval(R(330,1040,460,150),P('#5A2408',.5,blur=14)); cv.drawOval(R(350,980,420,170),P('#2C363B')); cv.drawOval(R(350,960,420,170),P('#4E5C63')); cv.drawOval(R(410,984,300,118),P('#6E7E86')); text(cv,"LENS CAP",560,1062,'bc9',60,'#2C363B',1,'c'); tp=pr(u,.05,.3); y=lerp(500,1000,tp**2)-(20*math.sin((u-.3)*30)*math.exp(-(u-.3)*7) if u>.3 else 0); cv.drawLine(170,y-620,520,y-120,P('#5A666C',stroke=70)); cv.drawLine(170,y-620,520,y-120,P('#7D888E',stroke=34)); cv.drawCircle(520,y-120,52,P('#3E4A50')); cv.drawPath(poly([(486,y-110),(590,y-130),(566,y)]),P('#E8EEF0')); u>.3 and [cv.drawLine(560+math.cos(a)*270,1000+math.sin(a)*110,560+math.cos(a)*(270+110*eo(pr(u,.3,.6))),1000+math.sin(a)*(110+60*eo(pr(u,.3,.6))),P('#FFFFFF',1-pr(u,.6,.9),stroke=14)) for a in [i*.63 for i in range(10)]]; cv.restore(); person(cv,900,1000,300,'front',t,look=-1.6); k=back(pr(u,.35,.55)); k>0 and text(cv,"DINK",1000,560,'bc9',220*k,'#FFFFFF',1,'r',sh=16); hud(cv,"MISSION","COMPLETE?",t,at=g("B3")+.7)
def airship(cv,x,y,s,t,kid=1,c='#FFFFFF'):
    cv.save(); cv.translate(x,y); cv.rotate(2*math.sin(t*1.2+x)); cv.scale(s,s); [cv.drawPath(poly([(300,a*20),(430,a*120),(430,a*30)]),P('#2F6FB0')) for a in(-1,1)]; b=cub((-400,0),(-380,-170,-120,-190,60,-170),(240,-150,380,-60,410,0),(380,60,240,150,60,170),(-120,190,-380,170,-400,0)); cv.drawPath(b,P(c)); cv.save(); cv.clipPath(b,True); cv.drawOval(R(-460,40,960,240),P('#B9C9D6',.7)); [cv.drawArc(R(-600,-150+i*70-60,1200,160),20,140,False,P('#9FB2C2',.5,stroke=5)) for i in range(4)]; cv.drawRect(R(-420,-24,860,40),P('#2F6FB0')); [cv.drawRect(R(-180+i*64,-150,54,44),P('#21466E')) for i in range(6)]; cv.restore(); [cv.drawLine(a,150,a*.7,214,P('#5A6B7A',stroke=8)) for a in(-130,0,130)]; rr(cv,-190,206,380,150,44,P('#E8EEF2')); rr(cv,-166,226,332,86,30,P('#8FD8F2'))
    if kid: cv.save(); q=skia.Path(); q.addRoundRect(R(-166,226,332,86),30,30); cv.clipPath(q,True); person(cv,0,344,112,'front',t,look=math.sin(t*1.4)); cv.restore()
    cv.restore()
def s_up(cv,t):
    u=t-g("C1"); p=eio(pr(u,.2,2.6)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),[mix('#E88A1C','#5FB8E8',p),mix('#F9C24A','#FDF0CC',p),mix('#C4641A','#F4D27A',p)],[0,.55,1])))
    for i in range(14): q=random.Random(i); y=(q.random()*2100+p*5200*(.6+.4*q.random()))%2200-200; [cv.drawOval(R(q.random()*900-160+j*100,y+14*math.sin(j*2),300,120),P(mix('#F2B34A','#FFFFFF',p),.55)) for j in range(3)]
    if p>.95: [airship(cv,a+20*math.sin(t*.7+a),b,s,t,0,'#F4F7FA') for a,b,s in((900,1010,.24),(170,1060,.18))] if u>5.2 else None
    airship(cv,540,lerp(700,630,p)+14*math.sin(t*1.6),1.05,t); mi=int(30*p)
    for i,(s,a) in enumerate((("NORMAL PRESSURE",2.75),("NORMAL GRAVITY",3.75))):
        k=back(pr(u,a,a+.25))*(1-pr(u,5.0,5.2)); 
        if k>.01: cv.save(); cv.translate(540,1085+i*98); cv.scale(k,k); rr(cv,-330,-44,660,86,26,P('#1F8A4C')); cv.drawPath(poly([(-290,0),(-268,22),(-232,-22)],False),P('#FFFFFF',stroke=13)); text(cv,s,30,26,'bc9',70,'#FFFFFF',1,'c'); cv.restore()
    if u>5.3: k=pr(u,5.3,5.6); text(cv,"NASA CONCEPT: HAVOC",540,1180,'bc9',74,'#21466E',k,'c')
    hud(cv,"ALTITUDE",f"{mi} MILES",t,'#FFFFFF' if p<.6 else '#21466E',at=g("C1")+.05)
def s_house(cv,t):
    u=t-g("D1"); v=t-g("D2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#6CC4EE','#FFE9B8','#F2B84A'],[0,.5,1]))); cv.drawCircle(880,440,90,P('#FFFFFF')); glow(cv,880,440,280,'#FFFFFF',.8); cv.drawRect(R(0,1500,W,500),P('#D9922F')); clouds(cv,t,1180,'#F2C04A',12,40,.95,170); clouds(cv,t,1290,'#E8A83A',12,55,1,190); clouds(cv,t,1420,'#DB942C',12,65,1,260); clouds(cv,t,1540,'#D08A28',12,75,1,420)
    bb=16*math.sin(t*1.5); cv.save(); cv.translate(540,1120+bb); cv.scale(.82,.82); cv.translate(-540,-1120); q=cub((540,200),(820,200,900,420,800,560),(740,650,640,690,600,740),(480,740),(440,690,340,650,280,560),(180,420,260,200,540,200)); cv.save(); cv.clipPath(q,True); [cv.drawRect(R(180+i*104,180,104,600),P('#E5483A' if i%2 else '#FFF6E4')) for i in range(7)]; cv.drawOval(R(600,160,420,640),P('#000000',.12)); cv.restore(); [cv.drawLine(a,735,b,812,P('#7A4A26',stroke=8)) for a,b in((486,400),(594,680),(520,480),(560,600))]
    # the house
    rr(cv,300,1090,520,30,10,P('#7A4A26')); cv.drawRect(R(360,900,360,190),P('#FFF3DC')); cv.drawPath(poly([(320,904),(540,780),(760,904)]),P('#3E7AA8')); rr(cv,410,945,100,86,10,P('#8FD8F2')); cv.drawLine(460,945,460,1031,P('#FFFFFF',stroke=8)); [cv.drawCircle(414+i*23,1046,13,P(['#FF6B6B','#FFD93B','#FF9DC0'][i%3])) for i in range(5)]; op=pr(t,g("D2")-.35,g("D2")-.05); rr(cv,590,950,92,140,8,P('#1E2A33')); cv.save(); cv.translate(682,0); cv.scale(1-.82*op,1); rr(cv,-92,950,92,140,8,P('#C2452E')); cv.drawCircle(-76,1022,6,P('#FFD93B')); cv.restore(); 
    if op>.3: person(cv,636,1090,190,'front',t,look=1.5)
    cv.drawLine(340,1090,340,1040,P('#FFFFFF',stroke=8)); [cv.drawLine(310+i*26,1090,310+i*26,1046,P('#FFFFFF',stroke=7)) for i in range(3)]; cv.restore()
    # an umbrella is thrown out and the cloud eats it
    w=pr(t,g("D2")+.05,g("D2")+1.15)
    if w>0:
        x=lerp(660,880,w); y=1050+bb-240*math.sin(math.pi*min(1,w*1.0))*.8+lerp(0,150,w**2); ds=pr(w,.55,1); cv.save(); cv.translate(x,y); cv.rotate(20+120*w*.3); cv.saveLayerAlpha(None,int(255*(1-pr(w,.9,1)))); cv.drawLine(0,0,0,120,P('#5A3A22',stroke=10)); cv.drawArc(R(-4,100,36,36),0,180,False,P('#5A3A22',stroke=10)); um=skia.Path(); um.addArc(R(-110,-90,220,190),180,180); um.close(); cv.drawPath(um,P('#7A4BD0',1-ds)); [cv.drawArc(R(-110+i*28,-90,220-i*56,190),180,180,False,P('#4A3A5E',stroke=6)) for i in range(4)]; cv.restore(); cv.restore(); ds>0 and [cv.drawCircle(x+math.cos(i*1.3)*90,y-30-120*((t*1.5+i*.13)%1),14+18*((t*1.5+i*.13)%1),P(AC,.8*(1-((t*1.5+i*.13)%1)),blur=5)) for i in range(9)]
    if v>1.2: [cv.drawCircle(890+math.cos(i*1.3)*80,1170-170*((t*1.1+i*.13)%1),14+20*((t*1.1+i*.13)%1),P(AC,.7*(1-((t*1.1+i*.13)%1))*(1-pr(v,1.9,2.3)),blur=5)) for i in range(9)]
    hud(cv,"DREAM HOME" if v<0 else "THE CLOUDS","VENUS" if v<0 else "ARE ACID",t,'#21466E' if v<0 else '#3E7A0A',at=g("D1")+.1)
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("A1",s_open),("A2",s_heat),("A3",s_deep),("B1",s_rain),("B2",s_bday),("B3",s_venera),("C1",s_cap),("D1",s_up)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_house(cv,t)
    finish(cv,f,v=.28,g=.11); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
