GREEN="#1F4D3A"; CREAM="#F6F1E7"; TERRA="#D9734E"; INK="#1B2420"; SAND="#E9DFCB"
W=13; R=30; BASE=100; CY=70; GAP=22
def paw(cx,cy,s,fill):
    # coussinet en forme de coeur + 4 doigts
    h=0.62*s; y=cy+0.22*s
    o=(f'<path fill="{fill}" d="M{cx:.2f},{y+0.78*h:.2f} C{cx-1.05*h:.2f},{y+0.10*h:.2f} {cx-0.62*h:.2f},{y-0.62*h:.2f} {cx:.2f},{y-0.16*h:.2f} '
       f'C{cx+0.62*h:.2f},{y-0.62*h:.2f} {cx+1.05*h:.2f},{y+0.10*h:.2f} {cx:.2f},{y+0.78*h:.2f} Z"/>')
    for dx,dy,rx,ry,rot in [(-0.66,-0.18,0.20,0.26,-28),(-0.25,-0.62,0.21,0.28,-9),(0.25,-0.62,0.21,0.28,9),(0.66,-0.18,0.20,0.26,28)]:
        x=cx+dx*s; yy=cy+dy*s
        o+=f'<ellipse fill="{fill}" cx="{x:.2f}" cy="{yy:.2f}" rx="{rx*s:.2f}" ry="{ry*s:.2f}" transform="rotate({rot} {x:.2f} {yy:.2f})"/>'
    return o
def word(col,accent):
    x=W/2; parts=[]; oc=None
    def adv(w,extra=0):
        nonlocal x; x+=w+GAP+W+extra
    for ch in "nidopia":
        if ch=='n':
            parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><path d="M{x},{CY+2} A{R},{R} 0 0 1 {x+2*R},{CY+2} V{BASE}"/>'); adv(2*R)
        elif ch=='i':
            parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><circle cx="{x}" cy="{CY-R-23}" r="8.5" fill="{accent}" stroke="none"/>'); adv(0)
        elif ch=='d':
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{BASE} V{CY-R-40}"/>'); adv(2*R)
        elif ch=='o':
            oc=(x+R+1,CY); parts.append(f'<circle cx="{x+R+1}" cy="{CY}" r="{R+1}"/>'); adv(2*R+2)
        elif ch=='p':
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x},{CY-R} V{BASE+40}"/>'); adv(2*R)
        elif ch=='a':
            parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{CY-R} V{BASE}"/>'); adv(2*R)
    width=x-GAP-W/2
    g=f'<g fill="none" stroke="{col}" stroke-width="{W}" stroke-linecap="round">'+"".join(parts)+'</g>'+paw(oc[0],oc[1],19.5,accent)
    return g,width
