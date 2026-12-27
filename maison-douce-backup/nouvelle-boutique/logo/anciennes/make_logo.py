import math
GREEN="#1F4D3A"; CREAM="#F6F1E7"; TERRA="#D9734E"; INK="#1B2420"
W=14; R=30; BASE=100; CY=70; GAP=24
def paw(cx,cy,s,fill):
    # coussinet + 4 doigts
    toes=[(-0.62,-0.30,0.24,0.30,-22),(-0.23,-0.72,0.25,0.32,-8),(0.23,-0.72,0.25,0.32,8),(0.62,-0.30,0.24,0.30,22)]
    o=f'<path fill="{fill}" d="M{cx-0.52*s},{cy+0.50*s} C{cx-0.60*s},{cy+0.05*s} {cx-0.25*s},{cy-0.18*s} {cx},{cy-0.18*s} C{cx+0.25*s},{cy-0.18*s} {cx+0.60*s},{cy+0.05*s} {cx+0.52*s},{cy+0.50*s} C{cx+0.46*s},{cy+0.80*s} {cx+0.18*s},{cy+0.62*s} {cx},{cy+0.62*s} C{cx-0.18*s},{cy+0.62*s} {cx-0.46*s},{cy+0.80*s} {cx-0.52*s},{cy+0.50*s} Z"/>'
    for dx,dy,rx,ry,rot in toes:
        o+=f'<ellipse fill="{fill}" cx="{cx+dx*s:.2f}" cy="{cy+dy*s:.2f}" rx="{rx*s:.2f}" ry="{ry*s:.2f}" transform="rotate({rot} {cx+dx*s:.2f} {cy+dy*s:.2f})"/>'
    return o
def word(col,accent,variant):
    x=W/2; parts=[]; o_center=None
    def adv(w): 
        nonlocal x; x+=w+GAP+W
    for ch in "nidopia":
        if ch=='n':
            parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><path d="M{x},{CY} A{R},{R} 0 0 1 {x+2*R},{CY} V{BASE}"/>'); adv(2*R)
        elif ch=='i':
            parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><circle cx="{x}" cy="{CY-R-24}" r="9" fill="{accent}" stroke="none"/>'); adv(0)
        elif ch=='d':
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{BASE} V{CY-R-38}"/>'); adv(2*R)
        elif ch=='o':
            o_center=(x+R,CY)
            if variant=='ears':
                cx=x+R
                parts.append(f'<path fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round" d="M{cx-27},{CY-22} L{cx-23},{CY-50} L{cx-4},{CY-34} Z M{cx+27},{CY-22} L{cx+23},{CY-50} L{cx+4},{CY-34} Z"/>')
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/>'); adv(2*R)
        elif ch=='p':
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x},{CY-R} V{BASE+38}"/>'); adv(2*R)
        elif ch=='a':
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{CY-R} V{BASE}"/>'); adv(2*R)
    width=x-GAP-W/2
    g=f'<g fill="none" stroke="{col}" stroke-width="{W}" stroke-linecap="round">'+"".join(parts)+'</g>'
    if variant=='paw': g+=paw(o_center[0],o_center[1]+1,17,accent)
    return g,width
def svg(inner,w,h,bg=None,vb=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}" role="img" aria-label="Nidopia">'+(f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else '')+inner+'</svg>'
out={}
for variant in ('paw','ears'):
    for name,col,acc,bg in (('vert',GREEN,TERRA,None),('clair',CREAM,TERRA,None)):
        g,w=word(col,acc,variant); pad=10
        out[f'nidopia-logo-{variant}-{name}.svg']=svg(f'<g transform="translate({pad},{pad+2})">{g}</g>',round(w+2*pad),160)
# icône
def icon(bg,ring,acc,variant,rounded=True):
    s=f'<rect width="256" height="256" rx="{56 if rounded else 0}" fill="{bg}"/>'
    if variant=='ears':
        s+=f'<path fill="{ring}" stroke="{ring}" stroke-width="14" stroke-linejoin="round" d="M66,92 L74,34 L116,66 Z M190,92 L182,34 L140,66 Z"/>'
    s+=f'<circle cx="128" cy="136" r="72" fill="none" stroke="{ring}" stroke-width="30"/>'
    if variant=='paw': s+=paw(128,138,40,acc)
    return svg(s,256,256)
out['nidopia-icone-paw.svg']=icon(GREEN,CREAM,TERRA,'paw')
out['nidopia-icone-ears.svg']=icon(GREEN,CREAM,TERRA,'ears')
for k,v in out.items(): open(k,'w').write(v)
# planche
b=f'''<html><body style="margin:0;font-family:Helvetica,Arial,sans-serif;color:{INK}">
<div style="display:grid;grid-template-columns:1fr 1fr;width:1400px">
{"".join(f'<div style="background:{bg};padding:60px 50px 30px;text-align:center"><img src="nidopia-logo-{v}-{n}.svg" style="height:150px"><div style="margin-top:26px;font-size:20px;color:{tc}">{lab}</div></div>' for v,n,bg,tc,lab in (("paw","vert",CREAM,INK,"A · patte dans le nid, fond clair"),("paw","clair",GREEN,CREAM,"A · fond vert"),("ears","vert",CREAM,INK,"B · le « o » aux oreilles, fond clair"),("ears","clair",GREEN,CREAM,"B · fond vert")))}
</div>
<div style="display:flex;gap:40px;align-items:center;padding:40px 50px;background:#fff;width:1300px">
<img src="nidopia-icone-paw.svg" width="150"><img src="nidopia-icone-paw.svg" width="64"><img src="nidopia-icone-paw.svg" width="32">
<span style="font-size:20px;margin-right:60px">Icône A</span>
<img src="nidopia-icone-ears.svg" width="150"><img src="nidopia-icone-ears.svg" width="64"><img src="nidopia-icone-ears.svg" width="32"><span style="font-size:20px">Icône B</span>
</div>
<div style="display:flex;width:1400px;height:70px;font-size:18px"><div style="flex:1;background:{GREEN};color:{CREAM};padding:22px">Vert sapin {GREEN}</div><div style="flex:1;background:{CREAM};padding:22px">Crème {CREAM}</div><div style="flex:1;background:{TERRA};color:#fff;padding:22px">Terracotta {TERRA}</div><div style="flex:1;background:{INK};color:{CREAM};padding:22px">Encre {INK}</div></div>
</body></html>'''
open('planche.html','w').write(b)
