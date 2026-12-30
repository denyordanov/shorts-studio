import sys; sys.path[:0]=["."]
from common import *
EP="006_ant_size"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.9
rn=random.Random(12); BK=[(rn.random(),rn.random(),rn.random(),rn.random()*6) for _ in range(40)]
RED='#F0503A'; AQ='#7FD8F5'; COL=['#FFC629','#EF6A4C','#5AB0D8','#7CC46A','#C48AE0','#F39AB8','#F2EFE6']
def bokeh(cv,t,cols,a=.35,y1=1300):
    for i,(x,y,s,ph) in enumerate(BK): cv.drawCircle(x*W+20*math.sin(t*.4+ph),y*y1+14*math.cos(t*.5+ph),30+90*s,P(cols[i%len(cols)],a*(.4+.6*s),blur=7))
def kid(cv,x,y,s,c,arms=0):
    """tiny simple friend, s = height"""
    k=s/100; cv.save(); cv.translate(x,y); cv.scale(k,k); [rr(cv,q*9-6,-30,12,30,4,P('#26364A')) for q in(-1,1)]; q=skia.Path(); q.moveTo(-14,-72); q.lineTo(14,-72); q.lineTo(24,-24); q.lineTo(-24,-24); q.close(); cv.drawPath(q,P(c)); [cv.drawLine(j*15,-66,j*28,-86 if arms else -44,P(mix(c,'#000000',.12),stroke=9)) for j in(-1,1)]; cv.drawCircle(0,-84,15,P(c)); cv.drawCircle(0,-82,10.5,P(SK)); [cv.drawCircle(j*4,-82,1.6,P('#20140f')) for j in(-1,1)]; cv.restore()
def s_wake(cv,t):
    z=eio(pr(t,.45,1.35)); k=math.exp(lerp(math.log(9.5),0,z)); cv.save(); cv.translate(540,lerp(880,838,z)); cv.scale(k,k); cv.translate(-470,-838)
    cv.drawRect(R(-300,-300,W+700,1500),P(shader=lin((0,0),(0,900),['#F6B86B','#F4DDB0']))); [cv.drawRect(R(x,-300,54,1500),P('#ffffff',.10)) for x in range(-200,1500,140)]; rr(cv,-200,330,1500,620,60,P('#8A4E30')); rr(cv,-160,370,1420,560,40,P('#A5613C'))
    q=skia.Path(); q.moveTo(-60,1010); q.cubicTo(-60,760,120,800,300,836); q.cubicTo(480,848,760,836,940,790); q.cubicTo(1120,760,1140,900,1120,1020); q.close(); cv.drawPath(q,P(shader=lin((0,780),(0,1050),['#FFFFFF','#CFD9EC']))); cv.drawPath(q,P('#A9B8D4',stroke=4)); cv.drawRect(R(-300,990,1800,1300),P(shader=lin((0,990),(0,1700),['#4E86C2','#2B4F86']))); [cv.drawLine(-300,1060+i*120,1500,1050+i*120+20*math.sin(i),P('#ffffff',.12,stroke=5)) for i in range(8)]
    # alarm clock, huge next to you
    cv.save(); cv.translate(800,640); cv.rotate(3*math.sin(t*50)*(t>.9)); [cv.drawCircle(s*92,-150,58,P('#D8452F')) for s in(-1,1)]; [cv.drawLine(s*70,130,s*110,190,P('#7a2418',stroke=20)) for s in(-1,1)]; cv.drawCircle(0,0,170,P('#D8452F')); cv.drawCircle(0,0,138,P('#FFF8E6')); [cv.drawLine(math.sin(i*math.pi/6)*118,-math.cos(i*math.pi/6)*118,math.sin(i*math.pi/6)*(100 if i%3 else 88),-math.cos(i*math.pi/6)*(100 if i%3 else 88),P('#2a1a16',stroke=8)) for i in range(12)]; cv.drawLine(0,0,-46,42,P('#2a1a16',stroke=13)); cv.drawLine(0,0,0,-96,P('#2a1a16',stroke=9)); cv.drawCircle(0,0,12,P('#D8452F')); cv.restore()
    person(cv,470,846,46 if z<1 else 46,'front',t,look=math.sin(t*5)); cv.restore()
    if z>.9: p=back(pr(t,1.25,1.45)); cv.save(); cv.translate(420,560); cv.scale(p,p); text(cv,"YOU",0,0,'bc9',140,'#FFFFFF',1,'c',sh=16); cv.drawLine(20,34,100,190,P('#FFFFFF',stroke=11)); cv.drawPath(poly([(60,170),(102,196),(112,146)],False),P('#FFFFFF',stroke=11)); cv.restore()
