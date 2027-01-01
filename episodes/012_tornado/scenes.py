import sys; sys.path[:0]=["."]
from common import *
EP="012_tornado"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.8
D1,D2='#1F2F33','#7E9A7A'
def cub(*a):
    q=skia.Path(); q.moveTo(*a[0]); [q.cubicTo(*z) if len(z)==6 else q.lineTo(*z) for z in a[1:]]; q.close(); return q
def sky(cv,t,top='#223238',bot='#B9C98A',gy=1150,clouds=1):
    cv.drawRect(R(0,0,W,gy+10),P(shader=lin((0,0),(0,gy),[top,mix(top,bot,.35),bot],[0,.5,1])))
    if clouds: [[cv.drawOval(R((q.random()*1500+t*30*(1+i%2)+j*95)%1700-360,40+q.random()*50+i%3*60+20*math.sin(j*2+i),280,150),P(mix(['#2A3B40','#34484B','#1E2C31'][i%3],top,.2),.9)) for j in range(4)] for i in range(8) for q in [random.Random(i+4)]]
def fields(cv,gy=1150,c='#6E8B3D',c2='#2F4020',off=0):
    cv.drawRect(R(0,gy,W,H-gy),P(shader=lin((0,gy),(0,H),[c,c2]))); [cv.drawLine(x,gy+18+(i*37)%70,x-6,gy-12+(i*37)%70,P(mix(c,'#FFFFFF',.15),stroke=6)) for i in range(40) for x in [((i*83-off)%1240)-80]]
def funnel(cv,t,cx,y0,y1,w0,w1,a=1,c='#3B4A4C',lean=60):
    n=44
    for i in range(n):
        k=i/(n-1); y=lerp(y0,y1,k); w=lerp(w0,w1,k**.62); x=cx+lean*(1-k)+26*math.sin(k*6-t*3)*k; hh=(y1-y0)/n*2.6; cv.drawOval(R(x-w,y-hh,2*w,2*hh),P(mix(c,'#8FA39A',.10+.28*(.5+.5*math.sin(i*1.3-t*9))),a))
    for i in range(26):
        q=random.Random(i); k=q.random(); y=lerp(y0,y1,k); w=lerp(w0,w1,k**.62); x=cx+lean*(1-k)+26*math.sin(k*6-t*3)*k; ph=t*(5+3*k)+q.random()*6.28; cv.drawArc(R(x-w,y-w*.16,2*w,w*.32),math.degrees(ph)%180,46,False,P('#DCE6D6',.34*a,stroke=5))
