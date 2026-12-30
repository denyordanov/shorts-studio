import sys; sys.path[:0]=["."]
from common import *; from face import *
EP="008_lightning"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.6
VI='#B58CFF'; EL='#CFF3FF'; HOT='#FF6A3C'; HIT=.16
rn=random.Random(3); RN=[(rn.random(),rn.random(),rn.random()) for _ in range(150)]
def bolt(cv,x0,y0,x1,y1,seed,w=20,a=1,c='#FFFFFF',gc='#A78BFF',br=4,jag=.16):
    q=random.Random(seed); pts=[(x0,y0),(x1,y1)]
    for _ in range(5):
        n=[pts[0]]
        for p,r in zip(pts,pts[1:]): d=math.hypot(r[0]-p[0],r[1]-p[1]); mx,my=(p[0]+r[0])/2,(p[1]+r[1])/2; nx,ny=-(r[1]-p[1])/max(d,1),(r[0]-p[0])/max(d,1); o=q.uniform(-1,1)*d*jag; n+=[(mx+nx*o,my+ny*o),r]
        pts=n
    pa=poly(pts,False); cv.drawPath(pa,P(gc,.55*a,blur=26,stroke=w*3.4)); cv.drawPath(pa,P(gc,.8*a,blur=7,stroke=w*1.7)); cv.drawPath(pa,P(c,a,stroke=w))
    for i in range(br): p=pts[q.randint(4,len(pts)-6)]; an=math.atan2(y1-y0,x1-x0)+q.uniform(-1.0,1.0); l=q.uniform(.12,.3)*math.hypot(x1-x0,y1-y0); bolt(cv,p[0],p[1],p[0]+math.cos(an)*l,p[1]+math.sin(an)*l,seed*7+i,w*.42,a*.9,c,gc,0,.2)
def storm(cv,t,fl=0,rain=1,top='#0D0B24',bot='#3A2F6B',gy=1150):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,gy),[mix(top,'#D9CCFF',fl),mix(bot,'#F4EEFF',fl)])))
    for i in range(9): q=random.Random(i+4); x=(q.random()*1500+t*18*(1+i%3))%1500-210; y=60+q.random()*260; [cv.drawOval(R(x+j*90-60,y+20*math.sin(j*2+i),230,130),P(mix(['#1D1840','#28215A','#151130'][i%3],'#CFC2FF',fl*.8),.92)) for j in range(4)]
    q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,gy-30*math.sin(x/W*math.pi)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P(shader=lin((0,gy-30),(0,H),[mix('#23304A','#BFB2F0',fl*.8),'#0A0C1A']))); 
    for i in range(46): x=(i*83)%W; y=gy+12+(i*37)%90; cv.drawLine(x,y,x-6,y-34,P(mix('#2F4262','#D8CCFF',fl*.6),stroke=6))
    if rain:
        for x,y,s in RN: X=(x*1300+t*-300)%1300-100; Y_=(y*2100+t*2600*(.7+.5*s))%2100-120; cv.drawLine(X,Y_,X-16,Y_+90,P('#BFC8FF',.18+.2*s,stroke=2+2.5*s))
def skel(cv,x,y,h):
    """x-ray flash: simple friendly skeleton"""
    s=h/100; cv.save(); cv.translate(x,y); cv.scale(s,s); c=P('#FFFFFF',stroke=5); cv.drawLine(0,-66,0,-32,c); [cv.drawArc(R(-15,-66+i*8,30,12),0,180,False,P('#FFFFFF',stroke=3)) for i in range(4)]; [cv.drawLine(0,-32,q*9,-28,c) or cv.drawLine(q*9,-28,q*9,-4,c) or cv.drawLine(q*9,-4,q*15,-4,c) for q in(-1,1)]; [cv.drawPath(poly([(0,-66),(q*20,-60),(q*30,-78)],False),c) for q in(-1,1)]; cv.drawOval(R(-13,-98,26,24),P('#FFFFFF')); rr(cv,-8,-80,16,9,3,P('#FFFFFF')); [cv.drawCircle(q*5,-87,3.6,P('#1a1040')) for q in(-1,1)]; cv.restore()
