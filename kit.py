import skia, numpy as np, math, random
W,H,FPS=1080,1920,30
def hx(c,a=1.0):
    if isinstance(c,(tuple,list)): r,g,b=c[:3]
    else: c=c.lstrip('#'); r,g,b=[int(c[i:i+2],16) for i in (0,2,4)]
    return skia.Color4f(r/255,g/255,b/255,a)
def rgb(c): 
    if isinstance(c,(tuple,list)): return tuple(c[:3])
    c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def mix(a,b,t):
    a,b=rgb(a),rgb(b); t=max(0,min(1,t)); return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def cl(x,a=0,b=1): return max(a,min(b,x))
def pr(t,a,b): return cl((t-a)/max(1e-6,b-a))
def eo(x): x=cl(x); return 1-(1-x)**3
def eio(x): x=cl(x); return x*x*(3-2*x)
def back(x): x=cl(x); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,t): return a+(b-a)*t
def P(c='#000000',a=1.0,blur=0,stroke=0,cap=True,shader=None,blend=None):
    p=skia.Paint(AntiAlias=True); p.setColor4f(hx(c,cl(a)))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        if cap: p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if shader: p.setShader(shader)
    if blend is not None: p.setBlendMode(blend)
    return p
def ci(c,a=1.0): return hx(c,a).toColor()
def lin(p0,p1,cols,pos=None): return skia.GradientShader.MakeLinear([p0,p1],[c if isinstance(c,int) else ci(c) for c in cols],pos)
def rad(c,r,cols,pos=None): return skia.GradientShader.MakeRadial(c,r,[x if isinstance(x,int) else ci(x) for x in cols],pos)
R=skia.Rect.MakeXYWH
def rr(cv,x,y,w,h,r,p): cv.drawRoundRect(R(x,y,w,h),r,r,p)
def poly(pts,close=True):
    q=skia.Path(); q.moveTo(*pts[0]); [q.lineTo(*z) for z in pts[1:]]
    if close: q.close()
    return q
TF={k:skia.Typeface.MakeFromFile(f"fonts/{k}.ttf") for k in("anton","bc9","bc7")}
_f={}
def font(n,s):
    k=(n,round(s*2)/2)
    if k not in _f: f=skia.Font(TF[n],k[1]); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); _f[k]=f
    return _f[k]
def text(cv,s,x,y,n='bc9',size=60,c='#ffffff',a=1,al='l',sh=0,track=0):
    f=font(n,size); w=f.measureText(s)+track*(len(s)-1)
    if al=='c': x-=w/2
    if al=='r': x-=w
    def go(p,dx=0,dy=0):
        if not track: cv.drawString(s,x+dx,y+dy,f,p); return
        xx=x
        for ch in s: cv.drawString(ch,xx+dx,y+dy,f,p); xx+=f.measureText(ch)+track
    if sh: go(P('#000000',a*.55,blur=sh),0,sh*.5)
    go(P(c,a)); return w
def glow(cv,x,y,r,c,a): cv.drawCircle(x,y,r,P(c,1,shader=rad((x,y),r,[ci(c,a),ci(c,a*.35),ci(c,0)],[0,.4,1])))
# ---------------- the recurring character: yellow raincoat ----------------
Y='#FFC629'; YD='#E09A12'; YL='#FFE07A'; SK='#F0B48C'; NV='#1D2A38'
def person(cv,x,y,h,view='back',t=0,walk=0,look=0,dark=0,hold=False,a=1,sock=0):
    s=h/100; cv.save(); cv.translate(x,y); cv.scale(s,s)
    m=lambda c: mix(c,'#0b1020',dark)
    cv.drawOval(R(-24,-4,48,8),P('#000000',.35,blur=3))
    if view in('back','front'):
        for sx in(-1,1):
            dy=max(0,math.sin(t*8+ (0 if sx<0 else math.pi)))*4*walk
            rr(cv,sx*9-6,-34-dy,12,32,4,P(m(NV))); rr(cv,sx*9-7,-7-dy,14,8,3,P(m('#8A3B22'))) if sx!=sock else (rr(cv,sx*9-5.5,-15-dy,11,15.5,3,P(m('#F4F1E6'))),[cv.drawRect(R(sx*9-5.5,-12.5+i*4-dy,11,1.7),P(m('#E2553F'))) for i in(0,1)])
        q=skia.Path(); q.moveTo(-15,-72); q.cubicTo(-21,-70,-22,-40,-24,-24); q.quadTo(0,-19,24,-24); q.cubicTo(22,-40,21,-70,15,-72); q.close()
        cv.drawPath(q,P(m(Y)))
        cv.save(); cv.clipPath(q,True); cv.drawRect(R(6,-80,30,70),P(m(YD),.55)); cv.drawLine(0,-70,0,-20,P(m(YD),.9,stroke=1.2)); cv.restore()
        sw=math.sin(t*8)*3*walk
        for sx in(-1,1): cv.drawLine(sx*18,-66,sx*24,-40+sx*sw,P(m(Y if sx<0 else YD),stroke=9)); cv.drawCircle(sx*24,-35+sx*sw,3.6,P(m(SK)))
        cv.save(); cv.translate(look*1.5,-82); 
        cv.drawOval(R(-14,-17,28,31),P(m(Y)));
        if view=='back': cv.drawArc(R(-9,-13,18,24),200,140,False,P(m(YD),.9,stroke=1.5)); cv.drawOval(R(2,-16,12,29),P(m(YD),.45))
        else:
            cv.drawOval(R(-10,-11,20,22),P(m('#5a2f1e'))); cv.drawOval(R(-9+look,-8,18,19),P(m(SK)))
            for sx in(-1,1): cv.drawCircle(sx*4+look*1.6,1,1.5,P(m('#20140f')))
        cv.restore()
    else: # side, facing right
        ph=t*7
        for k in(1,0):
            an=math.sin(ph+k*math.pi)*.55*walk; kx,ky=math.sin(an)*17,-33+math.cos(an)*17
            an2=an-max(0,math.sin(ph+k*math.pi+1.2))*.7*walk; fx,fy=kx+math.sin(an2)*15,ky+math.cos(an2)*15
            c=m(NV) if k==0 else m('#121b26')
            cv.drawPath(poly([(0,-33),(kx,ky),(fx,fy)],False),P(c,stroke=10)); cv.drawLine(fx,fy,fx+6,fy,P(m('#8A3B22'),stroke=6))
        q=skia.Path(); q.moveTo(-10,-72); q.cubicTo(-17,-60,-17,-40,-18,-25); q.quadTo(0,-20,17,-25); q.cubicTo(15,-42,14,-62,9,-72); q.close()
        cv.drawPath(q,P(m(Y))); cv.save(); cv.clipPath(q,True); cv.drawRect(R(-20,-80,14,70),P(m(YD),.5)); cv.restore()
        if hold: cv.drawPath(poly([(0,-64),(12,-52),(27,-52)],False),P(m(YD),stroke=8)); cv.drawCircle(29,-52,3.6,P(m(SK)))
        else:
            an=-math.sin(ph)*.6*walk; cv.drawLine(0,-64,math.sin(an)*26,-64+math.cos(an)*26,P(m(YD),stroke=8))
        cv.drawOval(R(-13,-98,26,29),P(m(Y))); cv.drawOval(R(1,-93,13,20),P(m('#5a2f1e'))); cv.drawOval(R(4,-91,11,17),P(m(SK))); cv.drawCircle(11.5,-83,1.4,P(m('#20140f')))
    cv.restore()
