import sys; sys.path[:0]=["."]
from common import *
EP="005_ocean_floor"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.8
rn=random.Random(4); GL='#6CF7E4'; PK='#FF7AC8'
SN=[(rn.random(),rn.random(),rn.random(),rn.random()*6) for _ in range(150)]
KEY=[(0,0),(g("A1")+.3,0),(g("A1")+1.9,50),(e("A2"),180),(g("B1")+.3,230),(e("B1"),260),(g("B2")+1.6,3300),(e("B3"),4200),(g("C1")+1.2,12500),(e("C1"),13500),(g("C2")+1.6,27300),(e("C2"),29000),(g("D1")+.5,35850),(999,35850)]
def dep(t):
    for (a,x),(b,y) in zip(KEY,KEY[1:]):
        if a<=t<b: return lerp(x,y,eio(pr(t,a,b)))
    return 0
WC=[(0,'#3FC4E8','#1277B8'),(60,'#1F9BD6','#0A4F92'),(260,'#0F64AE','#05285E'),(1500,'#082F6B','#03102E'),(3300,'#040F2C','#010410'),(12500,'#050A1E','#01020A'),(36000,'#070916','#010106')]
def water(cv,d):
    for (a,p,q),(b,r,s) in zip(WC,WC[1:]):
        if a<=d<=b: k=(d-a)/(b-a); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),[mix(p,r,k),mix(q,s,k)]))); return
def rays(cv,t,a):
    if a<=0: return
    for i in range(7): x=-150+i*220+50*math.sin(t*.5+i); w=60+40*math.sin(t*.8+i*2); cv.drawPath(poly([(x,-40),(x+w,-40),(x+w+330,1500),(x+150,1500)]),P('#ffffff',1,blur=22,shader=lin((0,0),(0,1450),[ci('#D8F8FF',.30*a),ci('#D8F8FF',0)])))
def snow(cv,t,v,a=.6,c='#DDF3FF'):
    for x,y,s,ph in SN: yy=(y*2100-t*v*(.4+s))%2100-90; xx=x*W+18*math.sin(t*.8+ph); cv.drawCircle(xx,yy,1.5+3.6*s,P(c,a*(.3+.7*s))) if v<900 else cv.drawLine(xx,yy,xx,yy+v*.05*(.4+s),P(c,a*(.3+.5*s),stroke=1.5+3*s))
def bub(cv,x,y,t,n,sp=60,h=420,a=.8):
    for i in range(n): q=random.Random(i*3+1); p=(t*q.uniform(.5,1)+q.random())%1; r=q.uniform(5,17)*(.6+.6*p); X=x+q.uniform(-sp,sp)+14*math.sin(t*5+i); Y_=y-p*h; cv.drawCircle(X,Y_,r,P('#E8FBFF',.25*a*(1-p))); cv.drawCircle(X,Y_,r,P('#FFFFFF',a*(1-p),stroke=3.5))
def gauge(cv,t,d):
    p=eo(pr(t,g("A1")-.1,g("A1")+.4)); x=1016; y0,y1=430,1190; 
    if p<=0: return
    cv.drawLine(x,y0,x,y0+(y1-y0)*p,P('#ffffff',.35,stroke=8)); f=d/35850; [cv.drawLine(x-16,y0+(y1-y0)*k,x+16,y0+(y1-y0)*k,P('#ffffff',.55,stroke=5)) for k in(0,3300/35850,12500/35850,27300/35850,1)]
    y=y0+(y1-y0)*f; cv.drawLine(x,y0,x,y,P(Y,stroke=8)); cv.drawCircle(x,y,24,P(Y,.35,blur=9)); cv.drawCircle(x,y,17,P(Y)); cv.drawCircle(x,y,17,P('#10131c',stroke=4))
def dhud(cv,t,at=0): 
    d=dep(t); hud(cv,"DEPTH",f"{int(round(d,-1) if d>300 else d):,} FT",t,at=at); gauge(cv,t,d)
def boat(cv,x,y,s,t):
    cv.save(); cv.translate(x,y); cv.rotate(2.4*math.sin(t*1.6)); cv.scale(s,s); q=skia.Path(); q.moveTo(-330,-70); q.lineTo(330,-90); q.cubicTo(300,40,240,96,170,100); q.lineTo(-250,100); q.cubicTo(-310,70,-330,0,-330,-70); q.close(); cv.drawPath(q,P('#F2EFE6')); cv.save(); cv.clipPath(q,True); cv.drawRect(R(-340,20,700,100),P('#D8452F')); cv.drawRect(R(-340,-40,700,14),P('#1D3A5F')); cv.restore(); rr(cv,-120,-210,220,136,18,P('#FFFFFF')); rr(cv,-94,-186,76,60,8,P('#5FB6DC')); rr(cv,0,-186,76,60,8,P('#5FB6DC')); cv.drawLine(-150,-210,130,-210,P('#1D3A5F',stroke=16)); cv.restore()
