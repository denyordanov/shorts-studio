import sys; sys.path[:0]=["."]
from common import *
EP="009_three_months_in_bed"; S,T,C=load(EP); g=lambda k:T[k][0]; e=lambda k:T[k][1]; END=T["END"][0]+.7
RED='#E8503F'; MINT='#7FD9BE'; INK='#2B2540'; BL='#6C8FE0'
def fl_top(cv,t,tint='#F1D9B5',day=None):
    cv.drawRect(R(0,0,W,H),P(tint)); 
    for i in range(12): cv.drawRect(R(i*96-20,0,5,H),P('#B98F62',.45)); [cv.drawRect(R(i*96-20,(j*430+i*170)%2100-90,96,5),P('#B98F62',.45)) for j in range(5)]
    cv.drawOval(R(70,560,940,900),P('#8FC7C2')); cv.drawOval(R(110,600,860,820),P('#A9D8D0')); cv.drawOval(R(110,600,860,820),P('#6FAFA8',.6,stroke=8))
def head_top(cv,x,y,s,t,eyes='open',look=(0,0),puff=0,mouth='flat'):
    cv.save(); cv.translate(x,y); cv.scale(s,s); w=1+.32*puff; cv.scale(w,1+.12*puff); cv.drawOval(R(-78,-92,156,172),P(Y)); cv.save(); c=skia.Path(); c.addOval(R(-78,-92,156,172)); cv.clipPath(c,True); cv.drawOval(R(26,-104,110,200),P(YD,.5)); cv.restore(); cv.drawOval(R(-58,-66,116,128),P('#3f2015')); cv.drawOval(R(-52,-48,104,106),P(SK)); 
    if puff>0: [cv.drawCircle(q*34,22,22,P('#F08A7A',.55*puff,blur=5)) for q in(-1,1)]
    for q in(-1,1):
        if eyes=='open': cv.drawOval(R(q*22-15,-18,30,32),P('#ffffff')); cv.drawCircle(q*22+look[0],-2+look[1],8,P('#111111'))
        elif eyes=='half': cv.drawOval(R(q*22-15,-18,30,32),P('#ffffff')); cv.drawCircle(q*22+look[0],3,8,P('#111111')); cv.drawRect(R(q*22-17,-20,34,18),P(SK)); cv.drawLine(q*22-16,-2,q*22+16,-2,P('#3f2015',stroke=5))
        else: cv.drawArc(R(q*22-14,-8,28,16),10,160,False,P('#3f2015',stroke=6))
    if mouth=='smile': cv.drawArc(R(-16,18,32,20),15,150,False,P('#8a3a2a',stroke=6))
    elif mouth=='o': cv.drawOval(R(-9,26,18,20),P('#5a1d18'))
    else: cv.drawLine(-12,34,12,33,P('#8a3a2a',stroke=6))
    cv.restore()
def bed_top(cv,t,kid=1,cover=0,dy=0,sc=1,eyes='open',look=(0,0),mouth='flat',hide=0,leg=0,sheet='#5B8FD0',over=0):
    """bed from above. cover 0 = blanket folded at the foot, 1 = up to the chin, hide 1 = over the head"""
    rr(cv,250,250,600,1010,40,P('#000000',.22,blur=26)); rr(cv,240,236,600,1000,40,P('#9A623C')); rr(cv,240,236,600,70,30,P('#7A4A2C')); rr(cv,268,300,544,910,30,P('#FBF6EC')); rr(cv,330,322,420,220,60,P('#FFFFFF')); rr(cv,330,322,420,220,60,P('#C9D3E6',.8,stroke=6))
    def kd():
        if kid:
            cv.save(); cv.translate(540,480+dy); cv.scale(sc,sc); cv.translate(-540,-480)
            for q in(-1,1): cv.drawLine(540+q*34,850,540+q*(44+leg*(q>0)*190),1060-leg*(q>0)*40,P(NV,stroke=46)); cv.drawLine(540+q*(44+leg*(q>0)*190),1076-leg*(q>0)*40,540+q*(50+leg*(q>0)*215),1104-leg*(q>0)*46,P('#8A3B22' if 0 else '#F4F1E6',stroke=44))
            q=skia.Path(); q.moveTo(478,560); q.cubicTo(440,640,420,760,410,880); q.quadTo(540,920,670,880); q.cubicTo(660,760,640,640,602,560); q.close(); cv.drawPath(q,P(Y)); cv.drawLine(540,570,540,896,P(YD,stroke=6)); [cv.drawLine(540+q_*66,590,540+q_*140,780,P(Y if q_<0 else YD,stroke=50)) or cv.drawCircle(540+q_*146,806,23,P(SK)) for q_ in(-1,1)]; head_top(cv,540,490,1.0,t,eyes,look,0,mouth); cv.restore()
    if not over: kd()
    y=lerp(1010,lerp(640,390,hide),cover); br=5*math.sin(t*1.8)*cover; q=skia.Path(); q.moveTo(256,y); q.quadTo(540,y-26-br,824,y); q.lineTo(834,1216); q.quadTo(540,1250,246,1216); q.close(); cv.drawPath(q,P(shader=lin((0,y),(0,1240),[sheet,mix(sheet,INK,.35)]))); cv.save(); cv.clipPath(q,True); [cv.drawCircle(290+((i*197)%520)*1.0,y+85+i*31+18*math.sin(i*2.3),17,P('#FFD35A')) for i in range(28)]; cv.drawRect(R(240,y-40,620,74),P('#FFFFFF',.85)); 
    if cover>.5: [cv.drawPath(poly([(540+q_*20,y+60),(540+q_*60,1000),(540+q_*40,1160)],False),P('#000000',.10,blur=14,stroke=40)) for q_ in(-1,1)]
    cv.restore()
    if over: kd()
