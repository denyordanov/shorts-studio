"""Shared pieces for episodes: falling pose, still sheets, rendering, captions."""
import sys,json,importlib.util,subprocess
from kit import *
def load(ep):
    sp=importlib.util.spec_from_file_location("script_"+ep,f"episodes/{ep}/script.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    T=json.load(open(f"build/{ep}/t.json")); return m.S,T,build_caps(m.S,T)
def hud(cv,small,big,t=0,c='#FFFFFF',at=0,y=250,x=80,size=136):
    p=eo(pr(t,at,at+.25)); text(cv,small,x,y-78,'bc7',44,c,.8*p,track=5,sh=8); text(cv,big,x-(1-p)*60,y+50,'bc9',size,c,p,sh=14)
def faller(cv,x,y,h,t,rot=0,mood='scared',calm=0,dark=0,tint=None,hide=0):
    """raincoat kid in the air, seen from the front. calm 0 = flapping, 1 = floating"""
    s=h/100; cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); f=1-calm; w=math.sin(t*17)*f; m=lambda c: mix(c,tint or '#0b1020',dark)
    for sx in(-1,1):
        kx,ky=sx*(13+2*w),24; fx,fy=sx*(20+5*math.sin(t*13+sx)*f+3*calm),42-6*f*(sx*w)
        cv.drawPath(poly([(sx*7,6),(kx,ky),(fx,fy)],False),P(m(NV),stroke=11)); cv.drawLine(fx-3,fy+2,fx+sx*7,fy+1,P(m('#8A3B22'),stroke=8))
    q=skia.Path(); fl=5*w; q.moveTo(-14,-32); q.cubicTo(-22,-16,-30-fl,2,-31-fl,13-6*f); q.quadTo(-14,7+fl,0,13-2*fl); q.quadTo(14,7-fl,31+fl,13-6*f); q.cubicTo(30+fl,2,22,-16,14,-32); q.close(); cv.drawPath(q,P(m(Y))); cv.save(); cv.clipPath(q,True); cv.drawRect(R(5,-40,40,70),P(m(YD),.5)); cv.drawLine(0,-30,0,16,P(m(YD),stroke=1.2)); cv.restore()
    for sx in(-1,1):
        if sx==hide: continue
        ex,ey=sx*30,-30-8*f+3*w*sx; hx_,hy=sx*(43+2*w),-44*f-24*calm+4*math.sin(t*15+sx*2)*f+3*math.sin(t*2+sx)*calm
        cv.drawPath(poly([(sx*13,-26),(ex,ey),(hx_,hy)],False),P(m(Y if sx<0 else YD),stroke=10)); cv.drawCircle(hx_,hy,4.6,P(m(SK)))
    cv.save(); cv.translate(0,-44); cv.drawOval(R(-17,-19,34,36),P(m(Y))); cv.save(); c=skia.Path(); c.addOval(R(-17,-19,34,36)); cv.clipPath(c,True); cv.drawOval(R(5,-22,24,42),P(m(YD),.5)); cv.restore()
    cv.drawOval(R(-12.5,-12,25,26),P(m('#3f2015'))); cv.drawOval(R(-11,-8,22,22),P(m(SK)))
    if mood=='out': [cv.drawArc(R(sx*4.8-3.4,-2.5,6.8,5),10,160,False,P(m('#3f2015'),stroke=1.5)) for sx in(-1,1)]
    for sx in(() if mood=='out' else (-1,1)): cv.drawOval(R(sx*4.6-3.6,-3.8,7.2,7.6),P(m('#ffffff'))); cv.drawCircle(sx*4.6+.5*math.sin(t*3),.2,1.7,P('#111111')); cv.drawLine(sx*4.6-3,-6.6-(sx*-1.0 if mood=='scared' else 0),sx*4.6+3,-6.6-(sx*1.0 if mood=='scared' else 0),P(m('#3f2015'),stroke=1.5))
    if mood=='scared': cv.drawOval(R(-3.2,6,6.4,5.4+w),P(m('#5a1d18')))
    elif mood in('wow','out'): cv.drawOval(R(-2,7,4,4),P(m('#5a1d18')))
    else: cv.drawArc(R(-4,3,8,7),20,140,False,P(m('#5a1d18'),stroke=1.4))
    cv.restore(); cv.restore()
def main(ep,draw,END,post=None):
    N=int(END*FPS)
    def frame(f):
        a=np.zeros((H,W,4),np.uint8); cv=skia.Surface(a).getCanvas(); draw(cv,f/FPS,f); return post(a,f/FPS) if post else a
    if sys.argv[1]=="n": print(N)
    elif sys.argv[1]=="still":
        ts=[float(x) for x in sys.argv[2:]]; ims=[skia.Image.fromarray(frame(int(x*FPS))) for x in ts]; c=6; rows=-(-len(ims)//c); s=skia.Surface(c*360,rows*640); cv=s.getCanvas()
        for i,m in enumerate(ims): cv.drawImageRect(m,R(i%c*360,i//c*640,360,640),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        s.makeImageSnapshot().save("build/sheet.png",skia.kPNG)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","9M","-bufsize","18M","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