def surf(cv,y,t,a=1):
    q=skia.Path(); q.moveTo(0,y-900); q.lineTo(W,y-900); [q.lineTo(x,y+15*math.sin(x/95+t*2.2)+8*math.sin(x/41-t*3)) for x in range(W,-20,-20)]; q.close(); cv.drawPath(q,P(shader=lin((0,y-900),(0,y),['#7FCDF2','#FFF0CE']))); return q
def s_surf(cv,t):
    z=eio(pr(t,1.75,2.55))
    if z<1:
        # the whole ocean in one picture
        cv.save(); k=1+5.5*z; cv.translate(540,420); cv.scale(k,k); cv.translate(-540,-420); cv.drawRect(R(0,0,W,H),P(shader=lin((0,420),(0,1750),['#35B8E0','#0B5CA6','#05285E','#020616','#010208'],[0,.10,.25,.45,1]))); surf(cv,420,t); cv.drawCircle(860,250,58,P('#FFD766')); boat(cv,600,404,.22,t); faller(cv,505,452,74,t,mood='wow',calm=.7)
        q=skia.Path(); q.moveTo(0,H); q.lineTo(0,900); q.cubicTo(200,960,330,1080,400,1300); q.cubicTo(450,1500,480,1640,540,1700); q.cubicTo(600,1640,630,1480,690,1280); q.cubicTo(760,1080,900,980,W,930); q.lineTo(W,H); q.close(); cv.drawPath(q,P('#15131C')); cv.drawPath(q,P('#3a3550',.8,stroke=5))
        p=eio(pr(t,.15,1.2)); cv.drawLine(505,520,505,520+1130*p,P(Y,stroke=9)); 
        if p>.95: cv.drawPath(poly([(475,1625),(505,1668),(535,1625)],False),P(Y,stroke=9))
        a=back(pr(t,.45,.75)); 
        if a>0: text(cv,"7 MILES",550,900,'bc9',150*a,'#FFFFFF',1-z*2,'l',sh=16)
        cv.restore()
    if z>.0:
        cv.saveLayerAlpha(None,int(255*eio(pr(z,.55,1)))); water(cv,0); rays(cv,t,1); snow(cv,t,20,.4); surf(cv,560,t); cv.drawCircle(880,250,70,P('#FFD766')); boat(cv,690,520,1.0,t); lk=pr(t,g("H1")+2.7,g("H2")+.1); y=lerp(860,700,eio(lk))+22*math.sin(t*2.1)
        faller(cv,430,y,470,t,rot=6*math.sin(t*1.4),mood='wow' if lk<1 else 'calm',calm=.85); bub(cv,430,y-120,t,8,80,200)
        if t>g("H2")+.2: a=back(pr(t,g("H2")+.2,g("H2")+.45)); by=8*math.sin(t*5); [cv.drawPath(poly([(x-34,1130+by-dy),(x,1092+by-dy),(x+34,1130+by-dy)],False),P('#FFFFFF',.9*a,stroke=15)) for x in(250,610) for dy in(0,56)]
        cv.restore()
def s_flip(cv,t):
    u=t-g("A1"); d=dep(t); fl=g("A1")+2.0-g("A1"); water(cv,d); rays(cv,t,1-.35*pr(d,0,60)); snow(cv,t,60+260*pr(u,1,3),.5); 
    if d<30: surf(cv,200-d*30,t)
    dn=u>fl; y=lerp(640,790,eio(pr(u,.3,2.2)))+10*math.sin(t*3); cv.save(); cv.translate(540,y); cv.rotate(172 if u<fl else lerp(172,360,eio(pr(u,fl,fl+.6)))); cv.translate(-540,-y); faller(cv,540,y,430,t*(.8 if not dn else 1),mood='wow' if not dn else 'scared',calm=.25 if not dn else .5); cv.restore(); bub(cv,540,y-150,t,12,90,500)
    c=GL if not dn else '#FF6A4D'; s=-1 if not dn else 1
    for x in(190,880):
        for i in range(4): p=(t*(1.1 if not dn else 1.9)+i/4)%1; yy=800+s*(p-.5)*560; cv.drawPath(poly([(x-46,yy-s*36),(x,yy),(x+46,yy-s*36)],False),P(c,math.sin(p*math.pi),stroke=20))
    if dn: k=back(pr(u,fl,fl+.25)); cv.save(); cv.translate(540,430); cv.scale(k,k); text(cv,"FLIP",0,30,'bc9',150,'#FF6A4D',1-pr(u,fl+.9,fl+1.2),'c',sh=16); cv.restore()
    dhud(cv,t,g("A1"))