def svg(inner,w,h,bg=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Nidopia">'+(f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else '')+inner+'</svg>'
out={}
for name,col,acc in (('vert',GREEN,TERRA),('creme',CREAM,TERRA),('encre',INK,INK),('blanc','#FFFFFF','#FFFFFF')):
    g,w=word(col,acc); pad=12
    out[f'nidopia-logo-{name}.svg']=svg(f'<g transform="translate({pad},{pad})">{g}</g>',round(w+2*pad),164)
def icon(bg,ring,acc,rx=58,simple=False):
    s=f'<rect width="256" height="256" rx="{rx}" fill="{bg}"/><circle cx="128" cy="128" r="{78 if not simple else 70}" fill="none" stroke="{ring}" stroke-width="{26 if not simple else 40}"/>'
    s+=paw(128,128,50 if not simple else 0.01,acc) if not simple else f'<circle cx="128" cy="128" r="22" fill="{acc}"/>'
    return svg(s,256,256)
out['nidopia-icone.svg']=icon(GREEN,CREAM,TERRA)
out['nidopia-icone-claire.svg']=icon(CREAM,GREEN,TERRA)
out['nidopia-icone-ronde.svg']=icon(GREEN,CREAM,TERRA,rx=128)
out['nidopia-favicon.svg']=icon(GREEN,CREAM,TERRA,rx=58,simple=True)
for k,v in out.items(): open(k,'w').write(v)
F="font-family:Helvetica,Arial,sans-serif"
b=f'''<html><body style="margin:0;{F};color:{INK};background:#fff;width:1400px">
<div style="background:{CREAM};padding:90px 0 70px;text-align:center"><img src="nidopia-logo-vert.svg" style="height:190px"><div style="margin-top:30px;letter-spacing:6px;font-size:17px;color:{GREEN}">LE NID DE VOS COMPAGNONS</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr"><div style="background:{GREEN};padding:60px 0;text-align:center"><img src="nidopia-logo-creme.svg" style="height:100px"></div><div style="background:{TERRA};padding:60px 0;text-align:center"><img src="nidopia-logo-blanc.svg" style="height:100px"></div><div style="background:#fff;padding:60px 0;text-align:center;border-bottom:1px solid #eee"><img src="nidopia-logo-encre.svg" style="height:100px"></div></div>
<div style="padding:44px 50px 10px;font-size:15px;letter-spacing:3px;color:#777">EN SITUATION</div>
<div style="margin:0 50px;border:1px solid #e6e0d4;border-radius:14px;overflow:hidden">
 <div style="background:{GREEN};color:{CREAM};text-align:center;font-size:14px;padding:9px">Livraison suivie · Retours simples · Paiement sécurisé</div>
 <div style="background:{CREAM};display:flex;align-items:center;justify-content:space-between;padding:20px 34px"><img src="nidopia-logo-vert.svg" style="height:46px"><div style="font-size:16px;display:flex;gap:30px;color:{INK}"><span>Arbres à chat</span><span>Parcours muraux</span><span>Griffoirs</span><span>Hamacs</span><span>Extérieur</span></div><div style="background:{GREEN};color:{CREAM};padding:11px 22px;border-radius:30px;font-size:15px">Panier</div></div>
</div>
<div style="display:flex;gap:46px;align-items:center;padding:46px 50px">
 <div style="text-align:center"><img src="nidopia-icone.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Icône</div></div>
 <div style="text-align:center"><img src="nidopia-icone-ronde.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Réseaux sociaux</div></div>
 <div style="text-align:center"><img src="nidopia-icone-claire.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Version claire</div></div>
 <div style="text-align:center"><div style="background:#e9e9ec;border-radius:10px 10px 0 0;padding:10px 16px;display:flex;align-items:center;gap:9px;font-size:14px;width:230px"><img src="nidopia-favicon.svg" width="18"><span>Nidopia · Mobilier pour chat</span></div><div style="height:74px;background:#fff;border:1px solid #e9e9ec"></div><div style="font-size:14px;margin-top:10px;color:#777">Favicon dans l'onglet</div></div>
 <div style="text-align:center"><div style="width:230px;height:150px;background:#c9a57b;border-radius:6px;position:relative;box-shadow:inset 0 -24px 0 #b8946b"><div style="position:absolute;left:35px;top:28px;background:#fff;padding:12px 16px;border-radius:3px"><img src="nidopia-logo-vert.svg" style="height:34px;display:block"></div></div><div style="font-size:14px;margin-top:10px;color:#777">Étiquette de colis</div></div>
</div>
<div style="display:flex;height:74px;font-size:17px"><div style="flex:1.4;background:{GREEN};color:{CREAM};padding:24px">Vert sapin {GREEN}</div><div style="flex:1;background:{CREAM};padding:24px">Crème {CREAM}</div><div style="flex:1;background:{SAND};padding:24px">Sable {SAND}</div><div style="flex:1;background:{TERRA};color:#fff;padding:24px">Terracotta {TERRA}</div><div style="flex:1;background:{INK};color:{CREAM};padding:24px">Encre {INK}</div></div>
</body></html>'''
open('planche_v2.html','w').write(b)