def dust(cv,t,x,y,s=1,c='#8C8A62'): [cv.drawCircle(x+math.cos(i*.7+t*4)*170*s*(1+.3*math.sin(i)),y-26*s+math.sin(i*.7+t*4)*34*s,(56+22*math.sin(i*3))*s,P(c,.55,blur=10)) for i in range(18)]
def plank(cv,x,y,r,s,c): cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); rr(cv,-90,-14,180,28,4,P(c)); cv.drawLine(-70,0,70,-2,P('#000000',.2,stroke=4)); cv.restore()
def cow(cv,x,y,s,r,t=0):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); w=6*math.sin(t*12); [cv.drawLine(a,40,a+w*(1 if a<0 else -1),100,P('#F2EFE6',stroke=22)) or cv.drawLine(a+w*(1 if a<0 else -1),98,a+w*(1 if a<0 else -1),104,P('#3A2A22',stroke=24)) for a in(-78,-44,46,78)]; b=skia.Path(); b.addRoundRect(R(-110,-54,220,116),50,50); cv.drawPath(b,P('#FFFFFF')); cv.save(); cv.clipPath(b,True); [cv.drawOval(R(*z),P('#2B2B2B')) for z in((-96,-70,90,70),(10,-20,84,70),(70,-66,60,50))]; cv.restore(); cv.drawOval(R(-40,48,46,26),P('#F4A6AE')); cv.drawPath(poly([(108,-30),(160,10+w)],False),P('#FFFFFF',stroke=8)); cv.drawOval(R(-182,-84,92,76),P('#FFFFFF')); cv.drawOval(R(-196,-50,56,44),P('#F4A6AE')); [cv.drawCircle(a,-30,4,P('#7A3A40')) for a in(-180,-164)]; cv.drawOval(R(-108,-92,40,22),P('#2B2B2B')); [(cv.drawCircle(a,-60,11,P('#FFFFFF')),cv.drawCircle(a,-60,11,P('#222222',stroke=3)),cv.drawCircle(a-1,-60,5,P('#111111'))) for a in(-150,-122)]; cv.restore()
def s_open(cv,t):
    cv.save(); z=1.1+.06*math.sin(t*2); cv.translate(540,760); cv.scale(z,z); cv.rotate(2.5*math.sin(t*5)); cv.translate(-540,-760); cv.drawRect(R(-200,-200,1500,2400),P(shader=rad((540,760),1300,['#C7D69A','#5F7C6B','#1B2A2E'])))
    for i in range(70):
        q=random.Random(i); r=240+q.random()*900; ph=t*(1500/r)+q.random()*6.28; cy=q.uniform(-150,1900); cv.drawArc(R(540-r,cy-r*.2,2*r,r*.4),math.degrees(ph)%360,50+q.random()*50,False,P(['#E9F2D2','#2B3F42','#90AA8C'][i%3],.4,stroke=q.uniform(5,16)))
    for i in range(9):
        q=random.Random(i+80); ph=t*(3.2+q.random())+i*.9; x=540+math.cos(ph)*(430+60*q.random()); y=480+i*95+math.sin(ph)*90; 
        if math.sin(ph)<0: plank(cv,x,y,t*300+i*50,.9,['#9A6A3C','#C9B48A','#7A4A2A'][i%3])
    ph=t*2.6+2.5; cow(cv,540+math.cos(ph)*330,520+math.sin(ph)*130,.95,t*-130+10,t)
    faller(cv,540+50*math.sin(t*3),800+36*math.sin(t*4),640,t,rot=-26+t*95,mood='scared')
    for i in range(6):
        q=random.Random(i+40); ph=t*(3.6+q.random())+i*1.3; x=540+math.cos(ph)*500; y=560+i*130+math.sin(ph)*90
        if math.sin(ph)>0: plank(cv,x,y,t*-340+i*70,1.15,['#B07A46','#D9C9A0'][i%2])
    cv.restore()
def trailer(cv,x,y,s,open_=0):
    cv.save(); cv.translate(x,y); cv.scale(s,s); rr(cv,-230,-170,460,150,14,P('#E8E2D2')); cv.drawRect(R(-230,-92,460,22),P('#4E8AA0')); [cv.drawCircle(a,-12,20,P('#22282B')) for a in(-120,120)]; [rr(cv,a,-146,70,46,6,P('#9FD3E0')) for a in(-200,-100,140)]; rr(cv,20,-140,70,120,6,P('#8A5A3A')); open_ and cv.drawPath(poly([(-236,-170),(236,-170),(150,-290),(-60,-250)]),P('#B7B09E')); cv.restore()
