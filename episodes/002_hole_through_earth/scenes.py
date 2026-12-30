import sys; sys.path[:0]=["."]
from common import *; from globe import globe,proj
EP="002_hole_through_earth"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.55
rn=random.Random(21)
RK=[(rn.random(),rn.random(),rn.random(),rn.random(),rn.randint(0,1)) for _ in range(90)]
def shaft(cv,s,wallc,edge,bgc,hw=330,cx=540,bg2=None,y0=0,y1=H,neon=0,rock=1):
    cv.drawRect(R(0,y0,W,y1-y0),P(shader=lin((0,y0),(0,y1),[bg2 or bgc,bgc]))); per=2100
    cv.drawRect(R(cx-hw,y0,2*hw,y1-y0),P(shader=lin((cx-hw,0),(cx+hw,0),[ci('#000000',.55),ci('#000000',0),ci('#000000',0),ci('#000000',.55)],[0,.3,.7,1])))
    for sd in(-1,1):
        q=skia.Path(); q.moveTo(cx+sd*1200,y0-20)
        for y in range(int(y0)-20,int(y1)+40,20): 
            v=y+s; q.lineTo(cx+sd*(hw+ (0 if neon>.5 else 13*math.sin(v*2*math.pi/210)+9*math.sin(v*2*math.pi/84+1)+6*math.sin(v*2*math.pi/140))),y)
        q.lineTo(cx+sd*1200,y1+40); q.close(); cv.drawPath(q,P(wallc)); cv.save(); cv.clipPath(q,True); cv.clipRect(R(0,y0,W,y1-y0))
        if rock:
            for a,b,c,d,sdd in RK:
                if (sdd*2-1)!=sd: continue
                yy=(b*per-s)%per-60; xx=cx+sd*(hw+20+a*260); r=12+c*42; cv.drawOval(R(xx-r,yy-r*.6,2*r,r*1.2),P(mix(wallc,edge if d>.5 else '#000000',.28),.8))
        cv.drawPath(q,P(edge,.9,stroke=10)); cv.restore()
        if neon>0:
            for i in range(-1,14): yy=(i*170-s)%2210-170; cv.drawLine(cx+sd*hw,yy,cx+sd*(hw+260),yy+sd*0+40,P('#54F0FF',.35*neon,stroke=4))
            cv.drawLine(cx+sd*hw,y0,cx+sd*hw,y1,P('#54F0FF',.9*neon,stroke=7)); cv.drawLine(cx+sd*hw,y0,cx+sd*hw,y1,P('#54F0FF',.5*neon,blur=18,stroke=26))
def speed(cv,t,n,a=.5,c='#ffffff',up=True,ln=260,hw=300):
    for i in range(n):
        q=random.Random(i*7+1); x=540+q.uniform(-hw,hw); v=q.uniform(3200,5200); y=(q.random()*2600-t*v)%2600-350; l=ln*q.uniform(.5,1.3); cv.drawLine(x,y,x,y+l,P(c,a*q.uniform(.3,1),stroke=q.uniform(2,6)))
def earthmini(cv,f,x=960,y=235,r=72,c=Y):
    cv.drawCircle(x,y,r+5,P('#000000',.35)); 
    for rr_,cc in((1,'#5a8f5c'),(.97,'#B4532C'),(.55,'#F08A24'),(.2,'#FFF0B8')): cv.drawCircle(x,y,r*rr_,P(cc))
    cv.drawLine(x,y-r,x,y+r,P('#1a0f0a',.85,stroke=5)); yy=y-r+2*r*f; cv.drawCircle(x,yy,17,P(c,.45,blur=6)); cv.drawCircle(x,yy,10,P(c)); cv.drawCircle(x,yy,10,P('#1a0f0a',stroke=3))