def city(cv,scroll,t):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1500),['#46B4E8','#C9EEF8','#FFE9C2'])))
    for i,(x,y,k) in enumerate(((160,330,1.1),(840,650,.9),(470,980,.7))): [cv.drawCircle(x+dx*k+t*8,(y-scroll*.12+dy*k)%1500,r*k,P('#FFFFFF',.9)) for dx,dy,r in((-70,8,46),(0,-14,66),(72,6,50))]
    for i in range(9): h=[420,620,350,760,500,680,390,560,460][i]; cv.drawRect(R(i*130-40,1500-h*.8+(1-pr(scroll,0,3000))*340,118,2000),P('#8FC4DC',.75))
def s_fall(cv,t):
    u=t-g("H2"); land=g("H3")+3.35-g("H2"); j=pr(u,.0,.55); sc=2600*pr(u,.5,land); city(cv,sc,t); yb=1160+eio(pr(u,land-1.3,land))*0
    # tower face on the left
    cv.drawRect(R(-20,0,300,H),P(shader=lin((0,0),(280,0),['#2E4A66','#4A6F92']))); [rr(cv,20+(i%3)*86,((i//3)*150-sc)%2250-150,62,96,6,P('#FFE39A' if (i*7)%5 else '#22384F')) for i in range(45)]; cv.drawRect(R(272,0,14,H),P('#1D3145'))
    if u<.55: cv.drawRect(R(-20,0,W+20,700),P('#46B4E8')) if 0 else None
    gy=lerp(2300,1160,eo(pr(u,land-.9,land))); cv.drawRect(R(0,gy,W,H),P('#6E7681')); cv.drawRect(R(0,gy,W,26),P('#A7AFB8')); [cv.drawRect(R(x,gy+190,150,20),P('#E9E4D2')) for x in range(-40,W,260)]
    if u<land:
        k=pr(u,0,land); sw=math.sin(u*2.7); x=640+230*sw; y=lerp(380,820,eio(pr(u,0,1.2))) if u<land-.9 else lerp(820,1030,pr(u,land-.9,land)); faller(cv,x,y,330,t*.35,rot=-26*math.cos(u*2.7),mood='scared' if u<1.4 else 'calm',calm=.85)
        if u>1.7: # a feather drifting along
            fx=690-250*sw; fy=520+60*math.sin(u*2); a=pr(u,1.7,2.1); cv.save(); cv.translate(fx,fy); cv.rotate(62*math.cos(u*2.7)); q=skia.Path(); q.moveTo(-120,0); q.cubicTo(-60,-54,70,-50,130,-6); q.cubicTo(70,36,-50,44,-120,0); cv.drawPath(q,P('#FFFFFF',a)); cv.drawLine(-160,2,120,-4,P('#9FB6C8',a,stroke=6)); [cv.drawLine(-70+i*34,0,-46+i*34,-30,P('#C9D8E4',a,stroke=4)) for i in range(5)]; cv.restore()
    else:
        w=u-land; person(cv,640+w*330,1164,300,'side',t,walk=1); [cv.drawCircle(640+s*(40+w*160*q),1160-10*q*(1-w),12*(1-w*1.6)*q,P('#ffffff',.6)) for s in(-1,1) for q in(.5,.8,1.1) if w<.6]
    p=back(pr(u,.35,.6)); hud(cv,"FALL DAMAGE","0",t,'#14304A',at=g("H2")+.2,x=340)
def s_strong(cv,t):
    u=t-g("A1"); cv.drawRect(R(0,0,W,H),P(shader=rad((540,900),1300,['#FFE07A','#F79A3C','#B4452E']))); [cv.drawPath(poly([(540,1000),(540+2000*math.cos(a+t*.12),1000+2000*math.sin(a+t*.12)),(540+2000*math.cos(a+.16+t*.12),1000+2000*math.sin(a+.16+t*.12))]),P('#FFFFFF',.13)) for a in[i*math.pi/10 for i in range(20)]]
    cv.drawRect(R(0,1180,W,900),P(shader=lin((0,1180),(0,1700),['#8E3B28','#4A1C18']))); tot=100; n=0; cnt=int(1+99*eio(pr(u,.9,3.9))); wob=2.0*math.sin(t*5)*pr(u,2,4); cv.save(); cv.translate(540,1170); cv.rotate(wob*.45); cv.translate(-540,-1170); by=868; rr(cv,130,by,820,24,8,P('#5A2E1C'))
    rows=[16,15,14,13,12,10,8,6,4,2]; 
    for r,m in enumerate(rows):
        for i in range(m):
            n+=1
            if n>cnt: break
            a=.9+3.0*(n/tot)**.8; d=pr(t-g("A1"),a-.16,a); kid(cv,540+(i-(m-1)/2)*50,by-r*48-(1-d)*0,74,COL[(n*5+r)%7],arms=(n*3+int(t*6))%4==0)
    cv.restore(); sq=1-.05*abs(math.sin(t*9))*pr(u,2,4); cv.save(); cv.translate(540,1185); cv.scale(1,sq); faller(cv,540-540,-128,300,t*.0,mood='calm' if u<3.6 else 'wow',calm=.0,hide=0) if 0 else None; person(cv,0,0,250,'front',t,look=math.sin(t*2)*.6); [cv.drawLine(s*44,-164,s*104,-300,P(Y if s<0 else YD,stroke=24)) or cv.drawCircle(s*106,-306,17,P(SK)) for s in(-1,1)]; cv.restore()
    [cv.drawPath(poly([(540+s*(150+i*34),1050-i*22),(540+s*(172+i*34),1026-i*22)],False),P('#FFFFFF',.9*abs(math.sin(t*7+i)),stroke=8)) for s in(-1,1) for i in(0,1)]
    hud(cv,"FRIENDS LIFTED",str(cnt),t,at=g("A1"))
def meadow(cv,t,dark=.0,y=1160):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1300),[mix('#9CC8D6','#4C5F70',dark),mix('#DCEBC6','#8A9C93',dark)]))); bokeh(cv,t,['#8CC46A','#CFE79A','#6FA85A'],.30); 
    for i in range(15):
        q=random.Random(i*5+2); x=q.uniform(-80,W+80); w=q.uniform(26,60); h=q.uniform(900,1700); b=q.uniform(-160,160)+16*math.sin(t*1.1+i); c=mix(mix('#3F8A3E','#7CC05A',q.random()),'#22382E',dark*.8); p=skia.Path(); p.moveTo(x-w,H); p.quadTo(x-w*.4+b*.3,H-h*.6,x+b,H-h); p.quadTo(x+w*.7+b*.3,H-h*.6,x+w,H); p.close(); cv.drawPath(p,P(c,.9,blur=4 if i%3 else 0))
    p=skia.Path(); p.moveTo(0,H); [p.lineTo(x,y+18*math.sin(x/120)+9*math.sin(x/47)) for x in range(0,W+20,20)]; p.lineTo(W,H); p.close(); cv.drawPath(p,P(shader=lin((0,y),(0,H),[mix('#7A5A3C','#3f342c',dark),'#2A1C14']))); [cv.drawOval(R((i*173)%W-20,y+60+(i*97)%560,50+i%4*22,30+i%3*10),P('#A07A54',.5)) for i in range(16)]