def s_free(cv,t):
    u=t-g("A2"); water(cv,dep(t)); rays(cv,t,.5); snow(cv,t,1100,.45); cv.drawLine(760,-10,760,H,P('#FFFFFF',.8,stroke=7)); [cv.drawRect(R(748,(i*260-t*1500)%2080-80,24,60),P('#FF6A4D')) for i in range(8)]
    k=eio(pr(u,1.1,1.7)); w=(1-k)*22*math.sin(t*9); y=690; cv.save(); cv.translate(470+14*math.sin(t*1.3),y+110); cv.rotate(3*math.sin(t)); m='#14243C'
    cv.save(); cv.translate(0,-120); cv.rotate(w); cv.drawLine(-16,0,-14,-190,P(m,stroke=46)); cv.drawLine(16,0,14,-190,P('#0C182A',stroke=46)); cv.save(); cv.translate(0,-200); cv.rotate(w*1.2); cv.drawPath(poly([(-34,0),(34,0),(120,-210),(0,-176),(-120,-210)]),P('#F2603C')); cv.drawPath(poly([(0,0),(34,0),(120,-210),(0,-176)]),P('#C2452A')); cv.restore(); cv.restore()
    rr(cv,-62,-140,124,270,54,P(m)); cv.drawRect(R(14,-110,34,210),P('#0C182A')); 
    for s in(-1,1): cv.drawPath(poly([(s*54,96),(s*lerp(40,84,k),lerp(260,-20,k)),(s*lerp(12,74,k),lerp(360,-120,k))],False),P(m if s<0 else '#0C182A',stroke=34)); cv.drawCircle(s*lerp(12,74,k),lerp(366,-132,k),18,P(SK))
    cv.drawCircle(0,186,60,P(m)); cv.drawOval(R(-38,166,76,64),P(SK)); rr(cv,-42,178,84,32,14,P('#4FD0E8')); cv.restore(); bub(cv,470,500,t,5,40,300)
    dhud(cv,t,g("A2")-1); p=pr(u,1.4,1.7); text(cv,"SWIMMING",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=5,sh=8); text(cv,"NOPE",1000,300,'bc9',124,'#FF6A4D',p,'r',sh=14)
def lungs(cv,x,y,s,c='#FF93A6'):
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawLine(0,-230,0,-120,P('#E9708A',stroke=26)); 
    for q in(-1,1):
        cv.drawLine(0,-120,q*60,-70,P('#E9708A',stroke=22)); p=skia.Path(); p.moveTo(q*34,-150); p.cubicTo(q*120,-220,q*190,-20,q*186,150); p.cubicTo(q*170,220,q*60,200,q*24,150); p.cubicTo(q*10,60,q*14,-90,q*34,-150); p.close(); cv.drawPath(p,P(c)); cv.drawPath(p,P('#C94E6C',stroke=9)); cv.drawOval(R(q*96-22,-110,44,96),P('#ffffff',.35))
    cv.restore()
def s_lung(cv,t):
    u=t-g("B1"); water(cv,dep(t)); rays(cv,t,.25); snow(cv,t,700,.4); k=eio(pr(u,.4,1.9)); faller(cv,250,760+12*math.sin(t*2),330,t,rot=-6+5*math.sin(t*1.5),mood='scared',calm=.6)
    glow(cv,lerp(690,640,k),770,330,'#8FD8FF',.22); lungs(cv,lerp(690,640,k),800,lerp(1.25,.52,k)+.02*math.sin(t*5)); [cv.drawPath(poly([(690+s*lerp(330,190,k)+s*26,770-34),(690+s*lerp(330,190,k)-s*10,770),(690+s*lerp(330,190,k)+s*26,770+34)],False),P('#FFFFFF',.9*(1-pr(u,2,2.3)),stroke=14)) for s in(-1,1)]
    b=back(pr(u,2.35,2.65))
    if b>0:
        cv.save(); cv.translate(880,800); cv.scale(b*.82,b*.82); q=skia.Path(); q.moveTo(-28,-210); q.lineTo(28,-210); q.cubicTo(30,-150,74,-130,74,-60); q.lineTo(74,130); q.quadTo(74,160,44,160); q.lineTo(-44,160); q.quadTo(-74,160,-74,130); q.lineTo(-74,-60); q.cubicTo(-74,-130,-30,-150,-28,-210); q.close(); cv.drawPath(q,P('#6B2E1C')); cv.drawPath(q,P('#D9F2FF',.8,stroke=7)); cv.drawRect(R(-74,-40,148,96),P('#FF7A3C')); text(cv,"SODA",0,30,'bc9',62,'#FFFFFF',1,'c'); rr(cv,-34,-240,68,40,8,P('#FF7A3C')); cv.restore(); text(cv,"=",776,832,'bc9',110,'#FFFFFF',b,'c',sh=10)
    dhud(cv,t,g("B1")-1)