# --- meadow with the hole
FL=[(rn.uniform(0,W),rn.uniform(1010,1330),rn.choice(['#FF7C6B','#FFFFFF','#FFD34D','#C79BFF'])) for _ in range(60)]
def meadow(cv,t):
    cv.drawRect(R(0,-400,W,1500),P(shader=lin((0,0),(0,950),['#2F8FD8','#9AD8F2'])))
    for i,(x,y,k) in enumerate(((170,470,1.1),(820,380,.9),(560,620,.6))):
        x+=t*14*(i+1)
        for dx,dy,r in((-70,8,46),(0,-14,66),(72,6,50),(20,22,52)): cv.drawCircle(x+dx*k,y+dy*k,r*k,P('#FFFFFF',.93))
    for c,b,am,ph in(('#6FB36B',900,70,0),('#4E9A55',960,46,2)):
        q=skia.Path(); q.moveTo(0,1400); [q.lineTo(x,b-am*math.sin(x/260+ph)) for x in range(0,W+20,20)]; q.lineTo(W,1400); q.close(); cv.drawPath(q,P(c))
    cv.drawRect(R(0,1000,W,1000),P(shader=lin((0,1000),(0,1500),['#5DB05A','#3F8A48'])))
    for x,y,c in FL:
        if abs(x-540)>370 or y<1080: cv.drawCircle(x,y,6,P(c)); cv.drawLine(x,y+6,x,y+20,P('#2f7038',stroke=3))
    for i in range(18): an=i/18*2*math.pi; cv.drawOval(R(540+math.cos(an)*352-44,1205+math.sin(an)*92-22,88,48),P(mix('#8a6a4a','#5d4532',(i*7%5)/5)))
    cv.drawOval(R(200,1115,680,180),P('#140d0a')); cv.drawOval(R(230,1140,620,150),P(shader=lin((0,1130),(0,1290),['#3a241a','#050304'])))
def pop_marker(cv,x,y,t,c,lab,al='c',dy=-46):
    u=(t*1.2)%1; cv.drawCircle(x,y,10+50*u,P(c,1-u,stroke=5)); cv.drawCircle(x,y,14,P(c)); cv.drawCircle(x,y,14,P('#ffffff',stroke=4)); text(cv,lab,x,y+dy,'bc9',58,'#FFFFFF',1,al,sh=12)
def splash(cv,x,y,u):
    for i in range(22): 
        q=random.Random(i); an=-math.pi*q.uniform(.12,.88); d=u*q.uniform(80,300); cv.drawCircle(x+math.cos(an)*d,y+math.sin(an)*d*1.1+260*u*u,q.uniform(5,16)*(1-u*.6),P('#D9F6FF',1-u))
def scene_globe(cv,t):
    cv.drawRect(R(0,0,W,H),P('#070B1C')); [cv.drawCircle(a*W,b*1500,c*2.6,P('#fff',.3+.6*d)) if False else cv.drawCircle(a*W,b*1500,.8+c*2,P('#ffffff',.3+.6*d)) for a,b,c,d,_ in RK]
    u=t-g("H2"); cn=u<g("H3")-g("H2")
    if cn: lon=lerp(-40,104,eio(pr(u,0,1.0))); lat=lerp(25,30,eio(u))
    else: k=eio(pr(t,g("H3")+.9,g("H3")+2.1)); lon=lerp(104,-98,eio(pr(t,g("H3")-.05,g("H3")+.75))) if t<g("H3")+.9 else lerp(-98,82,k); lat=lerp(30,-38,k) if k>0 else 32
    globe(cv,lon,lat)
    if cn and u>.9:
        x,y,z=proj(35,104,lon,lat); q=back(pr(u,1.0,1.25)); text(cv,"CHINA",x,y-70,'bc9',84,'#FFFFFF',1,'c',sh=12); [cv.drawLine(x-80*q,y-60*q*s,x+80*q,y+60*q*s,P('#FF4438',stroke=26)) for s in(-1,1)]
    if not cn:
        x,y,z=proj(39,-98,lon,lat)
        if z>.15 and t>g("H3")+.6: pop_marker(cv,x,y,t,'#FFC629',"YOU JUMP IN")
        x,y,z=proj(-39,82,lon,lat)
        if z>.5:
            pop_marker(cv,x,y,t,'#FF4438',"INDIAN OCEAN",dy=120); r=back(pr(t,g("H3")+2.05,g("H3")+2.45)); splash(cv,x,y,pr(t,g("H3")+2.05,g("H3")+2.9)); 
            if r>0: faller(cv,x,y-120*r,190,t,mood='wow',calm=.7)