def night(cv,a): cv.drawRect(R(0,0,W,H),P('#141247',.62*a))
def shrink(cv): cv.save(); cv.translate(540,1236); cv.scale(.9,.9); cv.translate(-540,-1236)
def s_in(cv,t):
    fl_top(cv,t); shrink(cv); [rr(cv,x,1010,54,120,26,P(RED)) or rr(cv,x+8,1050,38,70,16,P('#FFFFFF',.35)) for x in(110,176)]; rr(cv,900,300,150,170,18,P('#B5794C')); cv.drawCircle(975,385,52,P('#FFFFFF')); cv.drawCircle(975,385,38,P('#8FD0F0')); u=eio(pr(t,0,.36)); b=math.exp(-max(0,t-.36)*7)*math.sin(max(0,t-.36)*26)*.05; cov=eo(pr(t,.62,1.05)); d=int(1+89*eio(pr(t,1.15,2.75))); bed_top(cv,t,1,cov,dy=lerp(-40,0,u),sc=lerp(1.9,1,u)*(1+b),eyes='open' if t<1.2 else 'half',mouth='smile' if t<1.9 else 'flat',look=(4*math.sin(t*3),0),over=t<.62)
    cv.restore()
    if t>1.15: k=(t-1.15)*4.2; night(cv,max(0,math.sin(k*math.pi))**.7*(t<2.8))
    if .3<t<.8: z=pr(t,.36,.8); [cv.drawCircle(540+math.cos(i*.7)*(230+260*z),740+math.sin(i*.7)*(330+300*z),26*(1-z),P('#FFFFFF',.7*(1-z))) for i in range(9)]
    hud(cv,"DAY",str(d),t,'#FFFFFF' if t>1 else INK,at=.5,size=150)
def man_side(cv,t,shirt='#4F8AC2',eyes=1):
    """adult volunteer lying on his back, head left. origin = middle of the mattress"""
    cv.drawLine(40,-34,190,-32,P('#3A4766',stroke=54)); cv.drawLine(190,-34,320,-32,P('#3A4766',stroke=48)); rr(cv,318,-92,34,70,12,P('#F4F1E6')); rr(cv,-170,-86,230,80,36,P(shirt)); cv.drawLine(-90,-70,20,-50,P(mix(shirt,'#000000',.18),stroke=34)); cv.drawCircle(36,-48,19,P(SK)); cv.drawCircle(-228,-66,58,P(SK)); cv.drawArc(R(-292,-128,120,124),120,160,True,P('#5A3A24')); cv.drawArc(R(-268,-70,96,60),20,70,False,P('#7A5236',stroke=22)); cv.drawCircle(-214,-98,6,P('#111111')) if eyes else cv.drawLine(-222,-100,-206,-98,P('#111111',stroke=6)); cv.drawCircle(-190,-118,0,P(SK))
def lab(cv,t):
    cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),['#CDE6F2','#EAF5F8']))); [cv.drawLine(x,0,x,1120,P('#A9CADB',.7,stroke=4)) for x in range(90,W,225)]; [cv.drawLine(0,y,W,y,P('#A9CADB',.7,stroke=4)) for y in(560,840)]; cv.drawRect(R(0,1120,W,900),P(shader=lin((0,1120),(0,1700),['#9DB9C6','#5E7C8C'])))