def s_dark(cv,t):
    u=t-g("B2"); d=dep(t); water(cv,d); k=pr(d,260,3200); rays(cv,t,.4*(1-k)); snow(cv,t,1500*(1-pr(u,1.6,2.2))+150,.45); faller(cv,540,780+10*math.sin(t*2),390,t,rot=8*math.sin(t*1.4),mood='scared',calm=.5,dark=.78*k)
    r=lerp(900,0,eio(pr(u,1.3,2.5))); 
    if r>5: glow(cv,540,-40,r,'#BFEFFF',.5)
    dhud(cv,t,g("B2")-1)
def jelly(cv,x,y,s,t,c):
    cv.save(); cv.translate(x,y); cv.scale(s,s); p=1+.12*math.sin(t*3+x); glow(cv,0,0,210,c,.45); q=skia.Path(); q.moveTo(-90*p,20); q.cubicTo(-90*p,-120/p,90*p,-120/p,90*p,20); q.quadTo(45,0,0,20); q.quadTo(-45,0,-90*p,20); q.close(); cv.drawPath(q,P(c,.45)); cv.drawPath(q,P(mix(c,'#ffffff',.5),.95,stroke=6))
    for i in range(6): X=-66+i*26; cv.drawPath(poly([(X+13*math.sin(j*.8+t*3+i)*j/6,20+j*30) for j in range(8)],False),P(c,.75,stroke=5))
    cv.restore()
def angler(cv,x,y,s,t):
    cv.save(); cv.translate(x,y); cv.scale(s,s); q=skia.Path(); q.moveTo(-170,10); q.cubicTo(-120,-150,90,-150,150,-20); q.lineTo(230,-80); q.lineTo(220,80); q.lineTo(150,40); q.cubicTo(80,150,-110,150,-170,10); q.close(); cv.drawPath(q,P('#1B2440')); cv.drawPath(q,P('#4C6BA8',.8,stroke=5)); m=skia.Path(); m.moveTo(-172,8); m.quadTo(-80,20,-30,-4); m.quadTo(-60,90,-140,70); m.close(); cv.drawPath(m,P('#05060C')); [cv.drawPath(poly([(-160+i*22,10+i%2*3),(-150+i*22,38),(-141+i*22,11)]),P('#EAF6FF')) for i in range(6)]; cv.drawCircle(-76,-46,22,P('#DDEBFF')); cv.drawCircle(-82,-44,10,P('#05060C')); lx,ly=-210,-150+10*math.sin(t*3); r=skia.Path(); r.moveTo(-40,-108); r.cubicTo(-90,-240,-190,-250,lx,ly); cv.drawPath(r,P('#4C6BA8',stroke=7)); glow(cv,lx,ly,170,'#FFF29A',.9); cv.drawCircle(lx,ly,19,P('#FFFBD0')); cv.restore()
def siph(cv,x,y,t,c,n=22):
    for i in range(n): X=x+i*36; Y_=y+46*math.sin(i*.45-t*2.2); a=.5+.5*math.sin(t*5-i*.7); glow(cv,X,Y_,46,c,.45*a+.1); cv.drawCircle(X,Y_,8+4*a,P(mix(c,'#ffffff',.6*a)))