def s_teen(cv,t):
    u=t-g("A1"); p=eio(pr(u,1.7,5.6)); gy=1040; off=p*3600; sky(cv,t,'#1E2B38','#8FA07A',gy); fx=620-off*.12; funnel(cv,t,lerp(430,-500,pr(p,.1,.9)),60,gy-10,420,70,lean=120); dust(cv,t,lerp(430,-500,pr(p,.1,.9)),gy,1.2); fields(cv,gy,off=off)
    for i in range(4):
        x=520+i*800-off+120
        if -900<x<1200: cv.drawRect(R(x,gy+18,770,150),P('#3F8A3A')); cv.drawRect(R(x,gy+18,770,150),P('#FFFFFF',stroke=7)); [cv.drawLine(x+77*j,gy+18,x+77*j,gy+168,P('#FFFFFF',.55,stroke=4)) for j in range(1,10)]; text(cv,str(i+1),x+385,gy-30,'bc9',150,'#FFFFFF',.9,'c',sh=12); cv.drawPath(poly([(x+30,gy+18),(x+30,gy-70),(x+0,gy-90),(x+0,gy-170)],False),P('#FFD93B',stroke=10)); cv.drawLine(x+0,gy-90,x+60,gy-90,P('#FFD93B',stroke=10)); cv.drawLine(x+60,gy-90,x+60,gy-170,P('#FFD93B',stroke=10))
    trailer(cv,420-off,gy+30,1.1,1 if u>1.6 else 0); X=lerp(330,560,pr(p,0,.15)); air=pr(u,1.7,5.6); y=gy-60-560*math.sin(math.pi*air)**.7 if u<5.6 else gy-30
    if u>=1.5:
        if u<5.6: faller(cv,X,y,300,t,rot=u*300,mood='out')
        else: person(cv,560,gy+150,380,'front',t,look=math.sin(t*9)*(u<6.3)); [sparkstar(cv,560+150*math.cos(t*4+i*1.57),gy-270+34*math.sin(t*4+i*1.57),24) for i in range(4)]
    hud(cv,"MISSOURI, 2006","HE LIVED" if u>6.2 else f"{int(1307*p):,} FT",t,'#FFE07A' if u<=6.2 else '#9CF0A0',at=g("A1")+.1)
def sparkstar(cv,x,y,r,c='#FFE07A'): cv.drawPath(poly([(x+math.cos(-1.57+i*math.pi/5)*(r if i%2==0 else r*.45),y+math.sin(-1.57+i*math.pi/5)*(r if i%2==0 else r*.45)) for i in range(10)]),P(c))
def pony(cv,x,y,s,r,t,girl=1,run=1):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); b='#A8643A'; d='#5A2E18'; w=math.sin(t*9)*18*run
    for a,k in((-70,1),(-46,-1),(56,1),(82,-1)): cv.drawLine(a,40,a+w*k,118,P(mix(b,'#000000',.15 if k<0 else 0),stroke=24)); cv.drawLine(a+w*k,112,a+w*k,122,P(d,stroke=26))
    cv.drawPath(cub((-96,-20),(-150,-30,-170,40,-140,90),(-130,60,-110,30,-90,16)),P(d)); rr(cv,-108,-44,220,104,50,P(b)); cv.drawPath(poly([(70,-10),(118,-130),(168,-118),(112,30)]),P(b)); cv.drawPath(poly([(70,-10),(118,-130),(168,-118),(112,30)]),P(b,stroke=18)); cv.drawOval(R(108,-164,120,62),P(b)); cv.drawOval(R(190,-146,44,42),P(mix(b,'#FFFFFF',.35))); cv.drawPath(poly([(118,-154),(122,-192),(144,-160)]),P(b)); cv.drawPath(cub((124,-170),(80,-150,60,-80,56,-26),(90,-50,110,-90,140,-150)),P(d)); cv.drawCircle(168,-140,7,P('#1a0e08')); cv.drawCircle(222,-128,3.5,P(d))
    if girl:
        cv.drawLine(-4,-40,20,30,P('#F0B48C',stroke=16)); cv.drawLine(20,30,34,34,P('#FFFFFF',stroke=16)); cv.drawPath(poly([(-26,-118),(14,-118),(34,-30),(-44,-30)]),P('#E0526E')); cv.drawLine(6,-106,62,-78,P('#F0B48C',stroke=13)); cv.drawCircle(-6,-148,31,P('#F0B48C')); cv.drawArc(R(-40,-184,68,66),170,190,True,P('#E8B84A')); [cv.drawPath(cub((a,-158),(a-20,-150,a-44+6*math.sin(t*11),-130,a-52,-104),(a-30,-110,a-4,-126,a+8,-140)),P('#E8B84A')) for a in(-34,)]; cv.drawCircle(-36,-158,8,P('#E0526E')); cv.drawCircle(4,-148,4,P('#20140f')); cv.drawCircle(18,-148,4,P('#20140f')); cv.drawArc(R(0,-146,20,16),10,160,False,P('#8a3a2a',stroke=4))
    cv.restore()
