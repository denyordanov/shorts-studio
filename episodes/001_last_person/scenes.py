import sys,json; sys.path[:0]=[".","episodes/001_last_person"]
from kit import *; from script import S
T=json.load(open("build/t.json")); C=build_caps(S,T); s0=lambda k:T[k][0]
rnd=random.Random(11); END=T["END"][0]+2.0
def hud(cv,small,big,t=0,c='#FFFFFF',at=0,y=250):
    p=eo(pr(t,at,at+.25)); text(cv,small,80,y-78,'bc7',44,c,.75*p,track=5,sh=8); text(cv,big,80-(1-p)*60,y+50,'bc9',136,c,p,sh=14)
def fmt(n): return f"{int(n):,}"
# ================= CITY =================
LAY=[]
for L,(n,hmin,hmax,base) in enumerate([(16,300,560,905),(13,260,470,915),(9,170,330,925)]):
    bs=[]; x=-60
    while x<W+40:
        w=rnd.randint(70,120)+L*28; h=rnd.randint(hmin,hmax)
        if L<2 and 380<x+w/2<700: h*=.72
        cols=max(3,w//(19+L*3)); rows=int(h//(24+L*4)); win=[]
        for r in range(rows-1):
            for q in range(cols):
                if rnd.random()<.72: win.append((x+8+q*(w-16)/cols,base-h+16+r*(h-10)/rows,(w-16)/cols*.55,(h-10)/rows*.5,rnd.random()))
        bs.append((x,w,h,base,win,rnd.random(),rnd.random()<.35)); x+=w+rnd.randint(-6,16)
    LAY.append(bs)
STARS=[(rnd.uniform(0,W),rnd.uniform(0,900),rnd.uniform(.6,2.3),rnd.uniform(0,6.3)) for _ in range(420)]
MW=[]
for _ in range(1500):
    u=rnd.uniform(-.1,1.1); g=rnd.gauss(0,1); MW.append((-80+u*1240+g*55,860-u*900+g*75,rnd.uniform(.5,1.7),rnd.random()))
CROWD=[]
for i in range(46):
    z=rnd.random()**.7; y=960+z*330; CROWD.append((y,540+rnd.uniform(-1,1)*(180+z*420),70+z*225,rnd.choice(['#38465c','#5b3d4e','#2f4f56','#664a3c','#41415f','#7a5a52']),rnd.uniform(.42,1.15)))
CROWD=[c for c in sorted(CROWD) if not(abs(c[1]-540)<120 and c[0]>1060)]
def city(cv,t,night=0,power=1,stars=0,crowd=False,px=0,person_=True,look=0):
    top=mix('#4E8FA8','#050817',night); mid=mix('#F6C28B','#101a3c',night); low=mix('#FFE3B3','#23305c',night)
    cv.drawRect(R(0,-50,W,1010),P(shader=lin((0,0),(0,930),[top,mid,low],[0,.68,1])))
    if night<1: glow(cv,760,760+night*400,420,'#FFF1C9',.9*(1-night)); cv.drawCircle(760,760+night*400,64,P('#FFF7DF',1-night))
    if stars>0:
        for x,y,r,b in MW: cv.drawCircle(x,y,r,P(mix('#BFD2FF','#FFD9F0',b),stars*(.4+.6*b)))
        for i in range(9): 
            u=i/8; cv.drawCircle(-20+u*1120,840-u*820,120,P(mix('#5566c8','#b06ab8',(i%3)/2),.30*stars,blur=60))
        for x,y,r,ph in STARS: cv.drawCircle(x,y,r,P('#FFFFFF',stars*(.55+.45*math.sin(t*3+ph))))
    for L,bs in enumerate(LAY):
        k=(L+1)/3; cv.save(); cv.translate(540,900); z=1+px*(.05+.09*L); cv.scale(z,z); cv.translate(-540,-900)
        base=mix(mix('#C99B86','#6c6377',k),mix('#1a2347','#070a18',k),night); lit=mix('#FFE9B8','#FFCB62',night); off=mix(mix(base,'#ffffff',.13),'#0b1024',night)
        for x,w,h,b,win,ph,ant in bs:
            cv.drawRect(R(x,b-h,w,h+30),P(base)); cv.drawRect(R(x+w*.72,b-h,w*.28,h+30),P('#000000',.13))
            if ant: cv.drawLine(x+w/2,b-h,x+w/2,b-h-60,P(base,stroke=4)); 
            on=skia.Path(); of=skia.Path(); alive=power>ph
            fl=alive and power-ph<.05 and int(t*24)%2
            for wx,wy,ww,wh,q in win: (on if alive and not fl and q<.35+.5*night else of).addRect(R(wx,wy,ww,wh))
            cv.drawPath(of,P(off,.9)); cv.drawPath(on,P(lit,.35+.6*night))
            if night>.3 and alive: cv.drawRect(R(x,b-h,w,h),P('#FFB84D',.07*night,blur=18))
        cv.restore()
    # road
    rd=mix('#6f6a72','#0a0d1a',night); cv.drawRect(R(0,925,W,1000),P(mix('#9c8d88','#0d1122',night)))
    cv.drawPath(poly([(455,925),(625,925),(1505,1925),(-425,1925)]),P(shader=lin((0,925),(0,1925),[mix(rd,'#c9a58e',.4*(1-night)),mix(rd,'#000000',.35)])))
    for i in range(9):
        a=((i+t*.0)/9)**2.2; b=((i+.5)/9)**2.2; ya,yb=930+a*990,930+b*990; cv.drawPath(poly([(540-2-a*13,ya),(540+2+a*13,ya),(540+2+b*13,yb),(540-2-b*13,yb)]),P(mix('#F3E2C4','#39425f',night),.75))
    for sx in(-1,1):
        for i in range(5):
            u=(i+.6)/5; u=u**1.9; y=935+u*560; x=540+sx*(108+u*560); cw=30+u*230; ch=16+u*105; col=['#7c4a48','#41606b','#8b7d6c','#4b4f6b','#6d5a4a'][(i+(sx>0)*2)%5]; col=mix(col,'#0c1122',night*.85)
            cv.drawOval(R(x-cw*.55,y-ch*.1,cw*1.1,ch*.25),P('#000000',.35,blur=6)); rr(cv,x-cw/2,y-ch*.62,cw,ch*.6,ch*.16,P(col)); rr(cv,x-cw*.36,y-ch,cw*.72,ch*.5,ch*.18,P(mix(col,'#000000',.2))); rr(cv,x-cw*.3,y-ch*.93,cw*.6,ch*.32,ch*.1,P(mix('#cfe3e8','#141b33',night)))
            for q in(-1,1): cv.drawCircle(x+q*cw*.4,y-ch*.36,ch*.07,P(mix('#c2402c','#3a1518',night)))
    if crowd:
        for y,x,h,c,ph in CROWD:
            k=pr(t,ph,ph+.32)
            if k<1:
                a=1-k; s=h/100; cv.save(); cv.translate(x,y); cv.scale(s,s)
                if k==0: cv.drawOval(R(-20,-3,40,7),P('#000000',.3,blur=2))
                pp=P(mix(c,'#fff2d8',k),a); rr(cv,-9,-36,8,36,3,pp); rr(cv,1,-36,8,36,3,pp); rr(cv,-15,-76,30,46,11,pp); cv.drawCircle(0,-87,10.5,pp); cv.restore()
            if k>0:
                q=random.Random(int(x*7)); u=pr(t,ph,ph+1.0)
                if u<1:
                    for _ in range(16): cv.drawCircle(x+q.uniform(-.17,.17)*h+u*q.uniform(-30,60),y-q.uniform(0,.95)*h-u*q.uniform(30,190),q.uniform(1.5,4.5)*(1-u)*h/170,P('#FFEFC9',1-u))
    if person_: person(cv,540,1180,330,'back',t,look=look,dark=.45*night*(1-.35*stars))
# ================= UNDERGROUND (world y starts at 1720) =================
PEB=[(rnd.uniform(0,W),rnd.uniform(1740,3500),rnd.uniform(4,20),rnd.random()) for _ in range(150)]
def under(cv,t,wl):
    cv.drawRect(R(0,1720,W,60),P('#11131c')); cv.drawRect(R(0,1780,W,1900),P(shader=lin((0,1780),(0,3500),['#3a2a26','#241a1d','#120d12'])))
    for x,y,r,b in PEB: cv.drawOval(R(x,y,r*1.7,r),P(mix('#4d3a33','#1b1315',b),.8))
    for y,c in((1850,'#5b4a45'),(1905,'#7b4a2e')): cv.drawLine(0,y,W,y,P(c,stroke=22)); cv.drawLine(0,y-6,W,y-6,P('#ffffff',.13,stroke=4)); [rr(cv,x,y-17,18,34,4,P(mix(c,'#000000',.3))) for x in range(90,W,260)]
    ty,by=2030,2720 # tunnel
    cv.drawRect(R(0,ty-26,W,by-ty+66),P('#0b0c12')); cv.drawRect(R(0,ty,W,by-ty),P(shader=lin((0,ty),(0,by),['#26323b','#3b4a50','#1c2429'])))
    for r in range(9):
        for q in range(-1,12): rr(cv,q*100+(r%2)*50+3,ty+8+r*54,94,48,4,P('#ffffff',.045))
    rr(cv,330,ty+70,420,74,8,P('#0d1016')); text(cv,"NEXT TRAIN  --:--",540,ty+121,'bc7',44,'#F2A33A',.9 if int(t*2)%2 else .45,'c')
    # train
    cv.save(); cv.translate(0,0); x0,yt,hh=150,ty+215,370
    cv.drawRect(R(0,by-60,W,60),P('#15191d')); cv.drawRect(R(0,by-72,W,12),P('#6b6f73'))
    rr(cv,x0,yt,1200,hh,34,P(shader=lin((0,yt),(0,yt+hh),['#C9D2D6','#8E9AA1','#5f6a70']))); cv.drawRect(R(x0,yt+235,1200,26),P('#2E6E9E'))
    for i in range(5):
        wx=x0+60+i*215
        if i%2: rr(cv,wx,yt+50,130,290,10,P('#7b878d')); rr(cv,wx+14,yt+66,44,150,8,P('#16222a')); rr(cv,wx+72,yt+66,44,150,8,P('#16222a')); cv.drawLine(wx+65,yt+50,wx+65,yt+340,P('#4b555a',stroke=4))
        else: rr(cv,wx-10,yt+62,160,132,12,P('#16222a')); cv.drawPath(poly([(wx,yt+180),(wx+50,yt+70),(wx+85,yt+70),(wx+35,yt+180)]),P('#ffffff',.08))
    for wx in(260,420,820,980): cv.drawCircle(wx,by-88,34,P('#22282c')); cv.drawCircle(wx,by-88,14,P('#586066'))
    cv.restore()
    # water
    if wl>0:
        y=lerp(by+4,ty+40,wl); q=skia.Path(); q.moveTo(0,by+12)
        for x in range(0,W+20,18): q.lineTo(x,y+9*math.sin(x/70+t*3)+5*math.sin(x/31-t*4.3))
        q.lineTo(W+20,by+12); q.close()
        cv.drawPath(q,P('#1E8C9A',.62,shader=lin((0,y),(0,by),[ci('#3FC3C4',.62),ci('#0F5468',.86)])))
        cv.save(); cv.clipPath(q,True)
        for i in range(26):
            b=random.Random(i); bx=b.uniform(0,W); u=(t*b.uniform(.25,.6)+b.random())%1; cv.drawCircle(bx+8*math.sin(t*4+i),by-u*(by-y),b.uniform(3,9),P('#D8FFFF',.4,stroke=2.5))
        cv.restore()
        q2=skia.Path(); [ (q2.moveTo if x==0 else q2.lineTo)(x,y+9*math.sin(x/70+t*3)+5*math.sin(x/31-t*4.3)) for x in range(0,W+20,18)]; cv.drawPath(q2,P('#C9FFFA',.85,stroke=6))
        for i,(fx,c) in enumerate(((250,'#E8E2D0'),(700,'#C24B3A'),(930,'#E8E2D0'))):
            fy=y+9*math.sin(fx/70+t*3)+5*math.sin(fx/31-t*4.3); cv.save(); cv.translate(fx+20*math.sin(t*.7+i),fy); cv.rotate(70+12*math.sin(t*2+i)); cv.drawPath(poly([(-14,-26),(14,-26),(10,22),(-10,22)]),P(c)); cv.drawRect(R(-15,-30,30,7),P('#3a2a22')); cv.restore()
    # pump
    rr(cv,40,by-300,150,240,14,P('#B4482E')); cv.drawLine(115,by-300,115,1720,P('#8c3a26',stroke=34)); cv.drawLine(107,by-300,107,1720,P('#ffffff',.14,stroke=7)); cv.drawCircle(115,by-190,52,P('#1a1212'))
    for k in range(4): cv.save(); cv.translate(115,by-190); cv.rotate(k*90+18); rr(cv,-7,-46,14,44,7,P('#8d8d8d')); cv.restore()
    cv.drawCircle(160,by-275,9,P('#ff3b30' if int(t*3)%2 else '#4a1512'))
    if int(t*3)%2: glow(cv,160,by-275,60,'#ff3b30',.7)
# ================= PLANT =================
def tower(cv,x,b,h,w,c1,c2):
    q=skia.Path(); q.moveTo(x-w/2,b); q.cubicTo(x-w*.30,b-h*.45,x-w*.26,b-h*.7,x-w*.33,b-h); q.lineTo(x+w*.33,b-h); q.cubicTo(x+w*.26,b-h*.7,x+w*.30,b-h*.45,x+w/2,b); q.close()
    cv.drawPath(q,P(shader=lin((x-w/2,0),(x+w/2,0),[c1,mix(c1,c2,.35),c2],[0,.35,1]))); cv.drawOval(R(x-w*.33,b-h-13,w*.66,26),P(mix(c2,'#000000',.45)))
def plant(cv,t):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),['#1b2a2c','#5d6b42','#D9B24A'],[0,.6,1]))); glow(cv,560,1090,620,'#FFD166',.5)
    for i in range(7): cv.drawPath(poly([(i*210-90,1130),(i*210+60,1130-60-40*((i*37)%3)),(i*210+250,1130)]),P('#3d4a35'))
    for i,(x,h,w) in enumerate(((330,520,400),(770,600,450))):
        for k in range(9):
            u=(k/9+t*.10)%1; a=(1-u)*.30*cl(1.6-t*.45); cv.drawCircle(x+u*170+20*math.sin(k*2+t),1120-h-20-u*430,50+u*120,P('#E9E3C6',a,blur=26))
        tower(cv,x,1130,h,w,'#B9B48E','#4a5143')
        on=(t*1.6+i*.5)%1<.45; cv.drawCircle(x-w*.33+8,1130-h,9,P('#ff4632' if on else '#5a1a14')); 
        if on: glow(cv,x-w*.33+8,1130-h,90,'#ff4632',.8)
    rr(cv,430,1010,250,120,6,P('#59604c')); cv.drawArc(R(470,915,170,190),180,180,True,P('#7b8166'))
    cv.drawRect(R(0,1126,W,900),P(shader=lin((0,1126),(0,1700),['#2c3527','#0c100c'])))
    for x in range(-20,W+80,90): cv.drawLine(x,1190,x,1290,P('#12170f',stroke=7))
    for y in(1205,1240,1275): cv.drawLine(0,y,W,y,P('#12170f',stroke=4))
    person(cv,175,1285,215,'back',t,dark=.25)