def s_glow(cv,t):
    u=t-g("B3"); water(cv,5000); on=lambda a: pr(u,a,a+.12)*(1 if u>a+.3 else .5+.5*math.sin(u*70)); a1,a2,a3=on(.55),on(.9),on(1.25)
    for x,y,s,ph in SN[:90]: a=max(0,math.sin(t*2.2+ph*3)); cv.drawCircle(x*W,(y*1900-t*50)%1900,2+4*s,P(mix(GL,'#7FA8FF',s),a*a1*.9))
    for a,fn in((a1,lambda: (jelly(cv,250,620,1.15,t,GL),jelly(cv,880,1010,.62,t+2,PK))),(a2,lambda: siph(cv,120,1090,t,'#8FA8FF')),(a3,lambda: angler(cv,810,600+12*math.sin(t*1.7),1.0,t))):
        if a>0: cv.saveLayerAlpha(None,int(255*a)); fn(); cv.restore()
    faller(cv,520,830+10*math.sin(t*2),330,t*.6,rot=5*math.sin(t),mood='wow',calm=.8,dark=lerp(.85,.32,a1),tint='#0a1c44'); p=pr(u,1.3,1.6); dhud(cv,t,g("B3")-1); text(cv,"GLOWING",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=5,sh=8); [cv.drawCircle(818+i*58,262,21,P(GL if i<3 else '#33405c',p)) or (i<3 and glow(cv,818+i*58,262,54,GL,.5*p)) for i in range(4)]
def s_titan(cv,t):
    u=t-g("C1"); water(cv,dep(t)); snow(cv,t,1700*(1-pr(u,.9,1.5))+120,.4); k=eio(pr(u,.7,1.9)); y=lerp(1500,0,k); cv.save(); cv.translate(0,y); b=lin((0,560),(0,1500),['#2C4A63','#02060E'])
    glow(cv,350,640,700,'#5FA8C8',.22); q=skia.Path(); q.moveTo(215,600); q.cubicTo(230,900,330,1300,560,1990); q.lineTo(1200,1990); q.lineTo(1200,690); q.lineTo(760,650); q.lineTo(740,610); q.close(); cv.drawPath(q,P(shader=b)); cv.drawPath(poly([(215,600),(740,610),(760,650),(1200,690)],False),P('#7FA9BE',.9,stroke=9))
    for i in range(11): cv.drawLine(215+i*48,600+i*.8,215+i*48,556+i*.8,P('#7FA9BE',.8,stroke=5))
    cv.drawPath(poly([(215,556),(700,564)],False),P('#7FA9BE',.8,stroke=5)); [cv.drawCircle(420+i*82,800+i*5,13,P('#04090f')) for i in range(9)]; [cv.drawCircle(460+i*82,920+i*5,13,P('#04090f')) for i in range(9)]; cv.drawLine(560,600,470,250,P('#4F7288',stroke=17)); [cv.drawLine(215+i*0,570,480,290,P('#4F7288',.6,stroke=4)) for i in(0,)]; rr(cv,860,470,200,200,8,P('#1F3547')); 
    for i in range(24): q_=random.Random(i); X=q_.uniform(230,1050); Y0=610+q_.random()*40; l=q_.uniform(40,170); cv.drawLine(X,Y0,X+q_.uniform(-6,6),Y0+l,P('#9A5B34',.55,stroke=q_.uniform(4,10)))
    cv.drawPath(poly([(330,780),(352,760),(374,780),(352,800)]),P('#0a141d')); cv.drawLine(352,790,352,900,P('#0a141d',stroke=14)); cv.restore()
    faller(cv,170+20*math.sin(t),760-120*pr(u,2,5),230,t,rot=8*math.sin(t*1.4),mood='wow',calm=.7,dark=.4); dhud(cv,t,g("C1")-1); v=t-g("C1"); p=back(pr(v,3.6,3.9)); 
    if p>0: cv.save(); cv.translate(700,420); cv.scale(p,p); text(cv,"ONLY 1/3 DOWN",0,30,'bc9',112,Y,1,'c',sh=16); cv.restore()
def snail(cv,x,y,s,t):
    cv.save(); cv.translate(x,y); cv.scale(s,s); glow(cv,-20,0,330,'#F9D8E8',.35); w=[18*math.sin(t*5-i*.7)*i/9 for i in range(10)]; up=[(-170+i*52,-(96-i*9.5)+w[i]) for i in range(10)]; dn=[(-170+i*52,(80-i*8)+w[i]) for i in range(10)]; q=skia.Path(); q.moveTo(-232,0); q.quadTo(-232,-88,*up[0]); [q.lineTo(*p) for p in up[1:]]; q.lineTo(330,w[9]); [q.lineTo(*p) for p in dn[::-1]]; q.quadTo(-232,82,-232,0); q.close(); cv.drawPath(q,P(shader=lin((-230,0),(320,0),['#FBE3EA','#F2B9CE']))); cv.save(); cv.clipPath(q,True); cv.drawOval(R(-170,-10,190,90),P('#E98BA6',.45,blur=14)); cv.restore(); f=skia.Path(); f.moveTo(-90,20); f.quadTo(-40,120+20*math.sin(t*4),40,96); f.quadTo(0,40,-20,10); f.close(); cv.drawPath(f,P('#FFF3F6',.85)); cv.drawCircle(-158,-24,17,P('#1a1420')); cv.drawCircle(-163,-30,5,P('#ffffff')); cv.drawArc(R(-226,14,60,34),20,110,False,P('#C2708A',stroke=6)); cv.restore()