# ---------------- grain + vignette ----------------
_r=np.random.default_rng(3); GR=[]
for i in range(5):
    n=_r.normal(128,26,(480,270)).clip(0,255).astype(np.uint8); a=np.dstack([n,n,n,np.full_like(n,255)]).copy(order='C'); GR.append(skia.Image.fromarray(a))
def finish(cv,f,v=.5,g=.16):
    cv.drawRect(R(0,0,W,H),P('#000000',1,shader=rad((W/2,H*.45),H*.68,[ci('#000000',0),ci('#000000',0),ci('#000000',v)],[0,.55,1])))
    p=skia.Paint(); p.setAlphaf(g); p.setBlendMode(skia.BlendMode.kOverlay)
    cv.drawImageRect(GR[f%5],R(0,0,W,H),skia.SamplingOptions(skia.FilterMode.kLinear),p)
# ---------------- captions ----------------
def chunks(words,maxc=17):
    out=[];cur=[]
    for w in words:
        if cur and len(" ".join(cur+[w]).rstrip(".,?"))>maxc: out.append(cur);cur=[]
        cur.append(w)
        if w[-1] in '.,?!': out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
def build_caps(S,T):
    C=[]
    for i,tx,_ in S:
        t0,t1=T[i]; ws=tx.split(); wt=[len(w.strip('.,?'))+1.6+(3.2 if w[-1] in '.,?' else 0) for w in ws]; wt[-1]-=3
        k=(t1-t0)/sum(wt); tt=t0; st=[]
        for q in wt: st.append(tt); tt+=q*k
        n=0; ch=chunks(ws)
        for c in ch:
            a=st[n]; e=st[n+len(c)] if n+len(c)<len(ws) else t1+.18
            C.append((a,e,[(w,st[n+j]) for j,w in enumerate(c)],i)); n+=len(c)
    return C
def draw_caps(cv,t,C,hot,y=1345):
    for a,e,ws,i in C:
        if a<=t<e:
            p=back(pr(t,a,a+.13)); sz=104; tw=" ".join(w for w,_ in ws).upper().rstrip('.,'); 
            f=font('bc9',sz); wd=f.measureText(tw)
            if wd>900: sz=sz*900/wd; f=font('bc9',sz); wd=f.measureText(tw)
            cv.save(); cv.translate(W/2,y); cv.scale(.86+.14*p,.86+.14*p); x=-wd/2
            for j,(w,ts) in enumerate(ws):
                s=w.upper(); s=s.rstrip('.,') if j==len(ws)-1 else s
                on=t>=ts and (j==len(ws)-1 or t<ws[j+1][1]); c=Y if on else '#FFFFFF'
                cv.drawString(s,x,0,f,P('#000000',.6,blur=9,stroke=16)); cv.drawString(s,x,0,f,P('#0A0A0E',1,stroke=13)); cv.drawString(s,x,0,f,P(c)); x+=f.measureText(s+" ")
            cv.restore(); return