def s_nasa(cv,t):
    u=t-g("H2"); lab(cv,t); cv.save(); cv.translate(540,950); a=-6*eio(pr(u,.5,1.1)); [cv.drawLine(x,20,x,186,P('#6F8794',stroke=20)) for x in(-290,290)]; [cv.drawCircle(x,192,24,P('#3E4F5A')) for x in(-290,290)]; cv.save(); cv.rotate(a); rr(cv,-400,0,800,34,12,P('#8FA3AF')); rr(cv,-390,-22,780,40,18,P('#FFFFFF')); rr(cv,-370,-44,170,40,18,P('#DDE8EE')); man_side(cv,t); cv.restore()
    p=pr(u,1.0,1.3); cv.drawLine(-380,46,380,46,P('#E8503F',.7*p,stroke=4)); text(cv,"6° TILT",0,110,'bc9',66,RED,p,'c'); cv.restore()
    # laptop on an arm
    cv.drawLine(400,320 if 0 else 430,400,640,P('#6F8794',stroke=12)); cv.save(); cv.translate(400,690); cv.rotate(12); rr(cv,-110,-60,220,140,12,P('#2B3440')); rr(cv,-96,-48,192,112,6,P('#7FD0F0' if int(t*2)%2 else '#8FE0C0')); cv.restore(); 
    v=int(18000*eo(pr(u,.9,2.7))); hud(cv,"NASA PAID",f"${v:,}",t,INK,at=g("H2")); p=pr(u,2.6,2.9); text(cv,"DAYS IN BED",1000,172,'bc7',44,INK,.8*p,'r',track=4); text(cv,"70",1000,310,'bc9',160,RED,p,'r')
    for i in range(16): q=random.Random(i); y=((t-g("H2")-.9)*q.uniform(500,800)+q.random()*300)-200; (u>.9) and cv.drawCircle(q.uniform(620,1040),y if y<930 else -99,24,P('#F2B92E')) or 0
def s_spine(cv,t):
    u=t-g("A1"); k=eio(pr(u,1.2,3.3)); cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1200,['#1F4668','#0E2440','#060F20']))); [cv.drawLine(0,y,W,y,P(MINT,.07,stroke=2)) for y in range(0,H,60)]; [cv.drawLine(x,0,x,H,P(MINT,.07,stroke=2)) for x in range(0,W,60)]; ex_=60*k; top=430-ex_
    cv.drawOval(R(440,top,200,220),P(MINT,.14)); cv.drawOval(R(440,top,200,220),P(MINT,.8,stroke=8)); [cv.drawCircle(540+q*36,top+104,11,P(MINT)) for q in(-1,1)]; cv.drawPath(poly([(504,top+158),(522,top+150),(540,top+158),(558,top+150),(576,top+158)],False),P(MINT,stroke=7)); b=skia.Path(); b.moveTo(420,top+250); b.quadTo(540,top+215,660,top+250); b.lineTo(690,1010); b.quadTo(540,1040,390,1010); b.close(); cv.drawPath(b,P(MINT,.10)); cv.drawPath(b,P(MINT,.6,stroke=8)); [cv.drawLine(540+q*70,1010,540+q*86,1230,P(MINT,.35,stroke=60)) for q in(-1,1)]
    n=11; y0,y1=top+240,1000; hot=.5+.5*math.sin(t*9)
    for i in range(n): y=lerp(y0,y1,i/(n-1)); rr(cv,540-46,y-22,92,40,14,P('#F4F8FF')); [cv.drawLine(540+q*44,y,540+q*70,y+10,P('#F4F8FF',stroke=13)) for q in(-1,1)]; i<n-1 and rr(cv,540-34,y+20,68,(y1-y0)/(n-1)-44,8,P(mix('#FF8A6A','#FF5A3C',hot),.9))
    u<1.8 and [cv.drawPath(poly([(730+i*44,900-30+i%2*20),(760+i*44,870),(750+i*44,840)],False),P('#FF6A4A',hot,stroke=11)) for i in range(2)]
    # tape
    x=880; rr(cv,x-34,360,68,890,10,P('#FFD94A')); [cv.drawLine(x-34,1240-i*30,x-34+(40 if i%4==0 else 22),1240-i*30,P(INK,stroke=5)) for i in range(29)]; cv.drawLine(x-90,top,x+50,top,P('#FFFFFF',stroke=9)); cv.drawPath(poly([(x-128,top-20),(x-90,top),(x-128,top+20)]),P('#FFFFFF')); hud(cv,"YOUR BACK","OUCH" if u<1.7 else "STRETCHING",t,'#FF8A6A' if u<1.7 else MINT,at=g("A1"))
def bird(cv,x,y,s,t):
    cv.save(); cv.translate(x,y); cv.scale(s,s); [cv.drawPath(poly([(q*12,-90),(q*16,-40),(q*10,0)],False),P('#E98A2E',stroke=7)) or cv.drawPath(poly([(q*10-18,4),(q*10,0),(q*10+20,4)],False),P('#E98A2E',stroke=7)) for q in(-1,1)]; cv.drawOval(R(-70,-200,140,124),P('#F27AA0')); cv.drawPath(poly([(-60,-150),(-130,-180),(-116,-130)]),P('#D85A84')); cv.drawOval(R(-40,-176,76,64),P('#D85A84')); n=skia.Path(); n.moveTo(50,-160); n.cubicTo(110,-200,40,-270,84,-300); cv.drawPath(n,P('#F27AA0',stroke=26)); cv.drawCircle(88,-304,27,P('#F27AA0')); cv.drawPath(poly([(108,-312),(150,-290),(108,-290)]),P('#2B2540')); cv.drawCircle(94,-310,5,P('#111111')); cv.restore()