def s_fish(cv,t):
    u=t-g("C2"); water(cv,dep(t)); snow(cv,t,1900*(1-pr(u,1.1,1.8))+70,.38); L=e("C2")-g("C2"); x=lerp(1500,560,eo(pr(u,1.3,2.5))) if u<4.3 else lerp(560,-420,eio(pr(u,4.3,5.6))); al=pr(u,L-1.3,L); faller(cv,540,lerp(1000,800,al)+10*math.sin(t*2),lerp(260,190,al),t*.6,rot=6*math.sin(t),mood='wow',calm=.85,dark=.35)
    snail(cv,x,680+16*math.sin(t*1.6),1.15,t); dhud(cv,t,g("C2")-1); p=pr(u,2.3,2.6)*(1-pr(u,4.4,4.8)); text(cv,"DEEPEST FISH",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=5,sh=8); text(cv,"ON VIDEO",1000,290,'bc9',116,'#FBC3D6',p,'r',sh=14)
def plane(cv,x,y,s,c='#EEF3F7'):
    cv.save(); cv.translate(x,y); cv.scale(s,s); q=skia.Path(); q.moveTo(-250,6); q.cubicTo(-240,-44,-180,-46,-130,-46); q.lineTo(170,-40); q.lineTo(230,-110); q.lineTo(268,-110); q.lineTo(246,-20); q.cubicTo(240,30,150,38,60,40); q.lineTo(-190,40); q.cubicTo(-230,38,-250,24,-250,6); q.close(); cv.drawPath(q,P(c)); cv.drawPath(q,P('#24324A',.7,stroke=4)); cv.drawPath(poly([(-40,12),(50,12),(130,70),(90,74)]),P('#A9B7C4')); [cv.drawCircle(-170+i*30,-14,6,P('#2C4B77')) for i in range(11)]; cv.drawPath(poly([(230,-110),(268,-110),(254,-54),(192,-62)]),P('#E2553F')); cv.restore()
def floor_(cv,t,y=1150,a=1):
    q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,y+14*math.sin(x/140)+7*math.sin(x/53)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P(shader=lin((0,y),(0,H),['#5B5346','#1A1713']))); cv.drawPath(q,P('#8F8468',.6,stroke=6))
def s_jumbo(cv,t):
    u=t-g("D1"); water(cv,20000); glow(cv,540,860,900,'#35507A',.4); snow(cv,t,60,.4); floor_(cv,t); n=int(1+49*eio(pr(u,.7,3.0))); sq=1-.12*pr(u,.7,3); cv.save(); cv.translate(540,1160); cv.scale(1,sq); cv.translate(-540,-1160); person(cv,540,1160,250,'front',t,look=math.sin(t*3)); cv.restore(); top=1160-262*sq
    m=min(n,12)
    for i in range(m): a=i/11*2.6+.7; d=pr(u,a-.18,a); y=lerp(-200,top-26-i*47,d*d); (u>a-.18) and plane(cv,540+(26 if i%2 else -26)+3*math.sin(t*20+i)*(1-pr(u,3,3.3)),y,.72,'#EEF3F7' if i%2 else '#D7E1EA')
    dhud(cv,t,g("D1")-1); text(cv,"JUMBO JETS",1000,172,'bc7',44,'#ffffff',.8,'r',track=5,sh=8); text(cv,f"x{n}",1000,310,'bc9',150,Y,1,'r',sh=14)