def drop(cv,x,y,r,st=1.0,a=.55):
    q=skia.Path(); q.addOval(R(x-r/st**.5,y-r*st,2*r/st**.5,2*r*st)); cv.drawPath(q,P('#BFEFFF',a,shader=rad((x-r*.2,y-r*.3),r*1.5,[ci('#E6FAFF',a*.6),ci('#7FD0F0',a),ci('#2F8FC8',min(1,a+.25))]))); cv.drawPath(q,P('#FFFFFF',.9,stroke=7)); cv.drawOval(R(x-r*.6,y-r*.72*st,r*.46,r*.26),P('#FFFFFF',.9)); cv.drawArc(R(x-r*.8,y-r*.8*st,r*1.6,r*1.6*st),20,70,False,P('#FFFFFF',.7,stroke=9))
HIT=g("B2")+.15
def s_rain(cv,t):
    u=t-g("B1"); meadow(cv,t,eio(pr(u,0,.6))); 
    for i in range(7): q=random.Random(i); p=((t*1.1+q.random())%1); x=q.uniform(0,W); y=p*2300-300; r=q.uniform(26,58); cv.save(); drop(cv,x,y,r,1.35,.35); cv.restore()
    p=pr(t,g("B1")+1.0,HIT); y=lerp(-420,760,p**1.6); sh=pr(u,.4,1.7); cv.drawOval(R(540-260*sh,1140,520*sh,70),P('#000000',.4,blur=16)); person(cv,540,1168,300,'front' if u>.5 else 'side',t); drop(cv,540,y,290,1.18); 