# ================= GLOBE =================
def _land():
    d=json.load(open("data/land-110m.json")); sc,tr=d['transform']['scale'],d['transform']['translate']; A=[]
    for a in d['arcs']:
        x=y=0; o=[]
        for dx,dy in a: x+=dx;y+=dy;o.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
        A.append(o)
    arr=np.zeros((1024,2048,4),np.uint8); cv=skia.Surface(arr).getCanvas(); q=skia.Path(); q.setFillType(skia.PathFillType.kEvenOdd)
    for g in d['objects']['land']['geometries']:
        for pol in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            for ring in pol:
                pts=[]
                for i in ring: s=A[i] if i>=0 else A[~i][::-1]; pts+=s if not pts else s[1:]
                q.addPoly([skia.Point((x+180)/360*2048,(90-y)/180*1024) for x,y in pts],True)
    cv.drawPath(q,P('#ffffff')); return arr[:,:,0].astype(np.float32)/255
LAND=_land(); GR_=430; yy,xx=np.mgrid[-GR_:GR_,-GR_:GR_].astype(np.float32); rr2=(xx**2+yy**2)/GR_**2; MK=rr2<1; ZZ=np.sqrt(np.clip(1-rr2,0,1)); TILT=math.radians(28)
YR=(-yy/GR_)*math.cos(TILT)+ZZ*math.sin(TILT); ZR=ZZ*math.cos(TILT)-(-yy/GR_)*math.sin(TILT); LATI=((90-np.degrees(np.arcsin(np.clip(YR,-1,1))))/180*1023).astype(int); LONB=np.degrees(np.arctan2(xx/GR_,ZR)); GRID=((np.abs(((LONB*0+np.degrees(np.arcsin(np.clip(YR,-1,1))))%20)-0)<.35)).astype(np.float32)
RX=[(41,-88,12),(40,-76,14),(34,-82,14),(33,-86,6),(36,-79,6),(45,-93,4),(33,-113,3),(35,-120,2),(30,-95,4),(38,-95,3),(46,-119,1),(43,-77,8),(44,-80,14),(49,1,14),(47,3,16),(44.5,5,14),(48,6,8),(45,0,6),(53,-2,9),(51,4,6),(41,-2,7),(58,15,6),(61,22,5),(47,8,4),(48.5,18,15),(49,31,15),(44,26,4),(56,37,18),(54,47,6),(68,33,4),(57,61,3),(35,136,14),(33,131,8),(38,141,8),(36,129,26),(22.5,113,20),(26,119,14),(30,121,14),(36,120,8),(40,122,6),(20,73,8),(12,78,8),(26,79,6),(33,71,6),(24,53,4),(-23,-44,2),(-34,-59,3),(-34,18.5,2)]
DOT=[(a+rnd.gauss(0,1.3),o+rnd.gauss(0,1.7),rnd.random()) for a,o,n in RX for _ in range(n)]
def globe(cv,t,lon,app=1,bad=0,cy=790):
    cv.drawRect(R(0,0,W,H),P('#05070F')); 
    for x,y,r,ph in STARS[:220]: cv.drawCircle(x,y*2,r*.8,P('#cfe0ff',.5))
    glow(cv,540,cy,640,mix('#2a6fb0','#c22a1a',bad),.5)
    li=((LONB+lon+180)%360/360*2047).astype(int); L=LAND[LATI,li]; sh=np.clip(.35+.75*(ZZ*.75-xx/GR_*.35-yy/GR_*.3),.12,1.1)[...,None]
    oc=np.array([14,34,66],np.float32); la=np.array([58,100,104],np.float32); im=np.zeros((2*GR_,2*GR_,4),np.uint8); col=(oc*(1-L[...,None])+la*L[...,None])
    ln=np.abs(((LONB+lon)%20))<.45; col=col+(GRID[...,None]+ln[...,None])*14; col=np.clip(col*sh+(1-ZZ[...,None])**3*np.array([60,130,215])*.8,0,255); im[...,:3]=col*MK[...,None]; im[...,3]=(np.clip((1-np.sqrt(rr2))*GR_,0,1)*255); im[...,:3]=(im[...,:3]*(im[...,3:]/255.)).astype(np.uint8)
    cv.drawImage(skia.Image.fromarray(im.copy(order='C')),540-GR_,cy-GR_)
    k=0
    for a,o,q in DOT:
        la_,lo=math.radians(a),math.radians(o-lon); X=math.cos(la_)*math.sin(lo); Y_=math.sin(la_); Z=math.cos(la_)*math.cos(lo); y2=Y_*math.cos(TILT)-Z*math.sin(TILT); z2=Z*math.cos(TILT)+Y_*math.sin(TILT)
        if z2<.05 or q>app: continue
        x,y=540+X*GR_,cy-y2*GR_; r=q<bad*.55
        if r:
            u=(t*1.1+q*7)%1; cv.drawCircle(x,y,8+u*46,P('#FF3B24',(1-u)*.65,stroke=3)); cv.drawCircle(x,y,24,P('#FF3B24',.55,blur=10)); cv.drawCircle(x,y,7.5,P('#FFD0C4'))
        else: cv.drawCircle(x,y,13,P('#FFC629',.35,blur=5)); cv.drawCircle(x,y,5.2,P('#FFD75E'))