def s_pony(cv,t):
    u=t-g("A2"); L=e("A2")-g("A2"); gy=1060; sky(cv,t,'#3A4A5E','#F0C98A',gy); funnel(cv,t,860-120*pr(u,0,4),80,gy-10,360,60,c='#56606A'); dust(cv,t,860-120*pr(u,0,4),gy,1.1,'#A89A70'); fields(cv,gy,'#9AA04A','#4A4A22'); ld=pr(u,L-.95,L-.45); p=pr(u,0,L-.5); x=lerp(150,480,p); y=lerp(640+60*math.sin(t*3),gy-60,ld**2); pony(cv,x,y,1.5,(-12+9*math.sin(t*2.6))*(1-ld),t,1,1-ld)
    if ld<1: [cv.drawLine(x-260-i*30,y-80+i*60,x-330-i*30-40*math.sin(t*9+i),y-80+i*60,P('#FFFFFF',.6*(1-ld),stroke=8)) for i in range(4)]
    k=pr(u,L-.45,L-.1); k>0 and [cv.drawCircle(x+(i-4)*50*(1+k),gy+50-20*k,40*(1-k)+4,P('#D9C99A',.7*(1-k))) for i in range(9)]
    hud(cv,"1955, AGE 9","BOTH FINE" if ld>=1 else f"{int(1000*eo(p)):,} FT",t,'#9CF0A0' if ld>=1 else '#FFFFFF',at=g("A2")+.1)
def zig(cv,a,b,seed,w=9,al=1):
    q=random.Random(seed); pts=[a]; n=7; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
    for i in range(1,n): o=q.uniform(-.13,.13)*d; pts.append((a[0]+dx*i/n-dy/d*o,a[1]+dy*i/n+dx/d*o))
    pts.append(b); pa=poly(pts,False); cv.drawPath(pa,P('#9CC8FF',.6*al,blur=18,stroke=w*3.5)); cv.drawPath(pa,P('#FFFFFF',al,stroke=w))
def s_up(cv,t):
    u=t-g("B1"); cv.drawRect(R(0,0,W,H),P('#0A1216')); cx,cy=540,640; cv.save(); cv.translate(cx,cy); 
    n=26
    for i in range(n):
        k=((i-u*1.1*.6)%n)/n; r=lerp(1500,130,k**.55); ox=46*math.sin(k*5+t*.9); oy=34*math.cos(k*4+t*.7); cv.save(); cv.translate(ox*k,oy*k); cv.drawCircle(0,0,r,P(mix('#33464C','#7C9490',.5+.5*math.sin(i*2.1)) if 0 else mix('#16242A','#7F9A97',k*.9+.08*math.sin(i*2.1)),1))
        for j in range(5): a=(t*(60+120*k)+j*72+i*37)%360; cv.drawArc(R(-r,-r,2*r,2*r),a,34,False,P('#E6F2EA',.10+.22*k,stroke=lerp(30,6,k)))
        cv.restore()
    order=None; cv.drawCircle(46*math.sin(5+t*.9),34*math.cos(4+t*.7),128,P('#F3F8E6')); glow(cv,46*math.sin(5+t*.9),34*math.cos(4+t*.7),330,'#E9F6D8',.55); cv.restore()
    if u>1.2:
        for s in range(3):
            b=int(t*2.2+s*.37); q=random.Random(b*9+s); ph=(t*2.2+s*.37)%1; a=q.uniform(0,6.28); a2=a+q.uniform(.7,1.5); r1,r2=q.uniform(330,560),q.uniform(260,520); al=max(0,1-ph*1.5)*pr(u,4.6,5.2) if 0 else max(0,1-ph*1.5); zig(cv,(cx+math.cos(a)*r1,cy+math.sin(a)*r1),(cx+math.cos(a2)*r2,cy+math.sin(a2)*r2),b*5+s,8,al*(.45+.55*pr(u,5.2,5.6)))
    for i in range(3): a=t*.9+i*2.1; x,y=cx+math.cos(a)*500,cy+math.sin(a)*430; funnel(cv,t*1.5,x,y-70,y+80,46,8,.75,'#A9BDB4',10)
    person(cv,540,1270,330,'back',t); cv.drawOval(R(260,1262,560,50),P('#0A1216',.8,blur=16)); hud(cv,"KANSAS, 1928","LOOK UP" if u<1.5 else "HOLLOW" if u<3.3 else "1/2 MILE UP",t,at=g("B1")+.1)