def plate(cv,t):
    cv.drawRect(R(0,0,W,H),P(shader=rad((540,800),1100,['#CFA57A','#96694a','#5a3a2a']))); [cv.drawLine(0,y+18*math.sin(y),W,y,P('#5a3a2a',.18,stroke=5)) for y in range(20,H,64)]
    k=eio(pr(t,g("A1")+3.2,g("A1")+4.1)); x=lerp(540,300,k); s=lerp(1,.80,k); y=800
    cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawCircle(8,22,272,P('#000',.35,blur=22) if False else P('#000000',.35,blur=22)); cv.drawCircle(0,0,265,P('#3a3d42')); cv.drawCircle(0,0,265,P('#767d85',stroke=18)); cv.drawCircle(0,0,205,P('#08080a')); 
    for i in range(5): cv.drawCircle(0,6*i,200-i*34,P('#1b1512',.5,stroke=5))
    for i in range(12): an=i*math.pi/6; cv.drawCircle(math.cos(an)*236,math.sin(an)*236,12,P('#A8AFB6'))
    cv.restore()
    if k>0:
        px=lerp(1400,775,k); cv.save(); cv.translate(px,y); cv.scale(.8,.8); cv.drawCircle(8,22,262,P('#000000',.35,blur=22)); cv.drawCircle(0,0,258,P('#F3F1EA')); cv.drawCircle(0,0,180,P('#E2DFD5')); cv.drawCircle(0,0,178,P('#F8F6F0')); cv.drawArc(R(-240,-240,480,480),200,60,False,P('#FFFFFF',stroke=12)); cv.restore()
        text(cv,"SAME SIZE",540,1165,'bc9',104,'#FFFFFF',eo(pr(t,g("A1")+4.0,g("A1")+4.3)),'c',sh=16)
    yv=int(20*eo(pr(t,g("A1")+1.2,g("A1")+3.1))); hud(cv,"DEEPEST HOLE EVER DUG","7.6 MILES" if yv<1 else f"{yv} YEARS OF DIGGING",t,at=g("A1"),size=118)
def slicev(cv,t):
    cv.drawRect(R(0,0,W,H),P('#0A0A14')); u=pr(t,g("A2")-.1,e("A2")); z=lerp(26,1,eo(pr(t,g("A2")-.1,g("A2")+1.5))); cv.save(); cv.translate(540,520); cv.scale(z,z)
    cy=560
    for r,c in((560,'#6FA25F'),(548,'#A8502E'),(540,'#C2602F'),(400,'#DB7A2B'),(306,'#F4A02E'),(108,'#FFE79A')): cv.drawCircle(0,cy,r,P(c))
    cv.drawRect(R(-1.0,0,2.0,1.4+.0),P('#120805')); cv.drawLine(0,0,0,1.2,P('#120805',stroke=1.6)); cv.restore()
    k=eo(pr(t,g("A2")+1.2,g("A2")+1.7))
    if k>0:
        cv.drawLine(540,530,540,1080,P('#FFFFFF',.85*k,stroke=5)); [cv.drawLine(520,y,560,y,P('#FFFFFF',k,stroke=5)) for y in(530,1080)]; text(cv,"THE CENTER",575,1040,'bc9',60,'#2a1208',k); text(cv,"WE GOT HERE",575,510,'bc9',66,Y,k,sh=12); cv.drawCircle(540,521,12,P(Y,k))
    hud(cv,"PROGRESS",f"{0.2*eo(pr(t,g('A2'),g('A2')+1)):.1f}%",t,at=g("A2")-.05)
def wall(cv,t):
    u=t-g("B1"); s=u*2300; hit=g("B1")+3.55; dr=eio(pr(t,g("B1")+.9,hit)); sh=0; bk=t-hit
    if 0<bk<.45: sh=math.sin(bk*95)*22*(1-bk/.45)
    cv.save(); cv.translate(sh,0); shaft(cv,s if t<hit else (hit-g("B1"))*2300+bk*900,'#5B4052','#8d6a80','#1c1420',hw=340); speed(cv,t,16,.35*(1-pr(t,hit,hit+.2)))
    x=540+262*dr-(70*eo(bk/.5) if bk>0 else 0); faller(cv,x,760+ (60*pr(t,hit,hit+1)),430,t,rot=8*dr+(150*eo(bk/1.2) if bk>0 else 0))
    if bk>0: 
        for i in range(12): q=random.Random(i); v=eo(bk/.8); cv.drawRect(R(870-q.uniform(20,230)*v,700+q.uniform(-160,160)*v+240*v*v,q.uniform(10,34),q.uniform(10,30)),P('#8d6a80',1-pr(bk,.5,.9)))
        k=back(pr(bk,0,.15))*(1-pr(bk,.9,1.2)); text(cv,"BONK",690,560,'bc9',150*max(.01,k),'#FFFFFF',1,'c',sh=14)
    cv.restore()
    # spinning earth
    a=eo(pr(t,g("B1")+.3,g("B1")+.6)); cv.save(); cv.translate(930,270); cv.scale(a,a); cv.drawCircle(0,0,84,P('#1d5f8f')); cv.save(); cp=skia.Path(); cp.addCircle(0,0,84); cv.clipPath(cp,True)
    for i in range(4): x=((i*90+t*150)%360)-180; cv.drawOval(R(x-34,-40+(i%2)*34,68,52),P('#6FB36B'))
    cv.restore(); cv.drawArc(R(-112,-40,224,80),10,160,False,P(Y,stroke=10)); cv.drawPath(poly([(118,-12),(92,6),(120,24)]),P(Y)); cv.restore()
    hud(cv,"PROBLEM 1","THE SPIN",t,at=g("B1"))