def s_flat(cv,t):
    u=t-g("D2"); water(cv,20000); glow(cv,540,860,900,'#35507A',.4); snow(cv,t,60,.4); floor_(cv,t); fl=eo(pr(u,.05,.25))*(1-back(pr(u,1.45,1.8))); cv.save(); cv.translate(540,1160); cv.scale(1+.8*fl,max(.07,1-.94*fl)); cv.translate(-540,-1160); person(cv,540,1160,560,'front',t,look=math.sin(t*2)); cv.restore()
    p=back(pr(u,.25,.45)); 
    if p>0 and u<1.5: cv.save(); cv.translate(540,820); cv.scale(p,p); text(cv,"FLAT?",0,40,'bc9',210,'#FFFFFF',1,'c',sh=18); q=pr(u,1.0,1.3); q>0 and cv.drawLine(-260,-30,-260+520*q,-30,P('#FF6A4D',stroke=28)); cv.restore()
    if u>1.9:
        q=pr(u,1.9,2.6); c=skia.Path(); s=5.6; f=R(540-24*s,1160-72*s,48*s,50*s); cv.save(); cv.clipRect(R(0,1160-70*s*eio(q)*1.0-0,W,70*s)); k=skia.Path(); k.addRoundRect(R(540-15*s,1160-70*s,30*s,48*s),40,40); cv.clipPath(k,True); cv.drawRect(R(0,0,W,H),P('#4FC3F0',.78)); [cv.drawCircle(470+(i*47)%150,1150-((t*120+i*83)%330),7+i%3*3,P('#ffffff',.7,stroke=4)) for i in range(9)]; cv.restore(); cv.drawLine(540,520,540,560+20*q,P('#8FE0FF',q,stroke=7)); text(cv,"MOSTLY WATER",540,480,'bc9',120,'#8FE0FF',q,'c',sh=14)
    dhud(cv,t,g("D2")-1)
def whale(cv,x,y,s,c):
    cv.save(); cv.translate(x,y); cv.scale(s,s); q=skia.Path(); q.moveTo(-260,10); q.cubicTo(-240,-90,-40,-100,120,-40); q.cubicTo(200,-14,240,-14,280,-50); q.lineTo(330,-84); q.lineTo(320,-20); q.lineTo(350,30); q.lineTo(280,8); q.cubicTo(200,60,-40,110,-190,74); q.cubicTo(-250,60,-266,40,-260,10); q.close(); cv.drawPath(q,P(c)); cv.drawPath(poly([(-90,60),(-10,140),(-30,60)]),P(c)); cv.drawCircle(-190,10,8,P('#0b1020')); cv.restore()
def s_mic(cv,t):
    u=t-g("E1"); water(cv,20000); snow(cv,t,40,.35); floor_(cv,t); person(cv,330,1165,380,'front',t,look=1); x,y=690,900; cv.drawLine(x,y+70,x,1170,P('#B8C4CF',stroke=16)); [cv.drawLine(x,1080,x+s*90,1172,P('#B8C4CF',stroke=14)) for s in(-1,1)]; rr(cv,x-44,y-110,88,190,44,P('#E9A32B')); [cv.drawLine(x-34,y-70+i*26,x+34,y-70+i*26,P('#8a5a10',stroke=6)) for i in range(4)]; rr(cv,x-50,y+30,100,30,8,P('#59626E'))
    a=pr(u,2.6,3.0); b=pr(u,3.7,4.1); 
    if a>0: whale(cv,350-16*(u-2.6),560,.9*(.7+.3*a),mix('#050914','#3A5E8C',a))
    if b>0: cv.save(); cv.translate(840-30*(u-3.7),470); cv.scale(.75,.75); cv.drawPath(poly([(-230,0),(230,-10),(180,80),(-190,80)]),P('#3F4C66',b)); rr(cv,60,-110,110,100,8,P('#3F4C66',b)); [rr(cv,-190+i*62,-56,54,50,4,P(['#B5533E','#4F8A8A','#C79A3E','#6E5AA8'][i],.8*b)) for i in range(4)]; cv.restore()
    for (x0,y0,s0,c) in((330,600,2.7,GL),(840,540,3.8,'#FFB35C')):
        for i in range(4):
            p=(t*.8+i/4)%1
            if u>s0: r=60+p*330; an=math.degrees(math.atan2(y-y0,x-x0)); cv.drawArc(R(x0-r,y0-r,2*r,2*r),an-26,52,False,P(c,.7*(1-p),stroke=9))
    q=skia.Path(); 
    for X in range(80,1001,8): v=(8+46*max(a*abs(math.sin(t*2.2)),b*.8))*math.sin(X/19+t*13)*math.sin(X/71+t*3)*math.sin((X-80)/920*math.pi); (q.moveTo if X==80 else q.lineTo)(X,290+v)
    cv.drawPath(q,P(GL,.95,stroke=6)); text(cv,"MICROPHONE, 2015",80,172,'bc7',44,'#FFFFFF',.8,track=5,sh=8)