def feather(cv,x,y,r,s=1,c='#FFFFFF',a=1): cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); cv.drawPath(cub((0,-34),(20,-20,18,16,0,34),(-18,16,-20,-20,0,-34)),P(c,a)); cv.drawLine(0,-26,0,46,P('#C9BFA8',a,stroke=4)); cv.restore()
def chick(cv,x,y,s,r,t,bare=1):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); b='#F3B3A0' if bare else '#FFFFFF'; fl=12*math.sin(t*20+x); [cv.drawLine(a,60,a+6+fl*.3,104,P('#F2A33A',stroke=9)) or cv.drawPath(poly([(a-12+fl*.3,112),(a+6+fl*.3,102),(a+24+fl*.3,112)],False),P('#F2A33A',stroke=7)) for a in(-20,16)]; cv.drawPath(cub((-96,-20),(-80,66,-10,86,40,62),(86,40,84,-20,64,-60),(40,-20,-30,-20,-60,-20),(-76,-26,-90,-36,-96,-20)),P(b)); cv.drawLine(54,-30,66,-96,P(b,stroke=36)); cv.drawCircle(68,-108,32,P(b)); cv.save(); cv.translate(-8,8); cv.rotate(-20+fl*1.6); cv.drawPath(cub((14,-12),(-10,-30,-60,-24,-76,6),(-50,30,-6,28,14,12)),P(mix(b,'#C9604A',.28 if bare else .08))); cv.restore()
    if bare: [cv.drawCircle(-60+(i*37)%110,2+(i*23)%48,3,P('#D98272')) for i in range(13)]
    [cv.drawCircle(56+i*14,-142+abs(i-1)*5,11,P('#E5383B')) for i in range(3)]; cv.drawPath(poly([(94,-116),(128,-104),(94,-96)]),P('#F2A33A')); cv.drawOval(R(88,-96,14,24),P('#E5383B')); cv.drawCircle(78,-114,10,P('#FFFFFF')); cv.drawCircle(80,-114,5,P('#111111')); cv.restore()
def storm_in(cv,t):
    cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1300,['#B9CBA0','#5F7C6B','#1B2A2E'])))
    for i in range(50): q=random.Random(i); r=300+q.random()*800; cy=q.uniform(-100,1900); ph=t*(1300/r)+q.random()*6.28; cv.drawArc(R(540-r,cy-r*.2,2*r,r*.4),math.degrees(ph)%360,60,False,P(['#E9F2D2','#2B3F42','#90AA8C'][i%3],.3,stroke=q.uniform(5,14)))
def s_chick(cv,t):
    u=t-g("B2"); storm_in(cv,t)
    for i in range(16): q=random.Random(i); feather(cv,(q.random()*1400+t*420)%1400-160,q.uniform(330,1250)+40*math.sin(t*4+i),t*200+i*40,1,a=.9)
    faller(cv,270,820+24*math.sin(t*3),430,t,rot=8*math.sin(t*3),mood='wow',calm=.7); k=eo(pr(u,.35,.9)); chick(cv,lerp(1350,730,k),740+30*math.sin(t*3.4),1.55,-10+9*math.sin(t*4),t); chick(cv,lerp(1500,880,eo(pr(u,.6,1.2))),1090+26*math.sin(t*3+1),1.05,14*math.sin(t*5),t+1); chick(cv,lerp(1500,600,eo(pr(u,.8,1.4))),470+20*math.sin(t*3+2),.8,-16+12*math.sin(t*4),t+2); hud(cv,"FEATHERS","ZERO",t,at=g("B2")+1.3)