def aura(cv,x,y,h,t,a=1,n=7):
    for i in range(n): q=random.Random(int(t*15)*9+i); an=q.uniform(0,6.28); r=h*.30; bolt(cv,x+math.cos(an)*r*.7,y-h*.48+math.sin(an)*h*.46,x+math.cos(an)*r*1.6,y-h*.48+math.sin(an)*h*.62,q.randint(0,999),5,a,br=0,jag=.3)
def s_hit(cv,t):
    u=t-HIT; fl=0 if u<0 else (1 if u<.10 else .25 if u<.17 else 1 if u<.25 else max(0,.8*(1-pr(u,.25,1.4)))); z=1+.05*pr(u,0,4); cv.save(); cv.translate(540,900); cv.scale(z,z); cv.translate(-540,-900); storm(cv,t,fl); sh=10*math.exp(-max(u,0)*2)*math.sin(t*90)*(u>0); cv.translate(sh,0)
    al=0 if u<0 else 1 if u<.42 else max(0,1-pr(u,.42,.75)); 
    if u<0: person(cv,540,1150,430,'front',t)
    elif u<.40: cv.saveLayer(); person(cv,540,1150,430,'front',t); cv.drawRect(R(0,0,W,H),P('#120A34',1,blend=skia.BlendMode.kSrcATop)); cv.restore(); skel(cv,540,1150,430)
    else: person(cv,540,1150,430,'front',t,look=math.sin(t*20)*(u<2)); 
    if al>0: bolt(cv,700,-60,540,1150-430*.99,5+int(u*18),30,al)
    if u>0: aura(cv,540,1150,430,t,max(0,1-pr(u,1.0,2.6))); [cv.drawCircle(480+i*24+18*math.sin(t*3+i),720-((t*140+i*70)%330),18+((t*140+i*70)%330)*.12,P('#C9C4E8',.4*(1-((t*140+i*70)%330)/330)*pr(u,.8,1.4),blur=9)) for i in range(6)]
    if 0<u<.12: cv.drawRect(R(-100,-100,W+300,H+300),P('#FFFFFF',.85*(1-u/.12)))
    cv.restore()
    if t>1.5:
        k=back(pr(t,1.6,1.9)); sx,sy=850,520; r=78*k; [cv.drawLine(sx+math.cos(i*.785+t*.4)*r*1.25,sy+math.sin(i*.785+t*.4)*r*1.25,sx+math.cos(i*.785+t*.4)*r*1.55,sy+math.sin(i*.785+t*.4)*r*1.55,P('#FFC629',stroke=12)) for i in range(8)]; cv.drawCircle(sx,sy,r,P('#FFC629')); text(cv,"SUN",sx,sy+20*k,'bc9',58*max(.1,k),'#7A4A00',1,'c'); v=int(50000*eo(pr(t,1.5,3.3))); hud(cv,"LIGHTNING",f"{v:,}°F",t,at=1.5); p=pr(t,2.9,3.2); text(cv,"x5",1000,310,'bc9',170,HOT,p,'r',sh=14)