def s_drop(cv,t):
    u=t-HIT; meadow(cv,t,1); w=math.exp(-u*3)*math.sin(u*22); drop(cv,540,850,330*(1+.10*w),.94-.12*w); cv.save(); cv.translate(540,860); faller(cv,40*math.sin(t*2.1),24*math.sin(t*3.1),340,t*1.0,rot=16*math.sin(t*2.6),mood='scared',calm=.25); cv.restore(); drop(cv,540,850,330*(1+.10*w),.94-.12*w,.22)
    for i in range(7): q=random.Random(i); p=(t*q.uniform(.5,.9)+q.random())%1; cv.drawCircle(540+q.uniform(-150,150),1040-p*380,8+q.random()*10,P('#ffffff',.8*(1-p),stroke=4))
    a=pr(u,.25,.5); hud(cv,"ONE DROP","4 mg",t,AQ,at=HIT+.2); text(cv,"YOU",1000,172,'bc7',44,'#ffffff',.8*a,'r',track=5,sh=8); text(cv,"2 mg",1000,300,'bc9',136,Y,a,'r',sh=14)
    if u>2.5:
        for s in(-1,1): k=back(pr(u,2.5,2.8)); cv.save(); cv.translate(540+s*lerp(560,400,k),880); cv.scale(s,1); cv.drawPath(poly([(30,-70),(-30,-40),(-46,0),(-30,40),(30,70)],False),P('#FFFFFF',.9,stroke=20)); cv.restore()
def s_cliff(cv,t):
    u=t-g("B3"); k=eio(pr(u,1.7,2.25)); ln=16+4*math.sin(t*3)
    # top: puddle
    cv.save(); cv.clipRect(R(0,0,W,lerp(H,800,k))); cv.translate(0,lerp(0,-430,k)); meadow(cv,t,.35,1150); q=skia.Path(); q.moveTo(470,1172); q.cubicTo(560,1128,640,1126,1200,1126); q.lineTo(1200,1760); q.cubicTo(900,1720,640,1560,560,1330); q.cubicTo(530,1250,500,1210,470,1172); q.close(); cv.drawPath(q,P(shader=lin((0,1120),(0,1700),['#BFF0FF','#2F8FC8']))); cv.drawPath(poly([(470,1172),(560,1138),(660,1128),(1200,1126)],False),P('#FFFFFF',.95,stroke=9)); [cv.drawArc(R(660+i*110-60*(1+(t*.8)%1),1150,150,26),0,360,False,P('#ffffff',.5,stroke=4)) for i in range(3)]
    cv.save(); cv.translate(440,1172); cv.rotate(ln); person(cv,0,0,430,'side',t,hold=True); cv.restore(); cv.restore()
    if k>0:
        cv.save(); y0=lerp(H,800,k); cv.clipRect(R(0,y0,W,H)); cv.translate(0,y0-800); cv.drawRect(R(0,800,W,1200),P(shader=lin((0,800),(0,1900),['#F58A5A','#F7C98A','#7A5A8A']))); [cv.drawPath(poly([(x,1920),(x+120,1500+i*40),(x+260,1920)]),P('#8A5A7E',.7)) for i,x in enumerate((420,620,840))]; cv.drawPath(poly([(0,1210),(440,1210),(470,1232),(420,1400),(450,1560),(380,1920),(0,1920)]),P('#5A3440')); cv.drawPath(poly([(0,1210),(440,1210),(470,1232),(0,1240)]),P('#9A6458')); cv.save(); cv.translate(410,1212); cv.rotate(ln); person(cv,0,0,300,'side',t,hold=True); cv.restore(); cv.restore(); cv.drawRect(R(0,y0-8,W,16),P('#FFFFFF'))
        p=back(pr(u,2.3,2.6)); cv.save(); cv.translate(800,800); cv.scale(p,p); cv.rotate(-5); rr(cv,-200,-70,400,140,26,P(RED)); text(cv,"SAME RISK",0,36,'bc9',100,'#FFFFFF',1,'c'); cv.restore()
    if k<.5: hud(cv,"THIRSTY?","CAREFUL",t,at=g("B3"))