def prof(cv,x,y,h,t,soot=0):
    s=h/100; cv.save(); cv.translate(x,y); cv.scale(s,s); cv.drawOval(R(-24,-4,48,8),P('#000000',.3,blur=3)); m=lambda c: c; [(rr(cv,q*8-5,-36,10,32,3,P(m('#4A4038'))),rr(cv,q*8-6,-7,13,7,3,P('#14100E'))) for q in(-1,1)]; cv.drawPath(poly([(-14,-72),(14,-72),(22,-26),(-22,-26)]),P(m('#3A2C52'))); cv.drawPath(poly([(-5,-72),(5,-72),(3,-40),(-3,-40)]),P(m('#F2EBDD'))); [cv.drawPath(poly([(q*13,-67),(q*23,-56),(q*(26 if q>0 else 22),-46 if q<0 else -58)],False),P(m('#3A2C52'),stroke=8)) for q in(-1,1)]; cv.drawOval(R(-11,-95,22,25),P(m('#F0B48C'))); cv.drawPath(cub((-12,-84),(-16,-66,-6,-62,0,-62),(6,-62,16,-66,12,-84),(8,-76,-8,-76,-12,-84)),P(m('#B9B0A4'))); cv.save(); cv.translate(0,-98-soot*22); cv.rotate(-14*min(1,soot*3)); rr(cv,-17,0,34,5,2,P('#171310')); rr(cv,-11,-24,22,26,2,P('#171310')); cv.restore(); soot>0 and [feather(cv,a,b,c,.16) for a,b,c in((-8,-72,20),(6,-70,-30),(-14,-58,60),(13,-52,10))]; [(cv.drawCircle(q*4.4,-86,3.2,P('#FFFFFF')),cv.drawCircle(q*4.4+.6,-86,1.5,P('#111111'))) for q in(-1,1)]; cv.restore()
def s_cannon(cv,t):
    u=t-g("B3"); B=2.05; gy=1150; cv.drawRect(R(0,0,W,gy),P(shader=lin((0,0),(0,gy),['#D9B77A','#F6E6BE']))); [cv.drawOval(R(i*260-80,330+i%2*90,300,70),P('#FFFFFF',.45)) for i in range(5)]; cv.drawPath(cub((0,1040),(260,960,520,1050,1080,980),(1080,1180),(0,1180)),P('#B9A35A')); fields(cv,gy,'#A08F46','#4E441E'); fired=u>B; rec=40*math.exp(-max(0,u-B)*6)*(u>B)
    prof(cv,250,1200,430,t,0 if u<B+.05 else .25+1.2*math.sin(math.pi*pr(u,B+.05,B+.75))); cx,cy=660-rec*.6,1120+rec*.5; cv.save(); cv.translate(cx,cy); cv.rotate(-68); rr(cv,-90,-62,360,124,40,P('#3C444B')); rr(cv,240,-72,46,144,12,P('#2A3036')); cv.drawRect(R(-10,-62,26,124),P('#2A3036')); cv.restore(); cv.drawCircle(cx-10,1160,86,P('#7A4A26')); cv.drawCircle(cx-10,1160,60,P('#A86C3A')); [cv.drawLine(cx-10,1160,cx-10+math.cos(i*.785)*72,1160+math.sin(i*.785)*72,P('#7A4A26',stroke=12)) for i in range(8)]; mx,my=cx+math.cos(math.radians(-68))*300,cy+math.sin(math.radians(-68))*300
    if not fired: d=eo(pr(u,.5,1.1)); cv.save(); cv.clipRect(R(0,0,W,my+46)); chick(cv,mx-10,lerp(500,my+10,d),.95,-6+4*math.sin(t*9),t,0); cv.restore(); [cv.drawCircle(cx-110+12*math.sin(t*30+i),1060-i*9,11-i*3,P(['#FF7A3C','#FFD93B','#FFFFFF'][i])) for i in range(3) if u>1.1]
    else:
        v=u-B; k=pr(v,0,.6); [cv.drawCircle(mx+math.cos(i*.52)*220*eo(k)*(1+.3*(i%3)),my+math.sin(i*.52)*170*eo(k),(90-i%3*18)*(1-k*.4),P('#FFF6E0' if i%2 else '#CFC3A8',1-k)) for i in range(12)]
        text(cv,"BOOM",540,520,'bc9',260*back(pr(v,0,.18)) or 1,'#C2382E',1-pr(v,.8,1.1),'c',sh=18) if 0<v<1.1 else None
        for i in range(46): q=random.Random(i+3); vx=q.uniform(-380,300); tt=max(0,v-.05); x=mx+vx*(1-math.exp(-tt*2)); y=my-q.uniform(300,800)*(1-math.exp(-tt*3))+q.uniform(60,150)*tt+10*math.sin(t*5+i); feather(cv,x+24*math.sin(t*2.5+i),min(y,1210),t*90+i*50,1.1)
        if v>1.9: y=min(1190,-100+900*(v-1.9)**2*1.6); cv.save(); cv.translate(880,y); cv.rotate(200*(v-1.9) if y<1190 else 70); cv.drawLine(0,20,0,84,P('#FFF6E4',stroke=18)); [cv.drawCircle(a,90,14,P('#FFF6E4')) for a in(-10,10)]; cv.drawOval(R(-44,-70,88,110),P('#C9772E')); cv.restore()
        v>3.9 and text(cv,"OOPS",1000,500,'bc9',150,'#7A2A1E',pr(v,3.9,4.1),'r')
    hud(cv,"THE PROFESSOR","1842" if u<B else "341 MPH" if u<5.6 else "TOO FAST",t,'#3A2C52',at=g("B3")+.1)