def mine(cv,t):
    u=t-g("B2"); fall=pr(t,g("B2")+1.6,g("B2")+4.6); s=2700*fall**1.5; cv.drawRect(R(0,0,W,H),P('#A88B5C'))
    shaft(cv,s,'#B99F74','#6b5436','#3a2c1c',hw=210,bg2='#4a3a26',rock=1)
    for i in range(-1,12): yy=(i*230-s)%2760-230; cv.drawRect(R(330,yy,420,20),P('#7b5c38')); [cv.drawRect(R(xx,yy,22,230),P('#6d5030')) for xx in(330,728)]
    if s<900: cv.drawRect(R(0,-s,W,470),P('#A88B5C')); [cv.drawLine(xx,470-s,540,150-s,P('#4a3a26',stroke=20)) for xx in(300,780)]; cv.drawCircle(540,160-s,52,P('#4a3a26',stroke=16)); cv.drawRect(R(120,462-s,840,16),P('#4a3a26'))
    hitf=pr(t,g("B2")+4.0,g("B2")+4.6); y=lerp(420,800,eo(pr(t,g("B2")+1.6,g("B2")+2.4))); x=540+150*eio(pr(t,g("B2")+2.0,g("B2")+4.55)); st=t>g("B2")+4.6
    for k in range(7 if not st else 0): cv.drawCircle(x-2*k,y-34*k*min(1,fall*4),30-3*k,P('#dfe6ea',.22*(1-k/7)))
    for o in(0,1): cv.drawCircle(x-o*78*(1-0),y-o*66,34,P(shader=rad((x-o*78-12,y-o*66-14),52,['#FFFFFF','#A9B4BC','#4a5359'])))
    if st: 
        b=t-g("B2")-4.6; [cv.drawCircle(730+20*math.cos(i),800+20*math.sin(i)-40*b*i%60,8,P('#dbc79c',max(0,1-b))) for i in range(8)]; a=stamp_p(b); 
        if a>0: cv.save(); cv.translate(540,1080); cv.rotate(-7); cv.scale(1+(1-min(1,a))*1.5,1+(1-min(1,a))*1.5); cv.drawRect(R(-390,-76,780,130),P('#C0341F',a,stroke=12)); text(cv,"NEVER HIT BOTTOM",0,30,'bc9',112,'#C0341F',a,'c'); cv.restore()
    hud(cv,"MICHIGAN, TAMARACK MINE","1901",t,'#FFFFFF',at=g("B2")); cv.drawRect(R(0,0,W,H),P('#8a5a20',.13))