def s_cold(cv,t):
    u=t-g("C1"); eat=pr(u,2.6,3.0)
    if u<2.7:
        cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#120A3A','#2A1470','#0B0628']))); [cv.drawLine(0,y,W,y,P('#7A5CFF',.07,stroke=3)) for y in range(0,H,22)]; k=pr(u,.2,2.6); x,y=540,1170; s=6.4
        for i in range(26): q=random.Random(i); p=(t*q.uniform(.5,1.1)+q.random())%1; X=x+q.uniform(-170,170)+30*math.sin(t*3+i); cv.drawCircle(X,y-120-p*760-q.random()*350,lerp(56,14,p),P(mix('#FFD23C','#FF2E6A',p),.42*(1-p),blur=16))
        j=5*math.sin(t*64)*pr(u,.6,1.2); cv.save(); cv.translate(j,0); glow(cv,x,800,520,'#FF5A3C',.55*(1-.6*k)); cv.saveLayer(); person(cv,x,y,600,'front',t); cv.drawRect(R(0,0,W,H),P('#4A6CFF',.62*k,blend=skia.BlendMode.kSrcATop)); cv.restore(); cv.drawRect(R(x-250,y-640,500,680),P('#000000',1,blend=skia.BlendMode.kColor,shader=lin((0,y-600),(0,y),[mix('#FFF07A','#8A4CFF',k),mix('#FF7A2E','#4A2CFF',k),mix('#FF2E6A','#2A1CC0',k)]))) if 0 else None; cv.restore()
        hud(cv,"YOUR HEAT","GONE" if u>2 else "LEAKING",t,'#FFB04A' if u<2 else AQ,at=g("C1")); rr(cv,1000-34,430,34,560,17,P('#ffffff',.2)); h=560*(1-.86*k); rr(cv,966,990-h,34,h,17,P(mix('#FF5A3C','#6A7CFF',k)))
    else:
        v=u-2.7; cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1300),['#F9D9A8','#F2A66A']))); bokeh(cv,t,['#FFFFFF','#FFE3B0','#F08A5A'],.35); cv.drawRect(R(0,1150,W,900),P(shader=lin((0,1150),(0,1700),['#B8733F','#6A3A20']))); [cv.drawLine(0,1210+i*90,W,1200+i*90+12*math.sin(i*2),P('#8A5028',.6,stroke=6)) for i in range(8)]
        b=eio(pr(v,.3,2.6)); q=skia.Path(); cx,cy,rad_=680,930,255; pts=[]
        for i in range(48): a=i/48*2*math.pi; r=rad_*(1+.05*math.sin(i*2.3)+.035*math.sin(i*5.1)); pts.append((cx+math.cos(a)*r*1.05,cy+math.sin(a)*r*.92))
        c=poly(pts); bite=skia.Path(); [bite.addCircle(cx-rad_*1.0+ (i%3)*62*b*1.6,cy-120+i*46,84*min(1,b*2)) for i in range(6)]; cv.save(); cv.clipPath(bite,skia.ClipOp.kDifference,True); cv.drawPath(c,P(shader=rad((cx-60,cy-90),420,['#F0BE7A','#C98543']))); [cv.drawOval(R(cx+dx-28,cy+dy-22,56,46),P('#5A2E1C')) for dx,dy in((-100,-60),(40,-130),(130,-10),(-20,40),(-130,80),(90,120),(10,-40))]; cv.drawPath(c,P('#9A5F2C',.7,stroke=7)); cv.restore(); [cv.drawCircle(330+(i*53)%260,1160+(i*31)%40,7+i%4*4,P('#D09A5C')) for i in range(int(22*b))]
        cv.save(); cv.translate(330,1168); cv.rotate(3*math.sin(t*15)); person(cv,0,0,430,'side',t,hold=True); cv.restore(); hud(cv,"EAT PER DAY","1x YOU",t,'#5A2414',at=g("C1")+2.7)