def photo(cv,x,y,s,r):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); rr(cv,-170,-150,340,320,8,P('#FFFFFF')); cv.save(); cv.clipRect(R(-148,-128,296,226)); cv.drawRect(R(-148,-128,296,226),P(shader=lin((0,-128),(0,98),['#8FD3EE','#DDF3E4']))); cv.drawRect(R(-148,50,296,60),P('#7FB25A')); person(cv,0,92,120,'front',0)
    for sx,c,hh in((-1,'#3E6FA8',1.0),(1,'#C2568A',.94)): X=sx*88; cv.drawPath(poly([(X-28,0),(X+28,0),(X+38,96),(X-38,96)]),P(c)); cv.drawCircle(X,-34,28,P('#F0B48C')); cv.drawArc(R(X-31,-66,62,58),180,180,True,P('#4A2C1A')); [cv.drawCircle(X+a,-34,3.5,P('#20140f')) for a in(-9,9)]; cv.drawArc(R(X-10,-32,20,16),15,150,False,P('#8a3a2a',stroke=4))
    cv.restore(); text(cv,"HOME",0,148,'bc7',40,'#6B5A4A',1,'c'); cv.restore()
def s_photo(cv,t):
    u=t-g("C1"); gy=1060; p=eio(pr(u,1.6,5.0)); off=u*520; sky(cv,t,'#3D6C8A','#F6D9A0',gy,0); [[cv.drawOval(R((i*390-off*(.35+.1*(i%3)))%1700-360+j*70,420+i%4*130+14*math.sin(j*2),170,90),P('#FFFFFF',.8)) for j in range(3)] for i in range(7)]; [cv.drawPath(cub((x-420,gy+40),(x-200,gy-190-30*(i%2),x+160,gy-170,x+420,gy+40)),P(['#6E9A6A','#5C8A66'][i%2])) for i in range(5) for x in [(i*430-off*.5)%2150-440]]; fields(cv,gy,'#7FA04A','#35471E',off)
    for i in range(3): x=(i*560-off)%1680-260; cv.drawLine(x,gy+30,x,gy-80,P('#6B4A2A',stroke=16)); cv.drawCircle(x,gy-120,70,P('#3F7A3A')); cv.drawCircle(x+44,gy-90,48,P('#4C8A44'))
    [cv.drawLine(160+i*30,640+i*90,20+i*30-50*math.sin(t*6+i),640+i*90,P('#FFFFFF',.7,stroke=9)) for i in range(4)]; photo(cv,560+40*math.sin(t*1.7),760+50*math.sin(t*2.3),1.45,10*math.sin(t*2.1)-6); hud(cv,"ALABAMA TO TENNESSEE" if u>1.5 else "THE WINNER",f"{int(219*p)} MILES" if u>1.5 else "YOUR PHOTO",t,at=g("C1")+.1); 