def s_puffy(cv,t):
    u=t-g("A2"); p=eio(pr(u,.2,1.3)); l=eio(pr(u,1.35,2.4)); cv.drawRect(R(0,0,W,H),P(shader=rad((540,760),1200,['#FFE1EC','#F9B7CE','#D9789C']))); cv.drawOval(R(150,1130,560,60),P('#000000',.15,blur=12)); x=430; y=1160; w=lerp(52,13,l)
    for q in(-1,1): cv.drawLine(x+q*48,y-190,x+q*48,y-22,P(NV if l<.98 else NV,stroke=w)); cv.drawPath(poly([(x+q*48-(20+10*l),y),(x+q*48,y-14),(x+q*48+22+10*l,y)],False),P('#8A3B22',stroke=lerp(34,13,l)))
    b=skia.Path(); b.moveTo(x-84,y-450); b.cubicTo(x-120,y-380,x-130,y-260,x-136,y-180); b.quadTo(x,y-150,x+136,y-180); b.cubicTo(x+130,y-260,x+120,y-380,x+84,y-450); b.close(); cv.drawPath(b,P(Y)); cv.drawLine(x,y-450,x,y-168,P(YD,stroke=7)); [cv.drawLine(x+q*96,y-420,x+q*140,y-260,P(Y if q<0 else YD,stroke=50)) or cv.drawCircle(x+q*143,y-236,24,P(SK)) for q in(-1,1)]; wob=1+.02*math.sin(t*9)*p; head_top(cv,x,y-520-40*p,(1.35+.42*p)*wob,t,'open',(5*math.sin(t*2),0),p,'flat' if u<1.4 else 'o')
    for i in range(5): z=(t*.8+i/5)%1; cv.drawPath(poly([(x-250+i*0-14,y-120-z*380+16),(x-250,y-120-z*380),(x-236,y-120-z*380+16)],False),P(RED,math.sin(z*math.pi)*(1-pr(u,2.6,3)),stroke=9)); 
    b_=back(pr(u,3.7,4.0)); 
    if b_>0: bird(cv,860,1162+300*(1-min(1,b_)),1.25,t)
    hud(cv,"SCIENTISTS CALL IT","PUFFY HEAD" if u<4.55 else "BIRD LEGS",t,'#7A2446',at=g("A2")+2.6 if 0 else g("A2"),size=128)
def ic_muscle(cv): q=skia.Path(); q.moveTo(-80,60); q.cubicTo(-90,-10,-60,-70,-20,-80); q.lineTo(10,-60); q.cubicTo(-10,-40,-20,-20,-16,0); q.cubicTo(20,-40,80,-20,84,30); q.cubicTo(60,80,-40,90,-80,60); q.close(); cv.drawPath(q,P('#F0A07C')); cv.drawPath(q,P('#B5573A',stroke=8)); cv.drawArc(R(-10,-10,70,50),190,120,False,P('#B5573A',stroke=7))
def ic_bone(cv): cv.drawLine(-60,40,60,-40,P('#FBF6EC',stroke=38)); [cv.drawCircle(x,y,27,P('#FBF6EC')) for x,y in((-78,30),(-58,62),(78,-30),(58,-62))]
def ic_blood(cv): q=skia.Path(); q.moveTo(0,-90); q.cubicTo(30,-30,66,0,66,34); q.cubicTo(66,100,-66,100,-66,34); q.cubicTo(-66,0,-30,-30,0,-90); q.close(); cv.drawPath(q,P('#E23B3B')); cv.drawOval(R(-40,10,26,46),P('#ffffff',.5))
def s_throw(cv,t):
    u=t-g("B1"); fl_top(cv,t,'#D9CFF0'); cv.drawRect(R(0,0,W,H),P('#6A5AA8',.16)); cv.save(); cv.translate(-130,150); cv.scale(.86,.86); bed_top(cv,t,1,1,eyes='half',look=(8,0),sheet='#7A68C4'); cv.restore()
    bx,by=890,1050; cv.drawCircle(bx+8,by+12,150,P('#000000',.2,blur=16)); cv.drawCircle(bx,by,146,P('#7C8794')); cv.drawCircle(bx,by,120,P('#2A3038')); cv.drawCircle(bx,by,146,P('#A9B4C0',stroke=12))
    A=[(2.15,ic_muscle,"MUSCLE"),(2.95,ic_bone,"BONE"),(3.65,ic_blood,"BLOOD")]
    for i,(a,fn,lb) in enumerate(A):
        p=pr(u,a,a+.75); 
        if p<=0: continue
        if p<1: x=lerp(420,bx,p); y=lerp(800,by,p)-300*math.sin(p*math.pi); s=1.2+.6*math.sin(p*math.pi); cv.save(); cv.translate(x,y); cv.rotate(p*400); cv.scale(s*(1-.5*pr(p,.8,1)),s*(1-.5*pr(p,.8,1))); fn(cv); cv.restore()
        else: cv.save(); c=skia.Path(); c.addCircle(bx,by,118); cv.clipPath(c,True); cv.translate(bx-50+i*50,by-30+(i%2)*50); cv.rotate(400+i*40); cv.scale(.8,.8); fn(cv); cv.restore()
        z=pr(u,a,a+.2)*(1-pr(u,a+.75,a+1.0)); text(cv,lb,890,1290-40,'bc9',84,'#FFFFFF',z,'c',sh=12)
    hud(cv,"YOUR BODY","CLEANING UP",t,INK,at=g("B1"),size=120); p=pr(u,4.7,5.0); text(cv,"NASA GUY'S BLOOD",1000,420,'bc7',44,INK,.9*p,'r',track=3); text(cv,f"-{int(20*eo(pr(u,4.8,5.9)))}%",1000,560,'bc9',160,'#C8282E',p,'r')