def s_ten(cv,t):
    u=t-g("H2"); storm(cv,t,.12*max(0,math.sin(t*3))); ko=pr(u,1.55,1.75)
    for i in range(10):
        x=150+(i%5)*195; y=760+(i//5)*330; dead=i==7; c=['#FFC629','#EF6A4C','#5AB0D8','#7CC46A','#C48AE0'][i%5]; p=back(pr(u,.05+i*.05,.3+i*.05)); cv.save(); cv.translate(x,y); cv.scale(p,p)
        if dead and ko>0: cv.rotate(-88*eio(ko)); 
        a=1-.55*ko if dead else 1; cv.saveLayerAlpha(None,int(255*a)); [rr(cv,q*20-13,-66,26,66,8,P('#26364A')) for q in(-1,1)]; cv.drawPath(poly([(-32,-164),(32,-164),(54,-54),(-54,-54)]),P(c)); up=(not dead) and u>1.6; [cv.drawLine(j*34,-150,j*64,-200-10*math.sin(t*9+i) if up else -96,P(mix(c,'#000000',.12),stroke=20)) for j in(-1,1)]; cv.drawCircle(0,-192,35,P(c)); cv.drawCircle(0,-188,25,P(SK)); [cv.drawCircle(j*9,-190,3.8,P('#20140f')) for j in(-1,1)]; cv.drawArc(R(-9,-184,18,12),20,140,False,P('#8a3a2a',stroke=4)); cv.restore(); cv.restore()
        if up: z=pr(u,1.6+i*.02,1.8+i*.02); cv.drawPath(poly([(x+30,y-240),(x+44,y-224),(x+74,y-262)],False),P('#7CF0A0',z,stroke=11))
    hud(cv,"SURVIVE","9 IN 10",t,'#7CF0A0',at=g("H2"))
def s_blink(cv,t):
    u=t-g("A1"); cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1150,['#3B2B86','#1A1244','#080518']))); 
    bl=pr(u,.0,.0); cx,cy=540,655; r=218; cv.drawCircle(cx,cy,r+26,P('#CFC6F2')); cv.drawCircle(cx,cy,r,P('#FFFFFF')); rr(cv,cx-34,cy-r-86,68,64,14,P('#CFC6F2')); [cv.drawLine(cx+math.sin(i*math.pi/30)*(r-14),cy-math.cos(i*math.pi/30)*(r-14),cx+math.sin(i*math.pi/30)*(r-(44 if i%5==0 else 28)),cy-math.cos(i*math.pi/30)*(r-(44 if i%5==0 else 28)),P('#2a2150',stroke=9 if i%5==0 else 4)) for i in range(60)]
    an=.9*eo(pr(u,.3,.42)); cv.drawPath(poly([(cx,cy)]+[(cx+math.sin(math.radians(k*.5*an))*(r-60),cy-math.cos(math.radians(k*.5*an))*(r-60)) for k in range(5)]),P(HOT)); cv.drawLine(cx,cy,cx+math.sin(math.radians(2*an))*(r-60),cy-math.cos(math.radians(2*an))*(r-60),P(HOT,stroke=13)); cv.drawCircle(cx,cy,20,P('#2a2150'))
    if u>.3: k=back(pr(u,.35,.55)); cv.save(); cv.translate(cx,cy+130); cv.scale(k,k); text(cv,"DONE",0,0,'bc9',110,HOT,1,'c'); cv.restore()
    if .28<u<.36: cv.drawRect(R(0,0,W,H),P('#FFFFFF',.8))
    # a roast chicken that needs much longer
    q=pr(u,2.1,2.4); 
    if q>0:
        cv.save(); cv.translate(300,1130+200*(1-eo(q))); cv.drawOval(R(-190,30,380,60),P('#D7DDEE')); c=skia.Path(); c.addOval(R(-140,-120,280,170)); cv.drawPath(c,P('#D98A3C')); cv.drawOval(R(-110,-104,150,70),P('#F2B46A')); [cv.drawLine(s*90,-10,s*170,-60,P('#D98A3C',stroke=44)) or cv.drawLine(s*170,-60,s*200,-78,P('#FFF3DC',stroke=20)) for s in(-1,1)]; cv.restore(); text(cv,"NEEDS 90 MIN",300,960,'bc9',70,'#FFFFFF',q,'c',sh=10)
        cv.save(); cv.translate(800,1200); person(cv,0,0,180,'front',t); cv.restore(); text(cv,"YOU GOT",800,935,'bc9',62,'#FFFFFF',q,'c',sh=10); text(cv,"0.001 SEC",800,1002,'bc9',76,HOT,q,'c',sh=10)
    hud(cv,"TIME","< 0.001 s",t,at=g("A1")+.3)
def outline(x,y,h):
    s=h/100; L=[(0,-100),(-14,-92),(-17,-80),(-16,-72),(-24,-60),(-30,-36),(-25,-24),(-17,-22),(-17,-2)]; return [(x+a*s,y+b*s) for a,b in L]