def gauge(cv,t,d):
    cv.drawRect(R(0,0,W,H),P(shader=rad((540,820),1000,['#2a1712','#0d0909','#050404']))); u=t/d; al=.5+.5*math.sin(t*16)
    glow(cv,540,820,760,'#ff2a10',.18+.25*al*u); cx,cy,r=540,830,340
    cv.drawCircle(cx,cy,r+46,P('#1b1e22')); cv.drawCircle(cx,cy,r+46,P('#4c535a',stroke=14)); cv.drawCircle(cx,cy,r+18,P('#EDE6D3'))
    for i in range(41):
        an=math.radians(150+i*6); m=i%10==0; q=r-(52 if m else 26); cv.drawLine(cx+math.cos(an)*r,cy+math.sin(an)*r,cx+math.cos(an)*q,cy+math.sin(an)*q,P('#C9281A' if i<8 else '#1f2226',stroke=12 if m else 5))
    text(cv,"E",cx-205,cy+130,'bc9',104,'#C9281A',al='c'); text(cv,"F",cx+205,cy+130,'bc9',104,'#1f2226',al='c'); text(cv,"DIESEL",cx,cy+215,'bc7',62,'#1f2226',al='c',track=6); text(cv,"BACKUP GENERATOR",cx,cy-130,'bc7',38,'#5d5a52',al='c',track=4)
    an=math.radians(lerp(290,152,eio(u*1.12))+1.5*math.sin(t*40)*(u>.8)); cv.save(); cv.translate(0,8); cv.drawLine(cx,cy,cx+math.cos(an)*280,cy+math.sin(an)*280,P('#000000',.3,blur=6,stroke=16)); cv.restore()
    cv.drawLine(cx-math.cos(an)*50,cy-math.sin(an)*50,cx+math.cos(an)*285,cy+math.sin(an)*285,P('#D8321F',stroke=15)); cv.drawCircle(cx,cy,34,P('#22262b')); cv.drawCircle(cx,cy,14,P('#6b737a'))