def heart(cv,x,y,s,c='#E8404A'):
    cv.save(); cv.translate(x,y); cv.scale(s,s); q=skia.Path(); q.moveTo(0,150); q.cubicTo(-220,0,-190,-170,-80,-160); q.cubicTo(-30,-156,-6,-120,0,-96); q.cubicTo(6,-120,30,-156,80,-160); q.cubicTo(190,-170,220,0,0,150); q.close(); cv.drawPath(q,P(shader=lin((-150,-150),(150,150),[mix(c,'#ffffff',.18),mix(c,'#000000',.2)]))); cv.drawOval(R(-124,-120,60,44),P('#ffffff',.5)); cv.restore()
def s_heart(cv,t):
    u=t-g("B2"); k=eio(pr(u,.4,2.4)); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),['#5CC8E8','#C8F0F2']))); cv.drawCircle(860,360,90,P('#FFE27A')); glow(cv,860,360,260,'#FFD34D',.6); cv.drawRect(R(0,930,W,240),P('#3FA6CC')); [cv.drawArc(R((i*190+t*30)%1300-150,950+i%3*50,110,26),190,160,False,P('#ffffff',.6,stroke=7)) for i in range(9)]; cv.drawRect(R(0,1110,W,900),P(shader=lin((0,1110),(0,1700),['#F6DDA2','#D9B06A'])))
    for x,d in((150,1),(930,-1)): p=skia.Path(); p.moveTo(x,1180); p.quadTo(x+d*20,860,x+d*70,600); cv.drawPath(p,P('#9A6A3E',stroke=36)); [cv.drawPath(poly([(x+d*70,600),(x+d*70+math.cos(a)*110,600+math.sin(a)*70-30),(x+d*70+math.cos(a)*200,600+math.sin(a)*130+34)]),P(['#3F9A5A','#4FB36C'][i%2])) for i,a in enumerate((-2.9,-2.2,-1.5,-.8,-.2,.4,2.7))]
    sw=16*math.sin(t*1.6); h=skia.Path(); h.moveTo(200,760); h.cubicTo(340,1080+sw,740,1080-sw,880,760); s=lerp(1.35,.72,k)*(1+.04*max(0,math.sin(t*lerp(9,4,k)))); yb=1000-140*s; cv.save(); cv.translate(540+sw,yb); cv.rotate(sw*.3); heart(cv,0,0,s); [rr(cv,q*62*s-52*s,-60*s,104*s,60*s,20*s,P('#15131C')) for q in(-1,1)]; cv.drawLine(-20*s,-40*s,20*s,-40*s,P('#15131C',stroke=12*s)); cv.drawArc(R(-36*s,10*s,72*s,44*s),20,140,False,P('#7A1420',stroke=9*s)); cv.restore(); cv.drawPath(h,P('#F4F1E6',stroke=16)); [cv.drawLine(300+i*48,850+math.sin((i+1)/11*math.pi)*105,300+i*48,872+math.sin((i+1)/11*math.pi)*120,P('#F4F1E6',.9,stroke=5)) for i in range(11)]
    cv.drawPath(poly([(690,880),(770,880),(744,980),(716,980)]),P('#FFB23C')); cv.drawLine(730,880,760,810,P(RED,stroke=8)); hud(cv,"YOUR HEART","ON VACATION",t,'#0F4A66',at=g("B2"),size=124)