def s_skin(cv,t):
    u=t-g("A2"); storm(cv,t,.10,rain=1); h=620; x,y=540,1170; person(cv,x,y,h,'front',t,look=math.sin(t*2)*.6); O=outline(x,y,h)
    bolt(cv,640,-40,x,y-h,int(t*12)%40,16,.9,br=2)
    for s in(-1,1):
        pts=[(a if s<0 else 2*x-a,b) for a,b in O]; j=random.Random(int(t*20)+s); pp=[]
        for (a,b),(c,d) in zip(pts,pts[1:]):
            for k in range(4): pp.append((lerp(a,c,k/4)+j.uniform(-9,9),lerp(b,d,k/4)+j.uniform(-9,9)))
        pp.append(pts[-1]); pa=poly(pp,False); cv.drawPath(pa,P('#A78BFF',.7,blur=16,stroke=44)); cv.drawPath(pa,P('#FFFFFF',stroke=11))
        for i in range(5): p=(t*1.6+i/5)%1; k=p*(len(pp)-1); a,b=pp[int(k)]; cv.drawCircle(a,b,17,P('#FFFFFF')); glow(cv,a,b,64,'#CFF3FF',.8)
    [bolt(cv,x+s*100,y,x+s*330,y+24,int(t*14)+s,7,.9,br=1) for s in(-1,1)]
    p=back(pr(u,.5,.75)); 
    if p>0: cv.save(); cv.translate(x,y-h*.42); cv.scale(p,p); rr(cv,-150,-54,300,108,24,P('#2F9E6B')); text(cv,"MOSTLY OK",0,24,'bc9',62,'#FFFFFF',1,'c'); cv.restore()
    hud(cv,"A LOT OF THE CURRENT","OUTSIDE",t,EL,at=g("A2"))
def shoe(cv,x,y,s,rot):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); q=skia.Path(); q.moveTo(-60,-70); q.lineTo(30,-70); q.lineTo(40,-6); q.cubicTo(110,0,150,24,150,64); q.lineTo(-62,64); q.close(); cv.drawPath(q,P('#A34A2C')); cv.save(); cv.clipPath(q,True); cv.drawRect(R(-70,-90,40,200),P('#7E3520')); cv.restore(); rr(cv,-70,58,232,26,12,P('#3A1D14')); [cv.drawLine(-14,-46+i*24,34,-54+i*24,P('#FFE9C8',stroke=7)) for i in range(2)]; cv.restore()
def s_shoes(cv,t):
    u=t-g("B1"); bang=2.35; storm(cv,t,.9*max(0,1-abs(u-bang-.05)*6) if u>bang-.1 else .05); h=560; x,y=540,1165; st=pr(u,.6,1.5)
    for i in range(int(26*st)):
        q=random.Random(i); p=(t*q.uniform(.8,1.5)+q.random())%1; X=x+q.uniform(-150,150); cv.drawCircle(X+40*math.sin(t*2+i)*p,y-q.uniform(20,520)-p*300,22+66*p,P('#F2F0FF',.5*(1-p),blur=12))
    if u<bang: 
        person(cv,x+4*math.sin(t*70)*st,y,h,'front',t); 
        for i in range(18): q=random.Random(i+50); a=1-pr(u,.6,1.6); X,Y_=x+q.uniform(-105,105),y-q.uniform(150,480); cv.drawPath(poly([(X-9,Y_),(X,Y_-20),(X+9,Y_)]),P('#8FE0FF',a)); cv.drawCircle(X,Y_+3,10,P('#8FE0FF',a))
        [glow(cv,x+s*50,y-10,120,'#FFFFFF',.6*pr(u,1.4,bang)) for s in(-1,1)]
    else:
        v=u-bang; up=190*math.sin(min(1,v/.8)*math.pi)*(v<.8); cv.save(); person(cv,x,y-up,h,'front',t,look=0); s=h/100; [cv.drawRect(R(x+q*9*s-9*s,y-up-8.5*s,18*s,11*s),P(mix('#3A2F6B','#23304A',.9),0)) for q in(-1,1)]; [(rr(cv,x+q*9*s-6*s,y-up-16*s,12*s,17*s,18,P('#F4F1E6')),cv.drawRect(R(x+q*9*s-6*s,y-up-13*s,12*s,2*s),P('#E2553F')),cv.drawCircle(x+q*9*s-2*s,y-up-1.2*s,2.6*s,P(SK))) for q in(-1,1)]; cv.restore()
        for sd in(-1,1): X=x+sd*(60+v*430); Y_=y-30-900*v+720*v*v; shoe(cv,X,Y_,.95,sd*v*520); [cv.drawCircle(X-sd*k*34,Y_+k*46,26-k*4,P('#FFFFFF',.45*(1-k/5),blur=8)) for k in range(5)]
        k=pr(v,0,.5); cv.drawCircle(x,y-10,60+520*eo(k),P('#FFFFFF',1-k,stroke=26*(1-k)+1)); p=back(pr(v,.05,.25))*(1-pr(v,1.3,1.6)); text(cv,"POP",x+190,max(470,y-h-60-up),'bc9',190*p,'#FFC629',1,'c',sh=18) if p>.02 else None
    hud(cv,"SWEAT","STEAM" if st>.6 else "WET",t,EL,at=g("B1"))