# ================= ROAD / CARS =================
def road(cv,t,run,stale):
    g=lambda c: mix(c,'#8b8378',.6*stale)
    cv.drawRect(R(0,0,W,800),P(shader=lin((0,0),(0,790),[g('#2B2A55'),g('#C4506A'),g('#FFAE5C')],[0,.62,1]))); glow(cv,540,760,460,g('#FFE3A0'),.95); cv.drawCircle(540,730,92,P(g('#FFF0C2')))
    for k,(c,am) in enumerate((('#7a4467',120),('#4b2f55',80))):
        q=skia.Path(); q.moveTo(0,800)
        for x in range(0,W+30,30): q.lineTo(x,785-am*(.5+.5*math.sin(x/(170-40*k)+k*2))*(.35+abs(x-540)/540))
        q.lineTo(W+30,800); q.close(); cv.drawPath(q,P(g(c)))
    cv.drawRect(R(0,785,W,1200),P(shader=lin((0,785),(0,1700),[g('#8a5a4a'),g('#3a2430')])))
    f=lambda z: 1/(z) # z depth
    cv.drawPath(poly([(528,785),(552,785),(1350,1920),(-270,1920)]),P(shader=lin((0,785),(0,1700),[g('#5a4a55'),g('#231d2a')])))
    for sx in(-1,1): cv.drawPath(poly([(540+sx*10.5,785),(540+sx*11.5,785),(540+sx*760,1920),(540+sx*715,1920)]),P('#F6E6C8',.8))
    off=(run*1.0)%1
    for i in range(14,-1,-1):
        z=.55+(i-off)*.9; z2=z+.4
        if z<.3: continue
        y1,y2=785+620/z,785+620/z2; w1,w2=15/z,15/z2; cv.drawPath(poly([(540-w1,y1),(540+w1,y1),(540+w2,y2),(540-w2,y2)]),P('#FFE9B0',.9))
    for i in range(9,-1,-1):
        z=.5+(i-(run*.5)%1)*1.6
        if z<.35: continue
        for sx in(-1,1):
            x=540+sx*640/z; y=785+470/z; h=560/z; cv.drawLine(x,y,x,y-h,P(g('#2a1a2a'),stroke=max(1.5,13/z))); cv.drawLine(x-46/z,y-h*.9,x+46/z,y-h*.9,P(g('#2a1a2a'),stroke=max(1,9/z)))
    j=(math.sin(t*31)*2.2+math.sin(t*17)*2)*(1-stale)+math.sin(t*46)*7*(stale>.35)*(stale<.95); x,y=540,1165+j
    cv.drawOval(R(x-215,1150,430,48),P('#000000',.5,blur=12)); cc=g('#2F7F86'); cd=mix(cc,'#000000',.3)
    for q in(-1,1): rr(cv,x+q*150-33,y-66,66,82,14,P('#15131a'))
    rr(cv,x-205,y-165,410,125,30,P(cc)); q=poly([(x-160,y-160),(x-122,y-268),(x+122,y-268),(x+160,y-160)]); cv.drawPath(q,P(cd)); cv.drawPath(q,P(cd,stroke=16))
    w=poly([(x-136,y-168),(x-107,y-254),(x+107,y-254),(x+136,y-168)]); cv.drawPath(w,P('#2b2233')); cv.save(); cv.clipPath(w,True); cv.drawOval(R(x-88,y-246,62,66),P(Y)); rr(cv,x-108,y-188,100,60,24,P(Y)); cv.drawPath(poly([(x+20,y-160),(x+70,y-260),(x+100,y-260),(x+50,y-160)]),P('#ffffff',.10)); cv.restore()
    for q in(-1,1): rr(cv,x+q*165-30,y-138,60,30,9,P('#FF4A36')); glow(cv,x+q*165,y-123,80,'#FF4A36',.45)
    rr(cv,x-55,y-112,110,40,6,P('#EDE6D3')); text(cv,"LAST 1",x,y-81,'bc9',34,'#1f2226',al='c')
    for i in range(12):
        u=(t*1.5+i/12)%1; a=(1-u)*(.12+.5*stale)*(stale<1); cv.drawCircle(x+130+40*u*math.sin(i*3),y-30+u*95,10+u*48,P(mix('#cfc6c0','#2a2626',stale),a,blur=9))