def kitchen(cv,t):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1200),['#BFE3DC','#F6EBCF']))); rr(cv,60,150,360,520,16,P('#FFFFFF')); cv.drawRect(R(90,180,300,460),P(shader=lin((0,180),(0,640),['#7CCBF0','#E2F6FF']))); cv.drawLine(240,180,240,640,P('#ffffff',stroke=18)); cv.drawRect(R(0,1150,W,900),P('#C98A54')); rr(cv,560,300,430,850,30,P('#D9604A')); rr(cv,600,340,350,280,20,P('#F0866E')); rr(cv,600,660,350,440,20,P('#F0866E')); [cv.drawCircle(640,480+i*330,26,P('#FFFFFF')) for i in range(2)]
    x=310+40*math.sin(t*1.3); cv.drawCircle(x,720,110,P('#F0B48C')); cv.drawOval(R(x-130,580,260,150),P('#5A2F1E')); rr(cv,x-150,820,300,520,80,P('#4A7CC2'))
def s_blur(cv,t):
    u=t-g("C2"); b=lerp(4,34,eio(pr(u,0,.7)))+4*math.sin(t*2); pa=skia.Paint(); pa.setImageFilter(skia.ImageFilters.Blur(b,b)); cv.saveLayer(None,pa); kitchen(cv,t); cv.restore()
    cv.drawOval(R(-240,-300,W+480,H+240),P('#1B0F0C',.0)); 
    # round eyelid mask so it reads as looking through your eyes
    m=skia.Path(); m.setFillType(skia.PathFillType.kInverseWinding); cl_=1-.9*(1-abs(pr(u,1.55,1.85)*2-1)) if 1.55<u<1.85 else 1; m.addOval(R(-120,720-760*cl_,W+240,1520*cl_)); cv.drawPath(m,P('#150B0A',.93,blur=26)); hud(cv,"YOUR EYESIGHT","TERRIBLE" if u>1.9 else "BLURRY",t,at=g("C2"))
def meter(cv,t,v,marks,at):
    """vertical pitch meter"""
    x,y0,y1=950,470,1130; p=eo(pr(t,at,at+.3)); rr(cv,x-20,y0,40,(y1-y0)*p,20,P('#000000',.45)); h=(y1-y0)*v; rr(cv,x-20,y1-h,40,h,20,P(RED))
    for f,l,c in marks: yy=y1-(y1-y0)*f; cv.drawLine(x-44,yy,x+44,yy,P(c,p,stroke=8)); text(cv,l,x-60,yy+17,'bc9',62,c,p,'r',sh=10)
def waves(cv,x,y,t,a0,a1,c='#FFFFFF',n=5,R0=60,R1=520):
    for i in range(n): p=(t*1.5+i/n)%1; r=lerp(R0,R1,p); cv.drawArc(R(x-r,y-r,2*r,2*r),a0,a1,False,P(c,.9*(1-p),stroke=12-6*p))