def stamp_p(b): return eo(pr(b,.15,.4))
def thick(cv,t):
    u=t-g("C1"); k=eio(pr(t,g("C1")+1.0,g("C1")+4.3)); v=1-k; s=2300*u-2300*3.6*(k*k)*.42; bg=mix('#171a2c','#1d7fa8',k); shaft(cv,s,mix('#4a3a5a','#1b4c6c',k),mix('#7d6a92','#58b6d8',k),bg,hw=340,bg2=mix('#0d1020','#5cc8e0',k)); speed(cv,t,int(16*v),.4*v)
    for i in range(34): q=random.Random(i); cv.drawCircle(540+q.uniform(-320,320)+20*math.sin(t+i),((q.random()*1900)-t*60*(1+q.random()))%1900,q.uniform(40,130),P('#CFF3FF',.10*k,blur=26))
    for i in range(16): q=random.Random(i+50); yy=(q.random()*1900-t*q.uniform(120,240))%1900; cv.drawCircle(540+q.uniform(-300,300)+12*math.sin(t*3+i),yy,q.uniform(6,18),P('#E8FCFF',.75*k,stroke=4))
    faller(cv,540+18*math.sin(t*1.3)*k,790+22*math.sin(t*1.7)*k,440,t*(1-.8*k),rot=10*math.sin(t*1.1)*k,mood='scared' if k<.6 else 'wow',calm=k)
    mi=int(100*k); hud(cv,"PROBLEM 2","THE AIR",t,at=g("C1")); text(cv,"DEPTH",1000,172,'bc7',44,'#ffffff',.8,'r',track=5,sh=8); text(cv,f"{mi} MI",1000,300,'bc9',120,'#ffffff',1,'r',sh=14)
def cheat(cv,t):
    u=t-g("C2"); n=eo(pr(t,g("C2")+.95,g("C2")+1.3)); shaft(cv,u*700,mix('#1b4c6c','#0b1030',n),mix('#58b6d8','#23306a',n),mix('#1d7fa8','#070a20',n),hw=340,neon=n,bg2=mix('#5cc8e0','#0a0f2e',n),rock=1 if n<.5 else 0)
    faller(cv,540,1010-30*n,330,t,calm=.6,mood='happy')
    for i,(s,a) in enumerate((("NO AIR",g("C2")+.95),("MAGIC WALLS",g("C2")+1.45))):
        k=back(pr(t,a,a+.22)); y=520+i*170
        rr(cv,220,y-92,104,104,18,P('#0a1030',.9)); rr(cv,220,y-92,104,104,18,P('#54F0FF',stroke=8))
        if k>0: cv.drawPath(poly([(242,y-40),(268,y-10),(330*1.0,y-96)],False),P('#7CFF6B',1,stroke=20*min(1,k))); 
        text(cv,s,356,y,'bc9',112,'#FFFFFF',.35+.65*min(1,max(0,k)),sh=12)
    hud(cv,"CHEAT CODES","ON",t,'#7CFF6B',at=g("C2")+.2)
    cv.drawRect(R(0,0,W,H),P('#ffffff',.8*(1-pr(t,g("C2")+.95,g("C2")+1.15)) if t>g("C2")+.95 else 0))
COL=[(0,'#4a3440','#7d5a66','#1a1018'),(.12,'#7a3426','#c0593a','#2a0f0c'),(.45,'#B4491C','#FF8A3A','#4a1606'),(.55,'#E07A14','#FFC04A','#7a2c04'),(.85,'#FFB52E','#FFF0A8','#D8730A'),(1.0,'#FFE08A','#FFFFFF','#FFB838')]
def pal(f):
    for (a,*x),(b,*y) in zip(COL,COL[1:]):
        if f<=b: k=pr(f,a,b); return [mix(p,q,k) for p,q in zip(x,y)]
    return COL[-1][1:]
def dive(cv,t):
    d2=g("D2"); f=.10*pr(t,g("D1"),d2)+.9*eio(pr(t,d2-.2,g("D3")-.3)); w,ed,bg=pal(f); fl=eio(pr(t,g("D3")-.4,g("D3")+.35)); v=1-fl; s=(t-g("D1"))*5200
    shaft(cv,s,w,ed,bg,hw=330,bg2=mix(bg,'#000000',.35*(1-f)),neon=.75); glow(cv,540,1500-560*f,900,'#FFF2B0',.75*f*f); speed(cv,t,int(34*v+3),.55*v+.05,ln=420)
    if fl>.3: 
        for i in range(24): q=random.Random(i); cv.drawCircle(540+q.uniform(-310,310)+15*math.sin(t+i),q.uniform(100,1700)+20*math.sin(t*.8+i*2),q.uniform(4,11),P('#FFFFFF',.7*fl))
    j=8*v*f; faller(cv,540+j*math.sin(t*41)+30*math.sin(t*.9)*fl,800+j*math.sin(t*37),430,t,rot=6*math.sin(t*3)*v+lerp(0,120,eio(pr(t,g("D3")-.3,e("D3")+.55))),mood='scared' if fl<.5 else 'wow',calm=fl)
    mn=19*pr(t,g("D1")+.2,g("D3")); 
    if t<d2: hud(cv,"FALLING FOR",f"{int(mn)}:{int(mn*60)%60:02d}",t,at=g("D1"))
    elif t<g("D3")-.05: k=eo(pr(t,d2+.2,d2+3.2)); hud(cv,"MILES PER HOUR",f"{int(17000*k):,}{'+' if k>.995 else ''}",t,'#FFFFFF',at=d2-.05); pass
    else: hud(cv,"YOUR WEIGHT","ZERO",t,'#FFFFFF',at=g("D3")-.05)
    earthmini(cv,.5*f)