def s_legs(cv,t):
    u=t-g("B2"); L=e("B2")-g("B2"); storm(cv,t,.05); bl=eio(pr(u,.4,1.3))*(1-eio(pr(u,L-1.3,L-.2))); x,y=540,1165; h=640; wb=bl*pr(u,.9,1.5); s=h/100; cv.save(); cv.translate(x,y); cv.rotate(4*math.sin(t*5)*wb); cv.translate(-x,-y); person(cv,x,y,h,'front',t,look=0 if u<1 else math.sin(t*2)); 
    for q in(-1,1): rr(cv,x+q*9*s-6*s,y-21.5*s,12*s,15.5*s,16,P(mix('#1D2A38','#4FA8FF',bl))); bl>0 and glow(cv,x+q*9*s,y-18*s,150,'#5AB0FF',.45*bl); [cv.drawLine(x+q*9*s-3*s+i*3*s,y-18*s,x+q*9*s-3*s+i*3*s,y-9*s,P('#CFEAFF',.5*bl,stroke=5)) for i in range(3)]
    cv.restore(); hud(cv,"YOUR LEGS","OFFLINE" if bl>.5 else "ONLINE",t,'#7CC4FF' if bl>.5 else '#7CF0A0',at=g("B2")); p=back(pr(u,2.7,3.0)); 
    if p>0: cv.save(); cv.translate(540,430); cv.scale(p,p); rr(cv,-440,-62,880,124,24,P('#FFFFFF')); text(cv,"KERAUNOPARALYSIS",0,32,'bc9',104,'#1D2A6B',1,'c'); cv.restore()
def fern(cv,x,y,an,l,w,k,dep,c,a):
    if dep<0 or l<8: return
    k_=min(1,k*1.6); x1,y1=x+math.cos(an)*l*k_,y+math.sin(an)*l*k_; cv.drawLine(x,y,x1,y1,P(c,a,stroke=w)); n=8 if dep>1 else 4
    if dep==0: return
    for i in range(1,n+1):
        f=i/(n+1); kk=pr(k,f*.55,1); 
        if kk<=0: continue
        for s in(-1,1): fern(cv,x+math.cos(an)*l*f,y+math.sin(an)*l*f,an+s*(.95-.25*f),l*(.44-.27*f),w*.62,kk,dep-1,c,a)