def phone(cv,x,y,s,r,t,rec=1):
    cv.save(); cv.translate(x,y); cv.rotate(r); cv.scale(s,s); rr(cv,-60,-116,120,232,20,P('#111418')); cv.drawRect(R(-50,-98,100,190),P(shader=lin((0,-98),(0,92),['#4A6468','#B9C98A']))); cv.save(); cv.clipRect(R(-50,-98,100,190)); [cv.drawOval(R(-a,-70+i*14,2*a,16),P('#39484A')) for i,a in enumerate((44,38,32,27,22,18,14,11,8,6))]; cv.restore(); rec and math.sin(t*7)>-.2 and cv.drawCircle(-34,-82,8,P('#FF3B30')); cv.restore()
def s_siren(cv,t,last=0):
    u=t-g("D1"); gy=810; sky(cv,t,'#1C2A30','#A9B97C',gy); X=lerp(900,760,pr(u,0,6)); funnel(cv,t,X,30,gy-6,430,64,lean=60); dust(cv,t,X,gy,1.3); cv.drawRect(R(0,gy,W,H),P(shader=lin((0,gy),(0,H),['#7A5A36','#3A2716']))); cv.drawRect(R(0,gy,W,34),P('#6E8B3D')); [cv.drawCircle((i*131)%W,gy+70+(i*71)%900,7+i%3*3,P('#2A1A0E',.35)) for i in range(50)]
    # cellar
    c=skia.Path(); c.addRoundRect(R(150,gy+110,560,330),24,24); cv.drawPath(c,P('#E8C68A')); cv.drawRect(R(150,gy+410,560,34),P('#8A6236')); cv.drawRect(R(210,gy-4,150,130),P('#E8C68A')); [cv.drawLine(228,gy+10+i*44,342,gy+10+i*44,P('#7A4A26',stroke=12)) for i in range(10)]; [cv.drawLine(a,gy-10,a,gy+420,P('#7A4A26',stroke=12)) for a in(228,342)]; glow(cv,540,gy+160,260,'#FFF3C0',.8); cv.drawCircle(540,gy+150,22,P('#FFFFFF')); [(rr(cv,600+(i%2)*46,gy+300+(i//2)*54,38,48,6,P(['#E5383B','#4E8AA0','#7CB46A','#F2A541'][i]))) for i in range(4)]
    dn=eio(pr(u,2.35,3.1)); hatch=-112*pr(u,1.9,2.2)+112*pr(u,3.1,3.35); px=lerp(520,285,eio(pr(u,1.9,2.35)))
    if dn<=0: person(cv,px,gy+6,300,'back' if u<1.9 else 'side',t,walk=pr(u,1.85,1.95)) if 0 else person(cv,px,gy+6,300,'back' if u<1.9 else 'front',t,walk=1 if u>1.9 else 0)
    else: person(cv,lerp(285,460,eio(pr(u,3.0,3.5))),lerp(gy+6,gy+414,dn),300,'front',t,look=1.3*(u>3.5)*math.sin(t*1.4),walk=1 if u<3.5 else 0)
    cv.save(); cv.translate(206,gy); cv.rotate(hatch); rr(cv,0,-16,160,18,6,P('#9A6A3C')); cv.restore()
    if u<1.9: cv.drawLine(px+62,gy-200,px+104,gy-262,P(YD,stroke=26)); phone(cv,px+116,gy-312,.52,8,t)
    else:
        k=pr(u,1.9,4.0); v=t-g("D2"); ang=t*2.6; w=pr(u,2.4,4.0); x=lerp(636,X+lerp(190,300,pr(v,0,2))*math.cos(ang),w); y=lerp(gy-312,520-120*pr(v,0,2)+40*math.sin(ang),w); phone(cv,x,y,lerp(.52,1.15,w),t*190,t)
    hud(cv,"SIREN","GO NOW" if u<2.3 else "UNDERGROUND",t,'#FF8A7A' if u<2.3 else '#9CF0A0',at=g("D1")+.1)
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("A1",s_open),("A2",s_teen),("B1",s_pony),("B2",s_up),("B3",s_chick),("C1",s_cannon),("D1",s_photo)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_siren(cv,t)
    finish(cv,f,v=.34,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