def s_scream(cv,t):
    u=t-g("D1"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1300),['#F2C98A','#E98A5C']))); bokeh(cv,t,['#FFFFFF','#FFE0A8'],.3); cv.drawRect(R(0,1160,W,900),P(shader=lin((0,1160),(0,1700),['#9A5A34','#57301E']))); [cv.drawLine(0,1225+i*100,W,1225+i*100,P('#6A3A20',.7,stroke=6)) for i in range(7)]
    # giant sneaker and leg
    lf=eio(pr(u,2.7,3.1))*(1-eio(pr(u,3.5,3.8)))*70; cv.save(); cv.translate(60,-lf); cv.drawRect(R(90,-20,300,900),P(shader=lin((90,0),(390,0),['#35598C','#22406A']))); rr(cv,70,850,340,60,20,P('#4A74AE')); q=skia.Path(); q.moveTo(80,900); q.lineTo(400,900); q.cubicTo(430,1000,560,1010,660,1050); q.quadTo(720,1080,716,1130); q.lineTo(80,1130); q.close(); cv.drawPath(q,P('#F4F1E8')); cv.drawPath(q,P('#B9B2A2',stroke=7)); rr(cv,60,1110,672,60,26,P('#FFFFFF')); rr(cv,60,1136,672,34,14,P(RED)); [cv.drawLine(400+i*46,960+i*16,356+i*46,1016+i*16,P('#D8CDB8',stroke=13)) for i in range(4)]; cv.restore()
    sy=1172; cv.save(); cv.translate(800,sy); faller(cv,0,-68,160,t,mood='scared',calm=0); cv.restore(); s_=pr(u,.5,.8); 
    if s_>0: waves(cv,800,sy-140,t,190,100,'#FFFFFF',5,50,430)
    v=.86*eo(pr(u,1.4,2.6)); meter(cv,t,v,[(.26,"HUMAN LIMIT",'#FFFFFF')]+([(.86,"YOU",Y)] if v>.8 else []),g("D1")+1.2) if u>1.2 else None; hud(cv,"YOUR SCREAM",f"{int(200+49800*(v/.86))//100*100:,} Hz" if u>1.2 else "AAAAAH",t,at=g("D1"))