MC=['#D65A43','#4F8AC2','#5FAE62','#E0A23C','#9A6CC4']
def s_1966(cv,t):
    u=t-g("C1"); v=t-g("C2"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#E9D6A8','#B98F56']))); [cv.drawRect(R(x,0,60,1130),P('#D9B97C',.5)) for x in range(-20,W,130)]
    if v<-.05:
        cv.drawRect(R(0,1130,W,900),P('#8A6238'))
        for i in range(5):
            p=back(pr(u,.35+i*.13,.6+i*.13)); y=500+i*150; x=540+(1-min(p,1))*(900 if i%2 else -900); cv.save(); cv.translate(x,y); rr(cv,-330,-6,660,34,10,P('#6A4426')); [cv.drawLine(q*300,20,q*300,66,P('#6A4426',stroke=18)) for q in(-1,1)]; rr(cv,-350,-70,24,100,8,P('#6A4426')); rr(cv,-320,-26,640,30,12,P('#FFF8E8')); rr(cv,-310,-46,110,34,14,P('#FFFFFF')); cv.drawCircle(-225,-66,37,P(SK)); cv.drawArc(R(-266,-107,80,80),130,160,True,P(['#3f2015','#C98A3A','#1f1512','#7A4A2C','#B5451F'][i])); cv.drawArc(R(-232,-82,18,10),10,160,False,P('#3f2015',stroke=5)); b=skia.Path(); b.moveTo(-190,-20); b.cubicTo(-150,-92-4*math.sin(t*2+i),60,-84,310,-34); b.lineTo(310,-14); b.lineTo(-190,-14); b.close(); cv.drawPath(b,P(MC[i])); text(cv,"Z",-160+20*math.sin(t+i),-110-((t*40+i*30)%40),'bc9',50,'#FFFFFF',.9,sh=6); cv.restore()
        hud(cv,"DALLAS, TEXAS","1966",t,'#5A3416',at=g("C1")); p=pr(u,3.0,3.3); text(cv,"DAYS IN BED",1000,172,'bc7',44,'#5A3416',.9*p,'r',track=4); text(cv,str(int(21*eo(pr(u,3.0,4.6)))),1000,310,'bc9',160,RED,p,'r')
    else:
        base=560; cv.drawLine(120,base,960,base,P('#5A3416',stroke=9)); text(cv,"FITNESS LOST",540,460,'bc9',110,'#5A3416',1,'c')
        for x,n,c,at,l1,l2 in((330,27,RED,.35,"3 WEEKS","IN BED"),(750,12,'#5F9A8A',1.35,"30 YEARS","OF AGING")): k=eo(pr(v,at,at+.9)); hh=n*20*k; rr(cv,x-120,base,240,hh,10,P(c)); text(cv,f"-{int(round(n*k))}%",x,base+hh+100 if hh>10 else base+90,'bc9',116,c,pr(v,at,at+.2),'c'); a=pr(v,at,at+.25); text(cv,l1+" "+l2,x,base-24,'bc9',58,'#5A3416',a,'c')
        person(cv,750,1210,190,'front',t,look=-1) if 0 else None
def fluid(cv,x,y,h,lv,t,tilt=0):
    """see-through kid with a blood level inside"""
    s=h/100; b=skia.Path(); b.addOval(R(x-14*s,y-99*s,28*s,31*s)); c=skia.Path(); c.moveTo(x-15*s,y-72*s); c.cubicTo(x-21*s,y-70*s,x-22*s,y-40*s,x-24*s,y-24*s); c.lineTo(x-15*s,y-22*s); c.lineTo(x-15*s,y); c.lineTo(x-3*s,y); c.lineTo(x-3*s,y-21*s); c.lineTo(x+3*s,y-21*s); c.lineTo(x+3*s,y); c.lineTo(x+15*s,y); c.lineTo(x+15*s,y-22*s); c.lineTo(x+24*s,y-24*s); c.cubicTo(x+22*s,y-40*s,x+21*s,y-70*s,x+15*s,y-72*s); c.close(); u=skia.Op(b,c,skia.PathOp.kUnion_PathOp); person(cv,x,y,h,'front',t); cv.drawPath(u,P('#FFFFFF',.38)); cv.save(); cv.clipPath(u,True); q=skia.Path(); yy=y-99*s*lv; q.moveTo(x-200,yy); [q.lineTo(X,yy+9*math.sin(X/30+t*7)) for X in range(int(x-200),int(x+220),12)]; q.lineTo(x+220,y+20); q.lineTo(x-200,y+20); q.close(); cv.drawPath(q,P(shader=lin((0,yy),(0,y),[ci('#F0605A',.62),ci('#C8202C',.85)]))); [cv.drawCircle(x-120+(i*53)%240,y-((t*-90+i*71)%(99*s*max(.1,lv))),9,P('#FF9A90',.8)) for i in range(14)]; cv.restore(); cv.drawPath(u,P('#FFFFFF',.9,stroke=7))
def s_stand(cv,t):
    u=t-g("D1"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,1150),['#FFE9B8','#FFC98A']))); [cv.drawPath(poly([(760+i*70,-20),(840+i*70,-20),(420+i*150,1150),(180+i*150,1150)]),P('#FFFFFF',.18)) for i in range(3)]; cv.drawRect(R(0,1150,W,900),P(shader=lin((0,1150),(0,1700),['#C98A54','#7E4E2C']))); up=eio(pr(u,.75,1.55)); lv=lerp(1.0,.42,eio(pr(u,1.9,3.6))); 
    rr(cv,-200,1020,830,140,30,P('#9A623C')); rr(cv,-200,945,810,100,40,P('#FFFFFF')); rr(cv,-60,890,190,80,34,P('#EEF2FA')); q=skia.Path(); q.moveTo(330,955); q.quadTo(480,905,600,955); q.lineTo(612,1050); q.lineTo(330,1050); q.close(); cv.drawPath(q,P('#5B8FD0')); cv.save(); cv.translate(lerp(690,810,up),1170-lerp(320,0,up)); cv.rotate(lerp(-86,0,up)+pr(u,2.6,4)*4*math.sin(t*6)); fluid(cv,0,0,650,lv,t); cv.restore()
    if u>2.0: [cv.drawPath(poly([(540-30,560+i*90+20*math.sin(t*6)),(540,596+i*90+20*math.sin(t*6)),(570,560+i*90+20*math.sin(t*6))],False),P('#C8282E',stroke=17)) for i in range(3)]
    p=back(pr(u,2.9,3.2)); p>0 and [ (cv.save(),cv.translate(810+math.cos(t*4+i*2.1)*130,560+math.sin(t*4+i*2.1)*34),cv.drawPath(poly([(math.sin(k*math.pi/5)*(26 if k%2==0 else 11),-math.cos(k*math.pi/5)*(26 if k%2==0 else 11)) for k in range(10)]),P('#FFFFFF')),cv.restore()) for i in range(3)]
    hud(cv,"DAY","90",t,'#7A3E12',at=g("D1"),size=150)