def bag(cv,x,y,s,t):
    cv.save(); cv.translate(x,y); cv.rotate(5*math.sin(t*1.5)); cv.scale(s,s); w=8*math.sin(t*2.4); q=skia.Path(); q.moveTo(-150,150); q.cubicTo(-190,40,-170+w,-60,-130,-120); q.lineTo(-112,-250); q.cubicTo(-100,-290,-60,-290,-56,-250); q.lineTo(-50,-130); q.quadTo(0,-100,50,-130); q.lineTo(56,-250); q.cubicTo(60,-290,100,-290,112,-250); q.lineTo(130,-120); q.cubicTo(180-w,-50,186,50,150,150); q.quadTo(0,190,-150,150); q.close(); cv.drawPath(q,P('#F4F8FA',.94)); cv.drawPath(q,P('#A9BBC6',stroke=6)); [cv.drawPath(poly([(X,-100),(X+14,20),(X-8,140)],False),P('#C6D3DB',stroke=6)) for X in(-112,112)]; text(cv,"THANK",0,0,'bc9',78,'#E2553F',1,'c'); text(cv,"YOU",0,70,'bc9',78,'#E2553F',1,'c'); cv.drawArc(R(-46,70,92,50),25,130,False,P('#E2553F',stroke=8)); cv.restore()
def s_bag(cv,t):
    u=t-g("E2"); v=t-g("E3"); rv=eio(pr(v,-.15,.35)); water(cv,36000); floor_(cv,t,1150)
    px=lerp(60,300,eio(pr(u,0,3.2))); hx0,hy0=px+100,955; tx,ty=820,1010; bag(cv,tx,ty,.78,t); 
    # darkness with a flashlight cone
    cv.saveLayer(); cv.drawRect(R(0,0,W,H),P('#010208',.965)); an=math.atan2(ty+20-hy0,tx-hx0)+ (1-rv)*(.16*math.sin(t*1.9)-.62*(1-pr(u,2.2,4.6))*0-.52*(1-rv)); Lg=lerp(560,1050,rv); w=lerp(.14,.30,rv); clr=skia.Paint(AntiAlias=True); clr.setBlendMode(skia.BlendMode.kDstOut); clr.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)); cv.drawPath(poly([(hx0,hy0)]+[(hx0+math.cos(an+w*(k/8-1))*Lg,hy0+math.sin(an+w*(k/8-1))*Lg) for k in range(17)]),clr); clr2=skia.Paint(AntiAlias=True); clr2.setBlendMode(skia.BlendMode.kDstOut); clr2.setShader(rad((px,1000),300,[ci('#000000',.75),ci('#000000',0)])); cv.drawCircle(px,1000,300,clr2); cv.restore()
    cv.drawPath(poly([(hx0,hy0)]+[(hx0+math.cos(an+w*(k/8-1))*Lg,hy0+math.sin(an+w*(k/8-1))*Lg) for k in range(17)]),P('#ffffff',1,blur=12,shader=rad((hx0,hy0),Lg,[ci('#FFF3C0',.30),ci('#FFF3C0',.02)])))
    for x,y,s,ph in SN[:70]: cv.drawCircle(x*W,(y*1200-t*20)%1200,1.5+2.5*s,P('#ffffff',.22))
    person(cv,px,1160,330,'side',t,walk=1-pr(u,2.9,3.2),hold=True); rr(cv,hx0-8,hy0-14,54,26,8,P('#59626E')); glow(cv,hx0+46,hy0,70,'#FFF3C0',.9)
    if v<-.1 and u>1.0:
        a=pr(u,1.0,1.4)*(1-pr(v,-.35,-.1)); g2=.5+.5*math.sin(t*3); cv.drawOval(R(tx-90,ty-60,180,150),P('#8FA3B8',.10*a+.05*g2*a,blur=18)); text(cv,"?",tx,ty-150,'bc9',170,'#FFFFFF',a*(.6+.4*g2),'c',sh=14)
    p=pr(u,2.6,2.9)*(1-pr(v,-.2,.05)); hud(cv,"FIRST HUMANS HERE","1960",t,at=g("E2")+2.4) if v<0 else hud(cv,"FIRST PLACE","BAG",t,Y,at=g("E3"))
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("A1",s_surf),("A2",s_flip),("B1",s_free),("B2",s_lung),("B3",s_dark),("C1",s_glow),("C2",s_titan),("D1",s_fish),("D2",s_jumbo),("E1",s_flat),("E2",s_mic)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_bag(cv,t)
    finish(cv,f,v=.42,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
