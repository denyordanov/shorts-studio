"""Big close-up face of the raincoat kid."""
from kit import *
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
