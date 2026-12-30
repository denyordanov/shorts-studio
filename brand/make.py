import sys; sys.path[:0]=["."]
from kit import *
INKB='#3f2015'
def kid(cv,glint=True):
    # centered at 0,0, head about 760 tall
    q=skia.Path(); q.moveTo(-560,900); q.cubicTo(-500,430,-300,345,0,345); q.cubicTo(300,345,500,430,560,900); q.close(); cv.drawPath(q,P(YD))
    cv.drawPath(poly([(-150,352),(0,520),(150,352)]),P('#C98508'))
    hd=skia.Path(); hd.moveTo(0,-455); hd.cubicTo(250,-440,345,-190,330,40); hd.cubicTo(318,250,180,385,0,385); hd.cubicTo(-180,385,-318,250,-330,40); hd.cubicTo(-345,-190,-250,-440,0,-455); hd.close()
    cv.drawPath(hd,P(Y)); cv.save(); cv.clipPath(hd,True); cv.drawOval(R(120,-560,460,1040),P(YD,.6)); cv.drawPath(poly([(-250,-250),(-190,-340),(-120,-390)],False),P(YL,.95,stroke=26)); cv.restore()
    cv.drawOval(R(-236,-300,472,600),P('#2b1510')); f=skia.Path(); f.addOval(R(-206,-232,412,506)); cv.drawPath(f,P(shader=lin((-200,0),(200,0),['#F7C19A','#D98F66'])))
    cv.save(); cv.clipPath(f,True); cv.drawOval(R(-240,-330,480,190),P('#2b1510',.28,blur=16)); cv.restore()
    h=skia.Path(); h.moveTo(-212,-70); h.cubicTo(-215,-230,-110,-296,10,-292); h.cubicTo(130,-290,216,-220,212,-70); h.cubicTo(180,-120,150,-165,118,-188); h.cubicTo(100,-150,60,-128,20,-140); h.cubicTo(30,-160,34,-175,30,-190); h.cubicTo(-30,-130,-150,-140,-212,-70); h.close(); cv.drawPath(h,P(INKB))
    for s in(-1,1):
        x=s*92; cv.drawOval(R(x-64,-62,128,122),P('#FFFDF6')); cv.drawCircle(x+12,-8,40,P('#1f6f78')); cv.drawCircle(x+12,-8,21,P('#0a0a0a')); cv.drawCircle(x+27,-24,12,P('#ffffff')); cv.drawArc(R(x-68,-68,136,130),198,144,False,P(INKB,stroke=13))
    cv.drawPath(poly([(-148,-92),(-98,-108),(-44,-98)],False),P(INKB,stroke=20)); cv.drawPath(poly([(46,-122),(100,-148),(152,-126)],False),P(INKB,stroke=20))
    cv.drawArc(R(-14,40,40,36),20,140,False,P('#B06A47',stroke=11)); m=skia.Path(); m.moveTo(-58,146); m.quadTo(20,176,74,122); cv.drawPath(m,P('#6b2a20',stroke=15))
    for s in(-1,1): cv.drawOval(R(s*142-34,62,68,40),P('#E8745A',.30,blur=9))
def stars(cv,w,h,n,seed):
    q=random.Random(seed)
    for _ in range(n): cv.drawCircle(q.uniform(0,w),q.uniform(0,h),q.uniform(1.5,5),P('#ffffff',q.uniform(.35,.95)))
def pfp():
    s=skia.Surface(1024,1024); cv=s.getCanvas(); cv.drawRect(R(0,0,1024,1024),P(shader=rad((512,440),760,['#1F8A8C','#12395c','#0a1433'],[0,.55,1]))); stars(cv,1024,1024,70,4)
    cv.save(); cv.translate(512,528); cv.scale(.98,.98); kid(cv); cv.restore(); s.makeImageSnapshot().save("brand/pfp.png",skia.kPNG)
def banner():
    w,h=2560,1440; s=skia.Surface(w,h); cv=s.getCanvas(); cv.drawRect(R(0,0,w,h),P(shader=lin((0,0),(0,h),['#070d24','#12395c','#1F8A8C'],[0,.55,1]))); stars(cv,w,900,260,9)
    q=random.Random(3)
    for L,(c,b,hh) in enumerate((('#15436a',940,330),('#0d2b4a',980,240),('#08182f',1030,150))):
        x=-20
        while x<w:
            bw=q.randint(70,150); bh=hh*q.uniform(.45,1); cv.drawRect(R(x,b-bh,bw,1440),P(c))
            for _ in range(int(bh/22)): 
                if q.random()<.16: cv.drawRect(R(x+q.uniform(10,bw-20),b-bh+q.uniform(12,max(14,bh-20)),9,13),P('#FFCB62',.9))
            x+=bw+q.randint(0,10)
    cv.drawRect(R(700,380,1700,760),P('#050b1c',.62,blur=110))
    cv.save(); cv.translate(700,725); cv.scale(.44,.44); kid(cv); cv.restore()
    cv.drawRect(R(0,1000,w,440),P('#060f1f')); cv.drawRect(R(0,1000,w,7),P('#1F8A8C',.7))
    text(cv,"YELLOW COAT THEORY",915,740,'bc9',128,Y,sh=14); text(cv,"WHAT WOULD HAPPEN TO YOU?",918,822,'bc7',62,'#FFFFFF',.95,track=5,sh=8)
    s.makeImageSnapshot().save("brand/banner.png",skia.kPNG)
pfp(); banner()
a=skia.Image.open("brand/pfp.png"); b=skia.Image.open("brand/banner.png"); s=skia.Surface(1700,820); cv=s.getCanvas(); cv.clear(skia.ColorWHITE); o=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); x=10
for d in(560,176,98,48): cv.save(); p=skia.Path(); p.addOval(R(x,10,d,d)); cv.clipPath(p,True); cv.drawImageRect(a,R(x,10,d,d),o); cv.restore(); x+=d+20
cv.drawImageRect(b,R(980,60,700,394),o); cv.drawImageRect(b,skia.Rect.MakeLTRB(507,508,2053,933),R(600,480,1080,297),o); s.makeImageSnapshot().save("build/brand.png",skia.kPNG)