def s_eight(cv,t):
    u=t-g("D2"); lab(cv,t); mn=8*eio(pr(u,.4,2.1)); dn=eio(pr(u,2.45,3.05)); pul=lerp(150,70,dn); rr(cv,120,1080,560,70,16,P('#6F8794')); cv.save(); cv.translate(400,1090); cv.rotate(-3); rr(cv,-150,-660,300,680,24,P('#8FA3AF')); rr(cv,-134,-646,268,652,18,P('#FFFFFF')); s=1; sl=60*dn; cv.translate(4*math.sin(t*40)*pr(u,1,2.4)*(1-dn),sl); [cv.drawPath(poly([(q*40,-300),(q*(48+46*dn),-160+30*dn),(q*44,-20-sl*.6)],False),P('#3A4766',stroke=62)) for q in(-1,1)]; [rr(cv,q*44-34,-34-sl*.6,68,34,12,P('#F4F1E6')) for q in(-1,1)]; rr(cv,-88,-500,176,230,44,P('#4F8AC2')); [cv.drawLine(q*92,-470,q*(116),-300,P('#3F75A8',stroke=44)) for q in(-1,1)]; cv.save(); cv.translate(0,-560); cv.rotate(34*dn); cv.drawCircle(0,0,66,P(mix(SK,'#CFE0D0',.5*pr(u,1.2,2.6)))); cv.drawArc(R(-70,-74,140,120),180,180,True,P('#5A3A24')); cv.drawArc(R(-46,-10,92,64),10,160,False,P('#7A5236',stroke=20)); [cv.drawCircle(q*24,-4,7,P('#111111')) if dn<.4 else cv.drawArc(R(q*24-13,-10,26,14),10,160,False,P('#111111',stroke=6)) for q in(-1,1)]; cv.restore(); cv.restore(); [rr(cv,258,y,290,26,8,P('#E8A23C')) for y in(700,930)]
    rr(cv,690,560,340,270,24,P('#1A2430')); rr(cv,708,578,304,176,12,P('#07110F')); q=skia.Path(); 
    for X in range(0,300,5): ph=((X/300*3.2*(pul/100))+t*pul/60)%1; v=-70*math.exp(-((ph-.3)/.03)**2)+26*math.exp(-((ph-.37)/.03)**2)-12*math.exp(-((ph-.62)/.07)**2); (q.moveTo if X==0 else q.lineTo)(710+X,680+v)
    cv.drawPath(q,P('#7CF0A0' if dn<.3 else '#FF6A5A',stroke=6)); text(cv,f"PULSE {int(pul)}",860,808,'bc9',62,'#FFFFFF' if dn<.3 else '#FF6A5A',1,'c'); hud(cv,"STANDING FOR",f"{int(mn)}:{int(mn%1*60):02d}",t,INK if dn<.3 else RED,at=g("D2"))