def rise(cv,t):
    st=g("E1")+4.6; k=eo(pr(t,g("E1")+1.2,st+.35)); top=lerp(-900,990,k) # rim y in screen
    v=1-pr(t,g("E1"),st); cv.save()
    s=-(t-g("E1"))*2600*(1-.5*pr(t,g("E1"),st)); w,ed,bg=pal(.5-.5*pr(t,g("E1"),g("E1")+3)); shaft(cv,s,w,ed,bg,hw=330,neon=.75*(1-pr(k,.5,1))); 
    cv.save(); cv.clipRect(R(0,-10,W,max(0,top+10))); sky(cv,t,top); cv.restore()
    if top>-300: rim(cv,top)
    speed(cv,-t,int(22*v),.4*v)
    y=lerp(900,770,eio(pr(t,g("E1")+3,st+.3))); faller(cv,540,y,430,t,rot=lerp(120,360,eio(pr(t,g("E1"),st))),mood='scared' if t<st else 'wow',calm=.4+.6*pr(t,st-1,st)); cv.restore()
    m=19+19.18*eo(pr(t,g("E1"),st)); hud(cv,"SINCE YOU JUMPED",f"{int(m)}:{int(m*60)%60:02d}",t,at=g("E1")); earthmini(cv,.5+.5*eo(pr(t,g("E1"),st)))
def sky(cv,t,top):
    cv.drawRect(R(0,-100,W,top+120),P(shader=lin((0,top-1100),(0,top),['#14204a','#E2647A','#FFC27A']))); glow(cv,820,top-140,420,'#FFF0C0',.9); cv.drawCircle(820,top-140,80,P('#FFF6DA'))
    for i in range(9): y=top-120+i*16; cv.drawRect(R(0,y,W,400),P(mix('#2B6F9E','#14435f',i/9))); [cv.drawLine((q*173+i*77+t*40)%1200-60,y+7,(q*173+i*77+t*40)%1200,y+7,P('#BFEAFF',.35,stroke=4)) for q in range(7)]
def rim(cv,top):
    for i in range(16): x=i*72+20; 
    for sd in(-1,1):
        q=skia.Path(); q.moveTo(540+sd*600,top+60); q.lineTo(540+sd*600,top-26); q.quadTo(540+sd*420,top-50,540+sd*300,top-18); q.lineTo(540+sd*300,top+60); q.close(); cv.drawPath(q,P('#8a6a4a')); cv.drawPath(poly([(540+sd*600,top-26),(540+sd*450,top-44),(540+sd*300,top-18)],False),P('#C9A06F',stroke=16))