CARS=[(i,j,rnd.choice(['#8f4b41','#5d7680','#a39a88','#6b6f86','#8c7b5a','#79877a','#b8b2a6','#4c4a55']),rnd.uniform(-2,2),rnd.random()) for i in range(-13,14) for j in range(-17,18)]
def _lot():
    rec=skia.PictureRecorder(); cv=rec.beginRecording(R(-3000,-4500,6000,9000)); cv.drawRect(R(-3000,-4500,6000,9000),P('#4b4a47')); q=random.Random(5)
    for _ in range(900): cv.drawCircle(q.uniform(-2600,2600),q.uniform(-4000,4000),q.uniform(20,90),P('#5c7340',.16,blur=14))
    for i,j,c,a,b in CARS:
        if i==0 : continue
        cv.save(); cv.translate(i*165,j*245); cv.drawLine(-80,-112,-80,112,P('#d8d2c0',.35,stroke=4)); cv.rotate(a); rr(cv,-50,-92,112,196,30,P('#000000',.35,blur=9)); rr(cv,-56,-98,112,196,30,P(c)); rr(cv,-44,-48,88,104,18,P(mix(c,'#000000',.25))); rr(cv,-42,-54,84,34,12,P('#232a30')); rr(cv,-38,42,76,22,9,P('#232a30')); cv.drawRect(R(-40,-16,80,54),P(mix(c,'#ffffff',.12))); 
        for _ in range(12): cv.drawCircle(q.uniform(-50,50),q.uniform(-90,90),q.uniform(3,13),P('#cbbf9d',.22))
        if b<.45:
            for _ in range(12):
                x,y=q.choice((-60,60))+q.uniform(-9,9),q.uniform(-100,100); cv.drawLine(x,y,x+q.uniform(-16,16),y-q.uniform(10,30),P(q.choice(['#6f8f42','#88a850','#4f6f35']),stroke=5))
        cv.restore()
    return rec.finishRecordingAsPicture()
LOT=_lot()
def lot(cv,t,d):
    z=lerp(1.75,.50,eio(t/d)); cv.save(); cv.translate(540,800); cv.scale(z,z); cv.rotate(-9+4*t/d); cv.translate(0,170-t*70); cv.drawPicture(LOT)
    y=200-t*0-170+t*70; cv.translate(0,t*70-170+40-t*40); s=1+.25*(1/z-1)
    cv.scale(s,s); cv.drawOval(R(2,-8,44,66),P('#000000',.4,blur=8)); w=math.sin(t*9)
    for q in(-1,1): cv.drawOval(R(q*11-7,-22+q*w*12,14,26),P('#8A3B22'))
    cv.drawOval(R(-29,-15,58,32),P(YD)); cv.drawOval(R(-18,-18,36,38),P(Y)); cv.drawLine(0,-16,0,18,P(YD,stroke=2)); cv.restore()
# ================= SUPERMARKET =================
CC=['#D8432F','#E8A32B','#2F8F6B','#2E6E9E','#8C4A86','#D9D2BE','#C76B34','#5E9A3C']
def _shelf():
    rec=skia.PictureRecorder(); WW=3300; cv=rec.beginRecording(R(0,0,WW,1920)); q=random.Random(8); cv.drawRect(R(0,0,WW,1920),P('#24423f'))
    for s in range(4):
        y=545+s*195; cv.drawRect(R(0,y-168,WW,168),P('#132826')); x=14
        while x<WW-10:
            pet=x>2230; k=q.random()
            if pet and k<.4: w,h=112,146; c=q.choice(['#C76B34','#2E6E9E','#5E9A3C']); q2=poly([(x+6,y),(x,y-h+14),(x+12,y-h),(x+w-12,y-h),(x+w,y-h+14),(x+w-6,y)]); cv.drawPath(q2,P(c)); paw(cv,x+w/2,y-68,22,'#FFF3DC'); x+=w+7; continue
            n=q.randint(2,5); c=q.choice(CC); w=q.choice((50,58,66)); h=q.choice((74,92,120)); two=h<80
            for _ in range(n):
                for lv in range(2 if two else 1):
                    yb=y-lv*h; rr(cv,x,yb-h,w,h,7,P('#B9C0BE')); cv.drawRect(R(x,yb-h+9,w,h-18),P(c)); cv.drawRect(R(x,yb-h+h*.42,w,h*.24),P('#F5EBD4')); cv.drawRect(R(x+w*.68,yb-h+3,w*.32,h-6),P('#000000',.17)); cv.drawRect(R(x+6,yb-h+9,6,h-18),P('#ffffff',.22))
                    if pet: paw(cv,x+w*.45,yb-h*.46,h*.10,'#7a3b22')
                x+=w+4
            x+=8
        cv.drawRect(R(0,y,WW,27),P('#C9CFC4')); cv.drawRect(R(0,y+21,WW,6),P('#7d8a82')); [ (rr(cv,k,y+4,54,19,3,P('#FFE07A'))) for k in range(40,WW,240)]
    cv.drawRect(R(0,1157,WW,800),P(shader=lin((0,1157),(0,1700),['#5c7a72','#1d2f2d'])))
    for k in range(0,WW,150): cv.drawLine(k,1157,k-190,1700,P('#ffffff',.08,stroke=4))
    return rec.finishRecordingAsPicture()
def paw(cv,x,y,r,c):
    p=P(c); cv.drawOval(R(x-r*.8,y-r*.2,r*1.6,r*1.2),p); [cv.drawOval(R(x+a*r-r*.28,y+b*r-r*.38,r*.56,r*.76),p) for a,b in((-.95,-.35),(-.35,-.85),(.35,-.85),(.95,-.35))]