def s_fern(cv,t):
    u=t-g("C1"); L=e("C1")-g("C1"); fade=eio(pr(u,3.2,4.7)); cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1150,['#5B4AA8','#2A2060','#0F0A2A']))); 
    # a big bare forearm and hand across the frame
    q=skia.Path(); q.moveTo(-40,1010); q.cubicTo(260,960,500,930,720,820); q.lineTo(640,560); q.cubicTo(420,620,180,600,-40,600); q.close(); cv.drawPath(q,P(shader=lin((0,580),(0,1010),['#F7C19A','#D98F66']))); cv.save(); cv.translate(745,650); cv.rotate(-18); rr(cv,-95,-130,220,270,80,P('#F2B48C')); [rr(cv,96,-122+i*64,[150,180,170,130][i],52,26,P('#F2B48C')) for i in range(4)]; cv.save(); cv.rotate(-58); rr(cv,40,-150,150,56,28,P('#E8A67E')); cv.restore(); cv.restore(); cv.drawPath(poly([(-40,560),(110,560),(130,1050),(-40,1060)]),P(Y)); cv.drawPath(poly([(96,560),(130,560),(150,1050),(116,1050)]),P(YD))
    k=eo(pr(u,.3,2.0)); a=.9*(1-fade); fern(cv,150,800,-.14,470,11,k,2,'#D8344A',a); fern(cv,250,800,.55,190,7,pr(k,.3,1),1,'#D8344A',a); fern(cv,330,770,-.95,170,7,pr(k,.4,1),1,'#D8344A',a)
    hud(cv,"LICHTENBERG FIGURE",f"DAY {int(1+2*pr(u,3.0,4.4))}" if fade>0 or u>3 else "NOT A BURN",t,'#FF9DAA' if fade<.6 else '#7CF0A0',at=g("C1"),size=124); person(cv,880,1190,190,'front',t,look=-1.6)