def s_gym(cv,t):
    u=t-g("E1"); cv.drawRect(R(0,0,W,H),P(shader=lin((0,0),(0,H),['#8FE0C4','#3FA58C']))); [cv.drawPath(poly([(540,1700),(540+2200*math.cos(a+t*.1),1700+2200*math.sin(a+t*.1)),(540+2200*math.cos(a+.13+t*.1),1700+2200*math.sin(a+.13+t*.1))]),P('#ffffff',.12)) for a in[-math.pi+i*math.pi/9 for i in range(10)]]
    for i in range(5):
        x=170+(i%3)*330+(165 if i>2 else 0); y=790+(i//3)*370; ph=t*11+i*1.3; p=back(pr(u,.15+i*.1,.4+i*.1)); cv.save(); cv.translate(x,y); cv.scale(p*1.12,p*1.12); rr(cv,-120,0,240,30,12,P('#2A4A44')); cv.drawLine(104,10,128,-170,P('#2A4A44',stroke=14)); cv.drawLine(90,-170,140,-170,P('#2A4A44',stroke=16)); [cv.drawRect(R(-110+((k*60-t*300)%220),6,24,8),P('#7FBFB0')) for k in range(4)]; bo=abs(math.sin(ph))*12
        for q in(0,1): a=math.sin(ph+q*math.pi); kx,ky=26*a+8,-62-bo; fx=kx+20*math.sin(ph+q*math.pi-1.2)-10; fy=min(-8,ky+50-18*max(0,math.sin(ph+q*math.pi-1.4))); cv.drawPath(poly([(0,-110-bo),(kx,ky),(fx,fy)],False),P('#26364A' if q else '#1A2636',stroke=22)); cv.drawLine(fx,fy,fx+16,fy,P('#FFFFFF',stroke=13))
        cv.drawLine(0,-190-bo,6,-112-bo,P(MC[i],stroke=52)); a=math.sin(ph); cv.drawPath(poly([(2,-196-bo),(26*a-6,-156-bo),(34*a+22,-172-bo)],False),P(mix(MC[i],'#000000',.2),stroke=18)); cv.drawCircle(12,-250-bo,32,P(SK)); cv.drawArc(R(-24,-286-bo,72,66),150,170,True,P(['#3f2015','#C98A3A','#1f1512','#7A4A2C','#B5451F'][i])); rr(cv,-20,-268-bo,66,11,4,P('#FFFFFF')); cv.drawCircle(28,-248-bo,4,P('#111111')); [cv.drawCircle(-30-20*((t*2+k*.3)%1),-260-bo+30*((t*2+k*.3)%1),6,P('#D8F4FF',1-((t*2+k*.3)%1))) for k in range(3)]; cv.restore()
        z=back(pr(u,3.0+i*.08,3.2+i*.08)); z>0 and cv.drawPath(poly([(x-34*z,y-360),(x-8*z,y-332),(x+46*z,y-396)],False),P('#FFFFFF',stroke=18))
    hud(cv,"WEEK",str(int(1+7*eio(pr(u,.6,2.6)))),t,'#0F4A3C',at=g("E1"),size=150); p=pr(u,2.9,3.2); text(cv,"DAMAGE",1000,172,'bc7',44,'#0F4A3C',.9*p,'r',track=4); text(cv,"GONE",1000,300,'bc9',140,'#0F4A3C',p,'r')
def s_out(cv,t):
    u=t-g("E2"); v=t-g("E3"); fl_top(cv,t); shrink(cv); cv.drawPath(poly([(1100,200),(1100,760),(300,1500),(-20,1500),(-20,1100)]),P('#FFF3C0',.35)); [rr(cv,x,1010,54,120,26,P(RED)) or rr(cv,x+8,1050,38,70,16,P('#FFFFFF',.35)) for x in(110,176)]; rr(cv,900,300,150,170,18,P('#B5794C')); j=7*math.sin(t*70)*(u>.9)*(v<.05); cv.save(); cv.translate(975+j,385); cv.drawCircle(0,0,58,P(RED)); cv.drawCircle(0,0,44,P('#FFF8E6')); cv.drawLine(0,0,0,-28,P(INK,stroke=7)); cv.drawLine(0,0,18,10,P(INK,stroke=7)); cv.restore()
    if v<-.1:
        lg=eio(pr(u,.7,1.3))*(1-eio(pr(u,1.8,2.1))); bed_top(cv,t,1,lerp(.62,.45,lg),eyes='open' if u<1.7 else 'half',look=(lerp(0,-9,pr(u,.5,.8)),6*pr(u,.5,.8)),mouth='flat',leg=lg)
        if u>.9: [cv.drawArc(R(975-r,385-r,2*r,2*r),a,50,False,P(RED,.9,stroke=11)) for r in(84,108) for a in(-160,-70)]
        cv.restore(); hud(cv,"FLOOR","NOPE" if u>1.3 else "COLD?",t,INK,at=g("E2"))
    else:
        hd=eo(pr(v,.0,.35)); night(cv,0); bed_top(cv,t,1,lerp(.62,1,hd),eyes='closed',hide=hd); 
        cv.restore(); [text(cv,"Z",620+i*70,430-i*76-10*math.sin(t*3+i),'bc9',90+i*26,INK,pr(v,.5+i*.2,.65+i*.2)) for i in range(3)]; hud(cv,"DAY","91",t,INK,at=g("E3")+.2,size=150); z=pr(t,END-.22,END); z>0 and night(cv,z*1.5)
def draw(cv,t,f):
    cv.clear(skia.ColorBLACK); L=[("H2",s_in),("A1",s_nasa),("A2",s_spine),("B1",s_puffy),("B2",s_throw),("C1",s_heart),("D1",s_1966),("D2",s_stand),("E1",s_eight),("E2",s_gym)]
    for k,fn in L:
        if t<g(k)-.05: fn(cv,t); break
    else: s_out(cv,t)
    finish(cv,f,v=.30,g=.12); draw_caps(cv,t,C,None)
if __name__=="__main__": main(EP,draw,END)