SHELF=_shelf()
def shop(cv,t,cam,walk,pet,px=430):
    cv.save(); cv.translate(-cam,0); cv.drawPicture(SHELF); cv.restore(); cv.drawRect(R(0,0,W,378),P(shader=lin((0,0),(0,378),['#0b1716','#1b3331'])))
    # trolley
    x,y=px+75,1240; cv.drawOval(R(x-10,y-8,230,22),P('#000000',.4,blur=6)); m=P('#D5DBD8',stroke=7)
    cv.drawPath(poly([(x-14,y-142),(x+18,y-138),(x+44,y-46),(x+196,y-46)],False),m); b=poly([(x+20,y-136),(x+218,y-122),(x+194,y-62),(x+42,y-62)]); cv.save(); cv.clipPath(poly([(x+10,y-240),(x+230,y-240),(x+194,y-62),(x+42,y-62)]))
    for k,(dx,h) in enumerate(((44,95),(92,120),(140,84),(176,104))): rr(cv,x+dx,y-62-h,44,h,6,P(CC[k*2%8])); cv.drawRect(R(x+dx,y-62-h*.6,44,h*.25),P('#F5EBD4'))
    cv.restore(); cv.drawPath(b,P('#D5DBD8',.18)); cv.drawPath(b,m); [cv.drawLine(x+20+k*33,y-134+k*2,x+42+k*26,y-62,P('#D5DBD8',.8,stroke=4)) for k in range(1,6)]
    for k in(62,178): cv.drawCircle(x+k,y-22,17,P('#1c2322')); cv.drawCircle(x+k,y-22,6,P('#8a9492'))
    person(cv,px,1240,345,'side',t,walk=walk,hold=True)
    # torch-lit darkness
    cv.drawRect(R(0,0,W,H),P('#000000',1,shader=rad((px+150,850),820,[ci('#FFE9B0',.10),ci('#0a1a18',.12),ci('#030a09',.86)],[0,.45,1])))
# ================= MIND =================
def room(cv,t,trip=0):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),['#141a33','#242c4d']))); cv.drawRect(R(0,1120,W,900),P(shader=lin((0,1120),(0,1700),['#1b1a2c','#08080f'])))
    rr(cv,590,420,330,390,8,P('#0b1024')); cv.drawRect(R(606,436,298,358),P(shader=lin((0,436),(0,794),['#2a3a78','#7d8fc4']))); cv.drawCircle(810,540,50,P('#F4F0D8')); glow(cv,810,540,170,'#F4F0D8',.5); cv.drawLine(755,436,755,794,P('#0b1024',stroke=12)); cv.drawLine(606,615,904,615,P('#0b1024',stroke=12))
    cv.drawPath(poly([(606,1130),(904,1130),(760,1460),(330,1460)]),P('#8fa2dd',.16,blur=8))
    if trip>0:
        for i,(x,h) in enumerate(((130,700),(300,560),(470,640),(985,690),(880,500))):
            a=cl(trip*1.6-i*.16); hh=h*(1+.04*math.sin(t*3+i)); s=hh/100; cv.save(); cv.translate(x+12*math.sin(t*2+i*2),1135); cv.scale(s*.9,s); pp=P('#05060d',.86*a,blur=1.2); rr(cv,-15,-78,30,80,12,pp); cv.drawOval(R(-9,-100,18,24),pp)
            for q in(-1,1): cv.drawCircle(q*3.6,-88,1.35,P('#FFE07A',a*(0 if (t*1.3+i*.37)%1<.08 else 1)))
            cv.restore()
        for k in range(16):
            r=((k/16+t*.13)%1)*1000; cv.save(); cv.translate(540,860); cv.rotate(k*22+t*25); cv.drawPath(poly([(math.cos(a*math.pi/3)*r,math.sin(a*math.pi/3)*r) for a in range(6)]),P(['#FF5AA0','#3FE0D0','#FFC629'][k%3],.36*trip*(1-r/1000),stroke=6)); cv.restore()
    # sitting figure
    x,y=430,1190; cv.save(); cv.translate(x,y); s=3.3; cv.scale(s,s); cv.drawOval(R(-40,-6,80,12),P('#000000',.45,blur=4)); d=.3; m=lambda c: mix(c,'#0b1020',d)
    q=skia.Path(); q.moveTo(-22,0); q.cubicTo(-27,-30,-20,-50,0,-51); q.cubicTo(20,-50,27,-30,22,0); q.close(); cv.drawPath(q,P(m(Y)))
    for k in(-1,1): cv.drawPath(poly([(k*17,-2),(k*12,-31),(k*4,-2)],False),P(m(NV),stroke=11)); rr(cv,k*11-8,-6,16,8,3,P(m('#8A3B22')))
    cv.drawLine(-20,-34,14,-20,P(m(YD),stroke=8)); cv.drawLine(20,-34,-14,-20,P(m(YD),stroke=8)); hy=-60+.8*math.sin(t*2); cv.drawOval(R(-14,hy-17,28,31),P(m(Y))); cv.drawOval(R(-10,hy-11,20,22),P(m('#5a2f1e'))); cv.drawOval(R(-9,hy-8,18,19),P(m(SK)))
    lk=2.2*math.sin(t*(1+6*trip))*(.3+trip)
    for k in(-1,1): cv.drawCircle(k*4,hy+1,2.7 if trip>.2 else 1.5,P('#ffffff' if trip>.2 else '#20140f')); trip>.2 and cv.drawCircle(k*4+lk*.5,hy+1,1.2,P('#20140f'))
    cv.restore()
def chamber(cv,t):
    cv.drawRect(R(0,0,W,H),P('#0d0c0b')); a=.94+.06*math.sin(t*31)
    cv.drawPath(poly([(90,400),(990,400),(870,520),(210,520)]),P('#6e6a5c')); cv.drawPath(poly([(90,400),(210,520),(210,980),(90,1180)]),P('#4d4a40')); cv.drawPath(poly([(990,400),(870,520),(870,980),(990,1180)]),P('#403d35')); cv.drawPath(poly([(90,1180),(210,980),(870,980),(990,1180)]),P('#35322b'))
    cv.drawRect(R(210,520,660,460),P(shader=rad((540,560),620,['#C9C2A6','#8d876f','#575343'])))
    for i in range(6):
        for j in range(4): rr(cv,218+i*109,528+j*113,103,107,16,P('#ffffff',.06)); rr(cv,218+i*109,528+j*113,103,107,16,P('#000000',.13,stroke=3))
    glow(cv,540,545,430,'#FFF4CF',.75*a); rr(cv,470,506,140,26,8,P('#FFFBE8'))
    cv.drawRect(R(235,900,610,58),P('#D9D3BE')); cv.drawRect(R(235,950,610,24),P('#7f7a68')); [cv.drawRect(R(x,970,18,110),P('#2a2822')) for x in(255,805)]; rr(cv,258,862,130,52,22,P('#F1ECDB'))
    br=3*math.sin(t*2.2); rr(cv,370,842-br,330,68+br,32,P(Y)); rr(cv,640,858,180,44,20,P(NV)); rr(cv,800,838,36,66,10,P('#8A3B22')); cv.drawCircle(345,862,44,P(SK)); cv.drawArc(R(301,818,88,88),150,170,True,P('#5a2f1e'))
    cv.save(); cv.translate(345,862); rr(cv,-22,-46,66,30,10,P('#EDEFEA')); rr(cv,-16,-40,54,18,7,P('#b9c4c4')); cv.restore()
    for hx_ in(470,575): rr(cv,hx_,880+math.sin(t*3+hx_)*3,84,34,15,P('#F4F1E6')); cv.drawLine(hx_+8,884,hx_+8,910,P('#bdb7a3',stroke=4))
    text(cv,"SENSORY ISOLATION STUDY",540,1165,'bc7',40,'#CFC7AC',.85,'c',track=4)