def s_after(cv,t):
    u=t-g("C2"); L=e("C2")-g("C2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#2E3350','#14172A']))); rr(cv,600,330,340,430,14,P('#1C2038')); cv.drawRect(R(622,352,296,386),P(shader=lin((0,352),(0,738),['#4A5478','#6E7AA0']))); [cv.drawLine(630+(i*53)%280,360+((i*97+t*500)%370),624+(i*53)%280,390+((i*97+t*500)%340),P('#CFD8FF',.5,stroke=4)) for i in range(14)]; cv.drawLine(770,352,770,738,P('#1C2038',stroke=14)); cv.drawRect(R(0,1130,W,900),P('#1E2136')); rr(cv,110,900,560,250,50,P('#4A3F6E')); rr(cv,80,820,130,330,50,P('#584C82')); rr(cv,600,840,120,310,50,P('#584C82'))
    cape=pr(u,0,.2)*(1-pr(u,1.5,1.8)); x,y=410,1080
    if cape>0: q=skia.Path(); q.moveTo(x-60,y-250); q.lineTo(x+60,y-250); q.lineTo(x+190+20*math.sin(t*6),y+40); q.lineTo(x-190+20*math.sin(t*6+1),y+40); q.close(); cv.drawPath(q,P('#E2453F',cape))
    person(cv,x,y+50,390,'front',t*.4,look=.8*math.sin(t*.7)); rr(cv,140,1030,500,140,40,P('#4A3F6E'))
    # three of four
    if u>1.9:
        for i in range(4): p=back(pr(u,2.0+i*.14,2.25+i*.14)); c='#FF8A7A' if i<3 else '#7CF0A0'; X=180+i*240; cv.save(); cv.translate(X,560 if 0 else 610); cv.scale(p,p); cv.restore()
    lab=["MEMORY","PAIN","SLEEP"]; [ (lambda p: (cv.save(),cv.translate(230+[0,300,90][i],[600,520,440][i]),cv.scale(p,p),rr(cv,-120,-46,240,92,30,P('#FFFFFF',.95)),text(cv,lab[i],0,24,'bc9',64,'#3A2F5E',1,'c'),cv.restore()))(back(pr(u,3.0+i*.45,3.25+i*.45))) for i in range(3) if u>3.0+i*.45]
    hud(cv,"SUPERPOWERS","NO" if u>1.5 else "?",t,'#FF8A7A' if u>1.5 else '#FFFFFF',at=g("C2")); p=pr(u,2.3,2.6); text(cv,"LASTING PROBLEMS",1000,172,'bc7',44,'#ffffff',.8*p,'r',track=3,sh=8); text(cv,"3 IN 4",1000,300,'bc9',136,'#FF8A7A',p,'r',sh=14)
def s_roy(cv,t):
    u=t-g("D1"); hits=[1.75+i*.22 for i in range(7)]; n=sum(u>=h for h in hits); lh=max([h for h in hits if u>=h],default=-9); fl=max(0,1-(u-lh)*5)*(1 if n in(1,7) else .16) if n else 0; fire=pr(u,3.4,3.7)
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),[mix('#1B2B2A','#E9FFF4',fl),mix('#4C6A55','#F4FFF8',fl)]))); [cv.drawPath(poly([(x-w,1160),(x,1160-hh),(x+w,1160)]),P(mix(c,'#D8F4E4',fl*.7))) for x,w,hh,c in((90,150,640,'#23423A'),(300,130,520,'#2B5044'),(830,160,700,'#23423A'),(1010,140,560,'#2B5044'),(640,110,420,'#345E50'))]; cv.drawRect(R(0,1150,W,900),P(shader=lin((0,1150),(0,1700),['#3A4A34','#141C14'])))
    x,y=540,1170; s=5.6; sh=(12*math.sin(t*80) if u-lh<.15 else 0); cv.save(); cv.translate(x+sh,y); cv.scale(s,s); [rr(cv,q*10-7,-36,14,34,4,P('#4A5A3A')) for q in(-1,1)]; [rr(cv,q*10-8,-7,17,8,3,P('#2A1A12')) for q in(-1,1)]; rr(cv,-21,-76,42,46,8,P('#8A8F62')); cv.drawRect(R(-21,-40,42,5),P('#3A2A1A')); [cv.drawLine(q*20,-68,q*27,-40,P('#7C8156',stroke=10)) for q in(-1,1)]; cv.drawPath(poly([(4,-66),(14,-66),(9,-56)]),P('#F2C94C')); cv.drawOval(R(-14,-104,28,30),P(SK)); [cv.drawCircle(q*5.5,-90,1.8,P('#1a1210')) for q in(-1,1)]; cv.drawArc(R(-8,-88,16,9),15,150,False,P('#7A5236',stroke=3.2)); 
    if fire<.3: cv.drawOval(R(-25,-106,50,9),P('#6B5A36')); rr(cv,-15,-121,30,19,6,P('#7A683F'))
    else:
        for i in range(9): X=-13+i*3.3; hh=(13+7*math.sin(t*17+i*2))*fire; cv.drawPath(poly([(X-4.5,-100),(X+1.5*math.sin(t*12+i),-102-hh),(X+4.5,-100)]),P('#FF7A2E')); cv.drawPath(poly([(X-2.4,-100),(X,-102-hh*.55),(X+2.4,-100)]),P('#FFD85A'))
        hy=-150-40*pr(u,3.4,4); cv.save(); cv.translate(26,hy); cv.rotate(30+t*40); cv.drawOval(R(-25,-4,50,9),P('#6B5A36')); rr(cv,-15,-19,30,19,6,P('#7A683F')); cv.restore()
    cv.restore(); fire>0 and glow(cv,540,560,330,'#FF8A2E',.5*fire)
    if n and u-lh<.2: bolt(cv,540+[-300,260,-120,330,-360,90,200][n-1],-60,540,540,n*13,26,1-(u-lh)/.2*.6)
    hud(cv,"ROY SULLIVAN","PARK RANGER",t,at=g("D1"),size=120)
    if n: p=back(pr(u-lh,0,.16)); text(cv,f"x{n}",1000,470,'bc9',150+50*(2-p)*(p<1),HOT,1,'r',sh=16)
