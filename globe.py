"""Textured rotating globe from Natural Earth land data."""
from kit import *; import json
def _land():
    d=json.load(open("data/land-110m.json")); sc,tr=d['transform']['scale'],d['transform']['translate']; A=[]
    for a in d['arcs']:
        x=y=0;o=[]
        for dx,dy in a: x+=dx;y+=dy;o.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
        A.append(o)
    arr=np.zeros((1024,2048,4),np.uint8); cv=skia.Surface(arr).getCanvas(); q=skia.Path(); q.setFillType(skia.PathFillType.kWinding)
    for g in d['objects']['land']['geometries']:
        for pol in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            for ring in pol:
                pts=[]
                for i in ring: s=A[i] if i>=0 else A[~i][::-1]; pts+=s if not pts else s[1:]
                if min(p[1] for p in pts)>-89:
                    u=[pts[0]]
                    for x,y in pts[1:]:
                        while x-u[-1][0]>180: x-=360
                        while x-u[-1][0]<-180: x+=360
                        u.append((x,y))
                    for o in(-360,0,360): q.addPoly([skia.Point((x+o+180)/360*2048,(90-y)/180*1024) for x,y in u],True)
                else: q.addPoly([skia.Point((x+180)/360*2048,(90-y)/180*1024) for x,y in pts],True)
    cv.drawPath(q,P('#ffffff')); L=arr[:,:,0].astype(np.float32)/255; L[985:]=1; return L
LAND=_land(); GR=430; _y,_x=np.mgrid[-GR:GR,-GR:GR].astype(np.float32); R2=(_x**2+_y**2)/GR**2; MK=R2<1; ZZ=np.sqrt(np.clip(1-R2,0,1))
def globe(cv,lon,lat=20,cx=540,cy=790,k=1.0,sea=(16,62,110),land=(92,150,96),glowc='#2a7fc0',a=1.0):
    tl=math.radians(lat); y=(-_y/GR)*math.cos(tl)+ZZ*math.sin(tl); z=ZZ*math.cos(tl)-(-_y/GR)*math.sin(tl); la=((90-np.degrees(np.arcsin(np.clip(y,-1,1))))/180*1023).astype(int); lo=np.degrees(np.arctan2(_x/GR,z)); li=((lo+lon+180)%360/360*2047).astype(int)
    L=LAND[la,li][...,None]; sh=np.clip(.45+.7*(ZZ*.75-_x/GR*.35-_y/GR*.35),.16,1.12)[...,None]; col=np.array(sea,np.float32)*(1-L)+np.array(land,np.float32)*L; col=np.clip(col*sh+(1-ZZ[...,None])**3*np.array([90,160,230])*.8,0,255); im=np.zeros((2*GR,2*GR,4),np.uint8); al=np.clip((1-np.sqrt(R2))*GR,0,1)*MK; im[...,:3]=col*al[...,None]; im[...,3]=al*255
    glow(cv,cx,cy,GR*1.5*k,glowc,.5*a); p=skia.Paint(); p.setAlphaf(a); cv.drawImageRect(skia.Image.fromarray(im.copy(order='C')),R(cx-GR*k,cy-GR*k,2*GR*k,2*GR*k),skia.SamplingOptions(skia.FilterMode.kLinear),p)
def proj(la,o,lon,lat=20,cx=540,cy=790,k=1.0):
    a,l,t=math.radians(la),math.radians(o-lon),math.radians(lat); X=math.cos(a)*math.sin(l); Yy=math.sin(a); Z=math.cos(a)*math.cos(l); return cx+X*GR*k,cy-(Yy*math.cos(t)-Z*math.sin(t))*GR*k,Z*math.cos(t)+Yy*math.sin(t)