def face(cv,t,d):
    z=1+.35*eio(t/d); cv.drawRect(R(0,0,W,H),P(shader=rad((540,800),900,['#7a1f1a','#2a0b10','#080308']))); cv.save(); cv.translate(540,820); cv.scale(z,z); cv.translate(0,0)
    q=skia.Path(); q.moveTo(-560,1250); q.cubicTo(-520,420,-300,330,0,330); q.cubicTo(300,330,520,420,560,1250); q.close(); cv.drawPath(q,P(YD))
    hd=skia.Path(); hd.addOval(R(-300,-420,600,740)); cv.drawPath(hd,P(Y)); cv.save(); cv.clipPath(hd,True); cv.drawOval(R(95,-520,420,940),P(YD,.5,blur=6)); cv.restore(); cv.drawOval(R(-226,-300,452,560),P('#3f2015')); cv.drawOval(R(-198,-230,396,470),P(shader=lin((-190,0),(190,0),[SK,'#C97F58']))); 
    cv.drawPath(poly([(-200,-150),(-90,-250),(40,-190),(120,-255),(200,-140),(190,-240),(0,-310),(-190,-250)]),P('#3f2015'))
    bl=(t%1.7)<.09
    for s in(-1,1):
        x=s*86
        if bl: cv.drawLine(x-46,-10,x+46,-10,P('#7a4a33',stroke=9)); continue
        cv.drawOval(R(x-52,-48,104,84),P('#FFF8EC')); j=3*math.sin(t*37+s); cv.drawCircle(x+j,-6,29,P('#3b6b70')); cv.drawCircle(x+j,-6,12+4*math.sin(t*5),P('#080808')); cv.drawCircle(x+j+9,-16,6,P('#ffffff')); cv.drawArc(R(x-56,-52,112,90),195,150,False,P('#7a4a33',stroke=9)); cv.drawArc(R(x-48,30,96,34),20,140,False,P('#9c5f48',.8,stroke=6)); cv.drawLine(x-50,-88+s*8,x+50,-88-s*8,P('#3f2015',stroke=15))
    cv.drawLine(-6,50,8,82,P('#B06A47',stroke=8)); cv.drawPath(poly([(-52,142),(-20,136),(14,142),(48,137)],False),P('#7a3a2c',stroke=10)); cv.drawOval(R(120,-205,16,26),P('#BFE6F2',.8)); cv.restore()
def door(cv,t,kn,shadow):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1200),['#0c0d18','#171a2c']))); cv.drawRect(R(0,1240,W,800),P('#0a0a12'))
    sh=0
    for k in kn: 
        u=t-k
        if 0<=u<.22: sh=math.sin(u*90)*9*(1-u/.22)
    z=1+.05*t; cv.save(); cv.translate(540,980); cv.scale(z,z); cv.translate(-540,-900); L='#FFD98A'
    cv.drawPath(poly([(330,1160),(750,1160),(980,1640),(100,1640)]),P(L,.42,blur=22)); cv.drawRect(R(322,1140,436,24),P(L)); glow(cv,540,1152,330,L,.55)
    if shadow>0:
        for s in(-1,1): cv.drawRect(R(540+s*68-37,1138,74,28),P('#0a0a12',shadow)); cv.drawPath(poly([(540+s*68-36,1164),(540+s*68+36,1164),(540+s*125+75,1640),(540+s*125-75,1640)]),P('#0a0a12',.75*shadow,blur=12))
    cv.translate(sh,0); cv.drawRect(R(296,386,488,756),P('#20140f')); rr(cv,322,410,436,730,6,P(shader=lin((322,0),(758,0),['#5a3526','#7a4a33','#4a2a1e'])))
    for y,h in((450,280),(770,310)):
        for x in(362,556): rr(cv,x,y,162,h,8,P('#3a2118')); rr(cv,x+9,y+9,144,h-18,6,P('#5f3a2a'))
    cv.drawCircle(706,765,25,P('#C99A3C')); cv.drawCircle(699,757,8,P('#FFE6A0')); cv.drawCircle(540,560,11,P('#120b08')); cv.drawCircle(540,560,11,P('#C99A3C',stroke=5)); text(cv,"12",540,525,'bc9',50,'#C99A3C',al='c')
    cv.restore()