def s_blue(cv,t):
    u=t-g("E1"); hit=2.75; fl=max(0,1-(u-hit)*3) if u>hit else 0; cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),[mix('#3FA9E6','#FFFFFF',fl),'#CDEFF8']))); 
    for i in range(7): cv.drawOval(R(-160+i*52,420+30*math.sin(i*2),230,130),P(['#4A4470','#5B5488'][i%2])); 
    [cv.drawLine(-20+i*34,560,-36+i*34,760,P('#5B5488',.5,stroke=5)) for i in range(9)]; cv.drawCircle(880,330,80,P('#FFD94A')); glow(cv,880,330,230,'#FFC02E',.6)
    q=skia.Path(); q.moveTo(0,H); [q.lineTo(x,1010-40*math.sin(x/210)) for x in range(0,W+20,20)]; q.lineTo(W,H); q.close(); cv.drawPath(q,P('#7CC17A')); cv.drawRect(R(0,1140,W,900),P(shader=lin((0,1140),(0,1700),['#58B25C','#2F7A41'])))
    # picnic
    cv.save(); cv.drawPath(poly([(560,1160),(960,1160),(1030,1240),(500,1240)]),P('#F2F0EA')); [cv.drawPath(poly([(580+i*100,1160),(630+i*100,1160),(618+i*110,1240),(558+i*110,1240)]),P('#E2553F',.85)) for i in range(4)]; cv.restore(); person(cv,770,1190,330,'front',t,look=math.sin(t*1.5) if u<hit else -1.8)
    p=eo(pr(u,.5,1.9)); cv.drawLine(190,900,190+530*p,900,P('#1D2A6B',stroke=10)); [cv.drawLine(190+x,872,190+x,928,P('#1D2A6B',stroke=10)) for x in(0,530*p)]; text(cv,f"{int(10*p)} MILES",455,860,'bc9',120,'#1D2A6B',1,'c')
    if u>hit-.02 and u<hit+.55: q=u-hit; bolt(cv,120,470,520,420,3+int(q*20),18,1-pr(q,.3,.55),gc='#7A6AFF'); bolt(cv,520,420,650,1150,9+int(q*20),22,1-pr(q,.3,.55),gc='#7A6AFF')
    hud(cv,"SKY ABOVE YOU","CLEAR",t,'#1D3A6B',at=g("E1"))
def s_end(cv,t):
    u=t-g("E2"); v=t-g("E3"); k=eio(pr(u,0,2.6)); dk=pr(t,g("E3")-.1,g("E3")+.5); cv.save(); cv.translate(540,860); z=1+.10*k; cv.scale(z,z); cv.translate(-540,-860); storm(cv,t,.05+.5*max(0,1-abs(u-.15)*7),rain=0,top=mix('#3A78B0','#0D0B24',dk) if 0 else '#1A1840',bot='#5A4A8E')
    bigface(cv,t,op=1.0,lx=lerp(-16,0,pr(v,-.1,.2)),ly=lerp(0,-26,eio(pr(u,.5,1.1))),mouth='flat' if v<0 else 'o',cy=850,k=.98,dark=.12); 
    for i in range(11): # hair standing up
        X=540+(i-5)*34; hh=(60+22*math.sin(i*1.7))*eio(pr(u,.9,2.2)); cv.drawPath(poly([(X-9,585-abs(i-5)*-7),(X+(i-5)*6+4*math.sin(t*30+i),585-abs(i-5)*-7-hh),(X+9,585-abs(i-5)*-7)]),P('#3f2015')) if hh>4 else None
    cv.restore()
    for i in range(4): p=(t*.9+i/4)%1; r=200+p*900; cv.drawArc(R(60-r,300-r,2*r,2*r),-10,100,False,P('#CFC6FF',.35*(1-p),stroke=14))
    hud(cv,"THUNDER","HEARD",t,at=g("E2")) if v<0 else hud(cv,"YOU'RE","IN RANGE",t,HOT,at=g("E3")); q=pr(t,END-.12,END-.03); q>0 and cv.drawRect(R(0,0,W,H),P('#FFFFFF',q))
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("H2",s_hit),("A1",s_ten),("A2",s_blink),("B1",s_skin),("B2",s_shoes),("C1",s_legs),("C2",s_fern),("D1",s_after),("E1",s_roy),("E2",s_blue)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_end(cv,t)
    finish(cv,f,v=.36,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
