import math
GREEN="#1F4D3A"; CREAM="#F6F1E7"; TERRA="#D9734E"; INK="#1B2420"; SAND="#E9DFCB"
def P(cx,cy,r,a): 
    a=math.radians(a); return cx+r*math.cos(a), cy+r*math.sin(a)
def curled(cx,cy,r,w,col,eye=None,ha=218,gap=30,hr=None,ear=None,eartype='pet'):
    """animal endormi en boule : corps = arc épais, tête posée sur l'arc, queue = fin de l'arc"""
    hr=hr or w*0.92; ear=ear or hr*0.95
    a0=ha+gap*0.35; a1=ha+360-gap           # l'arc part de la tête et fait presque le tour
    x0,y0=P(cx,cy,r,a0); x1,y1=P(cx,cy,r,a1)
    s=f'<path d="M{x0:.2f},{y0:.2f} A{r},{r} 0 1 1 {x1:.2f},{y1:.2f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    hx,hy=P(cx,cy,r+w*0.10,ha)
    s+=f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{hr:.2f}" fill="{col}"/>'
    for d in (-40,36):                      # deux oreilles, vers l'extérieur
        bx1,by1=P(hx,hy,hr*0.90,ha+d-34); bx2,by2=P(hx,hy,hr*0.90,ha+d+34); tx,ty=P(hx,hy,hr+ear,ha+d)
        s+=f'<path d="M{bx1:.2f},{by1:.2f} L{tx:.2f},{ty:.2f} L{bx2:.2f},{by2:.2f} Z" fill="{col}" stroke="{col}" stroke-width="{w*0.34:.2f}" stroke-linejoin="round"/>'
    if eye:                                 # œil fermé
        ex,ey=P(hx,hy,hr*0.18,ha+95); q=hr*0.42
        t=math.radians(ha+90); dx,dy=math.cos(t)*q,math.sin(t)*q; n=math.radians(ha+180); bx,by=math.cos(n)*q*0.75,math.sin(n)*q*0.75
        s+=f'<path d="M{ex-dx:.2f},{ey-dy:.2f} Q{ex+bx:.2f},{ey+by:.2f} {ex+dx:.2f},{ey+dy:.2f}" fill="none" stroke="{eye}" stroke-width="{max(1.6,hr*0.16):.2f}" stroke-linecap="round"/>'
    return s
W=13; R=30; BASE=100; CY=70; GAP=22
def word(col,accent,bg):
    x=W/2; parts=[]; extra=''
    def adv(w):
        nonlocal x; x+=w+GAP+W
    for ch in "nidopia":
        if ch=='n': parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><path d="M{x},{CY+2} A{R},{R} 0 0 1 {x+2*R},{CY+2} V{BASE}"/>'); adv(2*R)
        elif ch=='i': parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><circle cx="{x}" cy="{CY-R-23}" r="8.5" fill="{accent}" stroke="none"/>'); adv(0)
        elif ch=='d': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{BASE} V{CY-R-40}"/>'); adv(2*R)
        elif ch=='o':
            x+=13; extra=curled(x+R,CY+1,R,W,accent,eye=bg,ha=222,hr=15,ear=7.5); x+=2; adv(2*R)
        elif ch=='p': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x},{CY-R} V{BASE+40}"/>'); adv(2*R)
        elif ch=='a': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{CY-R} V{BASE}"/>'); adv(2*R)
    width=x-GAP-W/2
    return f'<g fill="none" stroke="{col}" stroke-width="{W}" stroke-linecap="round">'+"".join(parts)+'</g>'+extra,width
def svg(inner,w,h): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Nidopia">{inner}</svg>'
out={}
for name,col,acc,bg in (('vert',GREEN,TERRA,CREAM),('creme',CREAM,TERRA,GREEN),('encre',INK,INK,'#FFFFFF'),('blanc','#FFFFFF','#FFFFFF',TERRA)):
    g,w=word(col,acc,bg); out[f'v3-logo-{name}.svg']=svg(f'<g transform="translate(14,12)">{g}</g>',round(w+28),164)
def icon(bg,col,rx=58): return svg(f'<rect width="256" height="256" rx="{rx}" fill="{bg}"/>'+curled(134,138,60,36,col,eye=bg,ha=222,hr=39,ear=19),256,256)
out['v3-icone.svg']=icon(GREEN,CREAM); out['v3-icone-terra.svg']=icon(CREAM,TERRA); out['v3-icone-ronde.svg']=icon(GREEN,TERRA,128)
for k,v in out.items(): open(k,'w').write(v)
F="font-family:Helvetica,Arial,sans-serif"
b=f'''<html><body style="margin:0;{F};color:{INK};background:#fff;width:1400px">
<div style="display:grid;grid-template-columns:1fr 1fr"><div style="background:{CREAM};padding:70px 0 50px;text-align:center"><img src="v3-logo-vert.svg" style="height:170px"><div style="margin-top:18px;font-size:18px">NOUVELLE PISTE · l'animal endormi forme le « o »</div></div>
<div style="background:{CREAM};padding:70px 0 50px;text-align:center;border-left:1px solid #e3dccd"><img src="nidopia-logo-vert.svg" style="height:170px"><div style="margin-top:18px;font-size:18px">ACTUEL · la patte au cœur</div></div></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr"><div style="background:{GREEN};padding:50px 0;text-align:center"><img src="v3-logo-creme.svg" style="height:96px"></div><div style="background:{TERRA};padding:50px 0;text-align:center"><img src="v3-logo-blanc.svg" style="height:96px"></div><div style="background:#fff;padding:50px 0;text-align:center"><img src="v3-logo-encre.svg" style="height:96px"></div></div>
<div style="margin:36px 50px 0;border:1px solid #e6e0d4;border-radius:14px;overflow:hidden"><div style="background:{CREAM};display:flex;align-items:center;justify-content:space-between;padding:20px 34px"><img src="v3-logo-vert.svg" style="height:46px"><div style="font-size:16px;display:flex;gap:30px"><span>Arbres à chat</span><span>Parcours muraux</span><span>Griffoirs</span><span>Hamacs</span><span>Extérieur</span></div><div style="background:{GREEN};color:{CREAM};padding:11px 22px;border-radius:30px;font-size:15px">Panier</div></div></div>
<div style="display:flex;gap:44px;align-items:center;padding:40px 50px">
<img src="v3-icone.svg" width="170"><img src="v3-icone-ronde.svg" width="170"><img src="v3-icone-terra.svg" width="170"><img src="v3-icone.svg" width="64"><img src="v3-icone.svg" width="32"><img src="v3-icone.svg" width="18">
<span style="font-size:16px;color:#777">icône : 170, 64, 32 et 18 px</span></div>
</body></html>'''
open('planche_v3.html','w').write(b)