def grab(cv,t):
    u=t-g("E2"); slip=t>g("E3")-.02; cv.save(); cv.translate(540,820); z=1+.06*u; cv.scale(z,z); cv.translate(-540,-820)
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,640),['#14204a','#E2647A','#FFC27A']))); glow(cv,250,560,380,'#FFF0C0',.8); w,ed,bg=pal(0); cv.drawRect(R(0,640,W,1400),P('#120b14')); cv.drawRect(R(0,640,210,1400),P('#4a3440'))
    q=skia.Path(); q.moveTo(W+20,2000); q.lineTo(W+20,560); q.lineTo(690,600); q.quadTo(630,640,650,720); q.lineTo(680,2000); q.close(); cv.drawPath(q,P('#7a5a40')); cv.drawPath(poly([(W+20,560),(690,600),(642,650)],False),P('#C9A06F',stroke=34))
    k=eo(pr(u,.2,.55)); hx1=lerp(420,655,k); sl=eio(pr(t,g("E2")+1.3,e("E2")+.3)); hx1-=26*sl; hy=lerp(900,628,k)+sl*16; bx,by=430+14*math.sin(t*5),1010+30*sl
    faller(cv,bx,by,560,t,rot=-9+3*math.sin(t*4),mood='scared',calm=.2,hide=1)
    cv.drawPath(poly([(bx+68,by-140),(bx+140,by-230),(hx1,hy)],False),P(YD,stroke=58)); cv.drawPath(poly([(bx+68,by-140),(bx+140,by-230),(hx1-20,hy+10)],False),P(Y,stroke=44)); [cv.drawLine(hx1+i*22-20,hy,hx1+i*22+24-14*sl,hy-22+abs(i-1)*5,P(SK,stroke=23)) for i in range(4)]
    for i in range(8): q=random.Random(i); v=(u*q.uniform(.8,1.5)+q.random())%1; cv.drawRect(R(640+q.uniform(-20,50),650+v*700,q.uniform(6,18),q.uniform(6,16)),P('#C9A06F',(1-v)*sl))
    cv.restore(); r=pr(u,.35,1.9); cv.drawArc(R(810,170,170,170),-90,360*(1-r),False,P('#FF4438' if r>.5 else '#FFFFFF',stroke=20)); text(cv,f"{max(0,1-r):.1f}",895,280,'bc9',76,'#FFFFFF',1,'c',sh=8)
    hud(cv,"GRAB THE EDGE","NOW",t,'#FFFFFF',at=g("E2"))
def forever(cv,t):
    u=t-g("E3"); s=u*u*1500+u*600; f=pr(u,0,2.8); shaft(cv,s,'#4a3440','#7d5a66','#1a1018',hw=330,bg2='#05030a'); top=990-s
    if top>-200: cv.save(); cv.clipRect(R(0,-10,W,max(0,top+10))); sky(cv,t,top); cv.restore(); rim(cv,top)
    else: glow(cv,540,-60,500-120*f,'#FFC27A',.8*(1-f*.6))
    speed(cv,t,int(30*pr(u,.4,1.6)),.5); faller(cv,540,790+40*math.sin(u*2),lerp(430,300,f),t,rot=lerp(0,-20,f)+8*math.sin(t*3),mood='scared')
    tr=1+int(pr(u,.7,2.5)*999*pr(u,.7,2.5)**2); hud(cv,"TRIP NUMBER",f"{tr:,}" if tr<999 else "FOREVER",t,at=g("E3")); earthmini(cv,.5+.5*math.cos(u*u*3.2))
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK)
    if t<g("H2")-.05:
        j=eio(pr(t,.25,1.05)); dv=pr(t,.95,2.3); cam=1150*dv**1.6; cv.save(); cv.translate(0,-cam)
        if cam<1500: meadow(cv,t)
        cv.save(); cv.clipRect(R(0,1290,W,3000)); w,ed,bg=pal(.0); shaft(cv,0,'#6d4a35','#9a7050','#120b10',hw=330,y0=1290,y1=3400,bg2='#2a1a16'); cv.restore(); cv.drawRect(R(0,1290,212,60),P('#3F8A48')); cv.drawRect(R(868,1290,212,60),P('#3F8A48')); cv.restore()
        x=lerp(250,540,eo(pr(t,0,.9))); y=lerp(960,600,math.sin(min(1,t/.62)*math.pi/2)) if t<.62 else lerp(600,1240,((t-.62)/.75)**2) if t<1.37 else 1240+ (t-1.37)*1500
        y=y-cam; y=min(y,860) if t>1.2 else y; faller(cv,x,y,360,t,rot=-14*(1-pr(t,0,.8)),mood='happy' if t<.75 else 'scared'); speed(cv,t,int(24*pr(t,1.4,2.2)),.5)
    elif t<g("A1")-.05: scene_globe(cv,t)
    elif t<g("A2")-.1: plate(cv,t)
    elif t<g("B1")-.05: slicev(cv,t)
    elif t<g("B2")-.05: wall(cv,t)
    elif t<g("C1")-.05: mine(cv,t)
    elif t<g("C2")-.05: thick(cv,t)
    elif t<g("D1")-.05: cheat(cv,t)
    elif t<g("E1")-.05: dive(cv,t)
    elif t<g("E2")-.05: rise(cv,t)
    elif t<g("E3")-.02: grab(cv,t)
    else: forever(cv,t)
    finish(cv,f,v=.42,g=.13); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