def s_dog(cv,t):
    u=t-g("D2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1300),['#8FC9C0','#DDEBC8']))); cv.drawRect(R(0,1150,W,900),P(shader=lin((0,1150),(0,1700),['#B5583F','#6E2F26']))); br=8*math.sin(t*2.4); cv.save(); cv.translate(400,850+br); q=skia.Path(); q.moveTo(-460,420); q.cubicTo(-430,-20,-200,-130,0,-130); q.cubicTo(260,-130,420,60,470,420); q.close(); cv.drawPath(q,P('#C98A4C'))
    cv.save(); cv.translate(0,-170); cv.rotate(9*eio(pr(u,.35,.6))*(1-eio(pr(u,1.1,1.4)))); 
    rr(cv,-220,-210,440,420,190,P('#D99A58')); cv.drawOval(R(-150,20,300,230),P('#F6E3C4')); [cv.drawPath(poly([(s*190,-170),(s*320,-60),(s*300,170),(s*196,130)]),P('#8A5528')) or cv.drawPath(poly([(s*190,-170),(s*320,-60),(s*300,170),(s*196,130)]),P('#8A5528',stroke=44)) for s in(-1,1)]; cv.drawOval(R(-56,30,112,76),P('#2A1A16')); cv.drawLine(0,100,0,150,P('#2A1A16',stroke=9)); [cv.drawArc(R(s*50-50,110,100,70),10 if s>0 else 60,110,False,P('#2A1A16',stroke=9)) for s in(-1,1)]; [cv.drawArc(R(s*96-44,-74,88,56),15,150,False,P('#2A1A16',stroke=13)) if u<.35 or u>1.15 else (cv.drawCircle(s*96,-50,34,P('#ffffff')),cv.drawCircle(s*96+10,-44,19,P('#1a1210'))) for s in(-1,1)]; cv.restore(); cv.restore()
    cv.save(); cv.translate(800,1172); faller(cv,0,-68,160,t,mood='scared',calm=0); cv.restore(); waves(cv,800,1032,t,170,90,'#FFFFFF',5,50,330); meter(cv,t,.86,[(.74,"DOG LIMIT",'#FFFFFF'),(.86,"YOU",Y)],g("D2")-1); hud(cv,"DOG HEARD","NOTHING",t,'#173A3A',at=g("D2")+.1)
    if u>1.1: [text(cv,"Z",560+i*70,520-i*76,'bc9',90-i*14,'#FFFFFF',.9,sh=8) for i in range(min(3,int((u-1.1)*7)))]
def s_cat(cv,t):
    u=t-g("E1"); op=back(pr(u,.75,1.0)); bl=1-.96*(1-abs(pr(u,1.55,1.75)*2-1)) if 1.55<u<1.75 else 1; op=max(0,op*bl); f=eio(pr(u,1.9,2.5)); z=1+.05*u+.22*eio(pr(t,e("E1")+.1,END)); cv.drawRect(R(0,0,W,H),P(shader=rad((540,700),1200,['#1A1430','#0A0718','#020106']))); cv.save(); cv.translate(540,700); cv.scale(z,z); cv.translate(-540,-700)
    hd=skia.Path(); hd.moveTo(170,480); hd.lineTo(200,190); hd.quadTo(330,250,400,360); hd.quadTo(540,330,680,360); hd.quadTo(750,250,880,190); hd.lineTo(910,480); hd.cubicTo(1010,760,860,1010,540,1020); hd.cubicTo(220,1010,70,760,170,480); hd.close(); a=pr(u,.5,1.2); cv.drawPath(hd,P('#0C0A14',a)); cv.drawPath(hd,P('#5A4A8A',.5*a,stroke=6)); [cv.drawPath(poly([(540+s*300,440),(540+s*312,270),(540+s*190,370)]),P('#2A2044',a)) for s in(-1,1)]
    for s in(-1,1):
        x,y=540+s*190,640; w,h=138,112*op
        if op>.03:
            glow(cv,x,y,300,'#C6F24A',.28*op); q=skia.Path(); q.moveTo(x-s*w,y+22); q.cubicTo(x-s*w*.5,y-h*1.2,x+s*w*.4,y-h*1.35,x+s*w,y-34); q.cubicTo(x+s*w*.7,y+h*.9,x-s*w*.4,y+h*1.1,x-s*w,y+22); q.close(); cv.drawPath(q,P(shader=rad((x,y),150,['#F2FF8A','#A8DC2E','#4A7A14']))); cv.save(); cv.clipPath(q,True); pw=lerp(24,78,f); px=lerp(0,-s*0+0,f); cv.drawOval(R(x-pw/2+lerp(18*math.sin(u*3),0,f),y+lerp(0,16,f)-100,pw,200),P('#06060A')); cv.drawCircle(x-26,y-40,17,P('#ffffff',.95)); cv.restore()
    n=pr(u,1.0,1.4); cv.drawPath(poly([(512,800),(568,800),(540,832)]),P('#E88AA0',n)); [cv.drawLine(540+s*70,840+i*22,540+s*330,810+i*44,P('#B9B2D8',.5*n,stroke=4)) for s in(-1,1) for i in(-1,0,1)]; cv.restore()
    # you, very small, in front
    cv.save(); cv.translate(540,1236); person(cv,0,0,120,'back',t); cv.restore(); glow(cv,540,1180,150,'#FFC629',.18)
    if u<.75: waves(cv,540,1110,t,200,140,'#FFFFFF',4,40,560)
    b=pr(t,END-.16,END-.03); cv.drawRect(R(0,0,W,H),P('#000000',b))
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[(g("H2")-.05,s_wake),(g("A1")-.05,s_fall),(g("B1")-.05,s_strong),(HIT,s_rain),(g("B3")-.05,s_drop),(g("C1")-.05,s_cliff),(g("C2")-.05,s_cold),(g("D1")-.05,s_blur),(g("D2")-.05,s_scream),(g("E1")-.05,s_dog)]
    for a,fn in L:
        if t<a: fn(cv,t); break
    else: s_cat(cv,t)
    finish(cv,f,v=.36,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