# ================= TIMELINE =================
KN=[T["G1"][1]+.28,T["G1"][1]+.62,T["G1"][1]+.96]
b1,c1,c2,c3,c4,d1,d3,e1,f1,f2,f3,f4,g1=[s0(k)-.06 for k in("B1","C1","C2","C3","C4","D1","D3","E1","F1","F2","F3","F4","G1")]
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK)
    if t<c1:
        a1=s0("A1")-.2; n=eio(pr(t,a1,a1+1.5)); pw=1.05-1.1*eio(pr(t,a1+1.5,T["A1"][1]+.25)) if t>a1+1.5 else 1.05; st=eio(pr(t,s0("A2")+.1,s0("A2")+1.7)); cam=1705*eio(pr(t,T["A2"][1]+.15,s0("B1")+.75)); px=eio(pr(t,0,4.6))*1.0-.35*eio(pr(t,4.6,9))+.5*pr(t,9,13)
        cv.save(); cv.translate(0,-cam)
        if cam<1704: city(cv,t,n,pw,st,crowd=t<2.4,px=px,look=0 if t<3.2 else 3*math.sin((t-3.2)*2.6)*(t<4.7))
        if cam>0: cv.save(); cv.translate(0,205); under(cv,t,eio(pr(t,s0("B2")+.2,c1+.1))*.93 if t>s0("B2") else 0); cv.restore()
        cv.restore()
        if t<4.55:
            k=eo(pr(t,.42,1.75)); v=max(1,int(8_300_000_000*(1-k)**3)) if k<.995 else 1; a=1-pr(t,4.3,4.55); q=back(pr(t,1.75,2.0)) if v==1 else 0
            text(cv,"PEOPLE ON EARTH",540,215,'bc7',52,'#0d2530',.9*a,'c',track=7); sz=168 if v>1 else 190+110*q; text(cv,fmt(v),540,215+150+(88*q),'bc9',sz,'#FFFFFF',a,'c',sh=16)
        elif t<T["A2"][1]+.2: hud(cv,"AFTER EVERYONE","NIGHT 1",t,at=a1+.5)
        elif t>s0("B1")+.2:
            hud(cv,"AFTER EVERYONE","DAY 2",t,at=s0("B1")+.3); k=pr(t,s0("B2")+.7,s0("B2")+2.4)
            if k>0: text(cv,fmt(13_000_000*eo(k)),1000,1100-0,'bc9',120,'#C9FFFA',1,'r',sh=16); text(cv,"GALLONS A DAY",1000,1155,'bc7',46,'#C9FFFA',.95,'r',track=4,sh=8)
    elif t<c2: z=1+.05*(t-c1); cv.save(); cv.translate(540,900); cv.scale(z,z); cv.translate(-540,-900); plant(cv,t-c1); cv.restore(); hud(cv,"AFTER EVERYONE","DAY 7",t,at=c1)
    elif t<c3:
        u=t-c2; globe(cv,t,lerp(-95,25,eio(u/(c3-c2))),app=eo(pr(u,.1,1.6))); hud(cv,"REACTORS ON BACKUP POWER",f"{min(400,int(404*eo(pr(u,.1,1.6))))}+",t,'#FFD75E',c2)
    elif t<c4: gauge(cv,t-c3,c4-c3); hud(cv,"AFTER EVERYONE","DAY 7",t,at=c3)
    elif t<d1: u=t-c4; globe(cv,t,lerp(25,128,eio(u/(d1-c4))),1,eio(pr(u,.05,2.2))); hud(cv,"COOLING","LOST",t,'#FF5A3D',c4)
    elif t<d3:
        d2=s0("D2"); st=eio(pr(t,d2+1.0,d3)); u=t-d1; run=u*5.2-(0 if t<d2+1 else 5.2*(t-d2-1)**2/(2*(d3-d2-1))); road(cv,t,run,st); m=1+int(5.99*pr(t,d2,d2+1.7)); hud(cv,"AFTER EVERYONE",f"MONTH {m}" if t>d2 else "DAY 8",t,at=d1)
    elif t<e1: lot(cv,t-d3,e1-d3); cv.drawRect(R(0,0,W,620),P(shader=lin((0,0),(0,620),[ci('#000000',.78),ci('#000000',.62),ci('#000000',0)],[0,.45,1]))); hud(cv,"AFTER EVERYONE","MONTH 7",t,at=d3)
    elif t<f1:
        u=t-e1; e2,e3=s0("E2"),s0("E3"); cam=250+260*min(u,e2-e1+3.6)+ (1100*eio(pr(t,e3-.45,e3+.65))); cam=min(cam,2190); stop=pr(t,e3+.4,e3+.8); shop(cv,t,cam,1-stop,0)
        k=pr(t,e2+2.4,T["E2"][1]); y=55*eo(k) if t<e3 else 55+8*eo(pr(t,e3+.05,e3+.6)); pop=back(pr(t,e3+.05,e3+.35)) if t>e3 else 1
        hud(cv,"FOOD FOR ONE PERSON",f"{int(y)} YEARS" if y>=1 else "? YEARS",t,Y if t>e3 else '#FFFFFF',e1)
    elif t<f2:
        u=t-f1; room(cv,t); k=eio(pr(u,.1,.95)); yv=int(55*(1-k)); hud(cv,"AFTER EVERYONE",f"YEAR {yv}" if yv>0 else "DAY 5",t,at=f1-.5)
        if k<1:
            for i in range(9): y=(i*233+t*2600)%H; cv.drawRect(R(0,y,W,14+i*3),P('#ffffff',.10))
            text(cv,"<<",1000,300,'bc9',130,'#ffffff',.9 if int(t*10)%2 else .4,'r')
    elif t<f3: z=1+.09*eio((t-f2)/(f3-f2)); cv.save(); cv.translate(540,820); cv.scale(z,z); cv.translate(-540,-820); chamber(cv,t); cv.restore(); hud(cv,"McGILL UNIVERSITY","1950s",t,'#F1E7C8',f2)
    elif t<f4: room(cv,t,eio(pr(t,f3,f3+1.3))); hud(cv,"AFTER EVERYONE","DAY 6",t,at=f3)
    elif t<g1: face(cv,t-f4,g1-f4)
    elif t<KN[2]+.75: door(cv,t-g1,[k-g1 for k in KN],eio(pr(t,KN[0]-.5,KN[0]-.1))); hud(cv,"AFTER EVERYONE","DAY 12",t,at=g1)
    else: return
    finish(cv,f); draw_caps(cv,t,C,None)
def frame(f):
    t=f/FPS; a=np.zeros((H,W,4),np.uint8); cv=skia.Surface(a).getCanvas(); draw(cv,t,f)
    if f3+.4<t<f4:
        k=eio(pr(t,f3+.4,f3+1.6)); ys=np.arange(H); sh=(np.sin(ys/75+t*4)*15*k+np.sin(ys/23-t*7)*4*k).astype(int); b=a[:1180].copy(); ix=(np.arange(W)[None,:]+sh[:1180,None])%W; r=np.arange(1180)[:,None]; o=int(9*k)
        a[:1180,:,0]=b[r,(ix+o)%W,0]; a[:1180,:,1]=b[r,ix,1]; a[:1180,:,2]=b[r,(ix-o)%W,2]
    return a
N=int(END*FPS)
if __name__=="__main__":
    import subprocess
    if sys.argv[1]=="still":
        ts=[float(x) for x in sys.argv[2:]]; ims=[skia.Image.fromarray(frame(int(x*FPS))) for x in ts]; c=6; rows=-(-len(ims)//c); s=skia.Surface(c*360,rows*640); cv=s.getCanvas()
        for i,m in enumerate(ims): cv.drawImageRect(m,R(i%c*360,i//c*640,360,640),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        s.makeImageSnapshot().save("build/sheet.png",skia.kPNG); print(END,N)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","9M","-bufsize","18M","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
