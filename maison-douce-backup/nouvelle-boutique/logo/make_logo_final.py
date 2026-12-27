import math,re
GREEN="#1F4D3A"; CREAM="#F6F1E7"; TERRA="#D9734E"; INK="#1B2420"; SAND="#E9DFCB"
def P(cx,cy,r,a): a=math.radians(a); return cx+r*math.cos(a), cy+r*math.sin(a)
def curled(cx,cy,r,w,col,eye,ha=222,gap=30,hr=None,ear=None):
    hr=hr or w*1.08; ear=ear or hr*0.5
    x0,y0=P(cx,cy,r,ha+gap*0.35); x1,y1=P(cx,cy,r,ha+360-gap)
    s=f'<path d="M{x0:.2f},{y0:.2f} A{r},{r} 0 1 1 {x1:.2f},{y1:.2f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    hx,hy=P(cx,cy,r+w*0.10,ha); s+=f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{hr:.2f}" fill="{col}"/>'
    for d in (-40,36):
        a,b=P(hx,hy,hr*0.90,ha+d-34),P(hx,hy,hr*0.90,ha+d+34); t=P(hx,hy,hr+ear,ha+d)
        s+=f'<path d="M{a[0]:.2f},{a[1]:.2f} L{t[0]:.2f},{t[1]:.2f} L{b[0]:.2f},{b[1]:.2f} Z" fill="{col}" stroke="{col}" stroke-width="{w*0.34:.2f}" stroke-linejoin="round"/>'
    ex,ey=P(hx,hy,hr*0.18,ha+95); q=hr*0.42; t=math.radians(ha+90); dx,dy=math.cos(t)*q,math.sin(t)*q; n=math.radians(ha+180); bx,by=math.cos(n)*q*0.75,math.sin(n)*q*0.75
    s+=f'<path d="M{ex-dx:.2f},{ey-dy:.2f} Q{ex+bx:.2f},{ey+by:.2f} {ex+dx:.2f},{ey+dy:.2f}" fill="none" stroke="{eye}" stroke-width="{max(1.6,hr*0.16):.2f}" stroke-linecap="round"/>'
    return s
W=13; R=30; BASE=100; CY=70; GAP=22
def word(col,accent):
    x=W/2; parts=[]
    def adv(w):
        nonlocal x; x+=w+GAP+W
    for ch in "nidopia":
        if ch=='n': parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><path d="M{x},{CY+2} A{R},{R} 0 0 1 {x+2*R},{CY+2} V{BASE}"/>'); adv(2*R)
        elif ch=='i': parts.append(f'<path d="M{x},{BASE} V{CY-R}"/><circle cx="{x}" cy="{CY-R-23}" r="8.5" fill="{accent}" stroke="none"/>'); adv(0)
        elif ch=='d': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{BASE} V{CY-R-40}"/>'); adv(2*R)
        elif ch=='o': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/>'); adv(2*R)
        elif ch=='p': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x},{CY-R} V{BASE+40}"/>'); adv(2*R)
        elif ch=='a': parts.append(f'<circle cx="{x+R}" cy="{CY}" r="{R}"/><path d="M{x+2*R},{CY-R} V{BASE}"/>'); adv(2*R)
    return f'<g fill="none" stroke="{col}" stroke-width="{W}" stroke-linecap="round">'+"".join(parts)+'</g>', x-GAP-W/2
def svg(inner,w,h): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Nidopia">{inner}</svg>'
def emblem(col,eye,size=140):   # dessiné dans un carré 0..256 puis mis à l'échelle
    return f'<g transform="scale({size/256})">'+curled(138,140,74,44,col,eye,hr=47,ear=23)+'</g>'
out={}
schemes={'vert':(GREEN,TERRA,TERRA,CREAM),'creme':(CREAM,TERRA,TERRA,GREEN),'encre':(INK,INK,INK,'#FFFFFF'),'blanc':('#FFFFFF','#FFFFFF','#FFFFFF',TERRA)}
for name,(col,acc,emb,bg) in schemes.items():
    g,w=word(col,acc)
    out[f'nidopia-nom-{name}.svg']=svg(f'<g transform="translate(12,12)">{g}</g>',round(w+24),164)
    out[f'nidopia-logo-horizontal-{name}.svg']=svg(f'<g transform="translate(6,8)">{emblem(emb,bg,150)}</g><g transform="translate(182,14)">{g}</g>',round(w+196),170)
    out[f'nidopia-logo-vertical-{name}.svg']=svg(f'<g transform="translate({(w+24-170)/2:.1f},4)">{emblem(emb,bg,170)}</g><g transform="translate(12,186)">{g}</g>',round(w+24),338)
    out[f'nidopia-embleme-{name}.svg']=svg(emblem(emb,bg,256),256,256)
def icon(bg,col,rx): return svg(f'<rect width="256" height="256" rx="{rx}" fill="{bg}"/><g transform="translate(34,34) scale({188/256})">'+curled(138,140,74,44,col,bg,hr=47,ear=23)+'</g>',256,256)
out['nidopia-icone.svg']=icon(GREEN,CREAM,58); out['nidopia-icone-ronde.svg']=icon(GREEN,CREAM,128); out['nidopia-icone-claire.svg']=icon(CREAM,TERRA,58); out['nidopia-icone-terracotta.svg']=icon(TERRA,CREAM,58)
out['nidopia-favicon.svg']=svg(f'<rect width="256" height="256" rx="58" fill="{GREEN}"/><g transform="translate(14,14) scale({228/256})">'+curled(138,142,70,50,CREAM,GREEN,hr=54,ear=26)+'</g>',256,256)
for k,v in out.items(): open(k,'w').write(v)
F="font-family:Helvetica,Arial,sans-serif"
b=f'''<html><body style="margin:0;{F};color:{INK};background:#fff;width:1400px">
<div style="background:{CREAM};padding:86px 0 64px;text-align:center"><img src="nidopia-logo-horizontal-vert.svg" style="height:180px"><div style="margin-top:30px;letter-spacing:6px;font-size:17px;color:{GREEN}">LE NID DE VOS COMPAGNONS</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr"><div style="background:{GREEN};padding:46px 0;text-align:center"><img src="nidopia-logo-vertical-creme.svg" style="height:190px"></div><div style="background:{CREAM};padding:46px 0;text-align:center;border-top:1px solid #e3dccd"><img src="nidopia-logo-vertical-vert.svg" style="height:190px"></div><div style="background:{TERRA};padding:46px 0;text-align:center"><img src="nidopia-logo-vertical-blanc.svg" style="height:190px"></div><div style="background:#fff;padding:46px 0;text-align:center"><img src="nidopia-logo-vertical-encre.svg" style="height:190px"></div></div>
<div style="padding:40px 50px 10px;font-size:15px;letter-spacing:3px;color:#777">EN SITUATION</div>
<div style="margin:0 50px;border:1px solid #e6e0d4;border-radius:14px;overflow:hidden"><div style="background:{GREEN};color:{CREAM};text-align:center;font-size:14px;padding:9px">Livraison suivie · Retours simples · Paiement sécurisé</div>
<div style="background:{CREAM};display:flex;align-items:center;justify-content:space-between;padding:18px 34px"><img src="nidopia-logo-horizontal-vert.svg" style="height:50px"><div style="font-size:16px;display:flex;gap:30px"><span>Arbres à chat</span><span>Parcours muraux</span><span>Griffoirs</span><span>Hamacs</span><span>Extérieur</span></div><div style="background:{GREEN};color:{CREAM};padding:11px 22px;border-radius:30px;font-size:15px">Panier</div></div></div>
<div style="display:flex;gap:40px;align-items:flex-end;padding:44px 50px">
<div style="text-align:center"><img src="nidopia-icone.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Icône</div></div>
<div style="text-align:center"><img src="nidopia-icone-ronde.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Réseaux sociaux</div></div>
<div style="text-align:center"><img src="nidopia-icone-claire.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Version claire</div></div>
<div style="text-align:center"><img src="nidopia-icone-terracotta.svg" width="150"><div style="font-size:14px;margin-top:10px;color:#777">Terracotta</div></div>
<div style="text-align:center"><div style="background:#e9e9ec;border-radius:10px 10px 0 0;padding:10px 16px;display:flex;align-items:center;gap:9px;font-size:14px;width:230px"><img src="nidopia-favicon.svg" width="18"><span>Nidopia · Mobilier pour chat</span></div><div style="height:78px;background:#fff;border:1px solid #e9e9ec"></div><div style="font-size:14px;margin-top:10px;color:#777">Favicon dans l'onglet</div></div>
<div style="text-align:center"><div style="width:230px;height:150px;background:#c9a57b;border-radius:6px;position:relative;box-shadow:inset 0 -24px 0 #b8946b"><div style="position:absolute;left:24px;top:26px;background:#fff;padding:12px 14px;border-radius:3px"><img src="nidopia-logo-horizontal-vert.svg" style="height:38px;display:block"></div></div><div style="font-size:14px;margin-top:10px;color:#777">Étiquette de colis</div></div></div>
<div style="display:flex;height:74px;font-size:17px"><div style="flex:1.4;background:{GREEN};color:{CREAM};padding:24px">Vert sapin {GREEN}</div><div style="flex:1;background:{CREAM};padding:24px">Crème {CREAM}</div><div style="flex:1;background:{SAND};padding:24px">Sable {SAND}</div><div style="flex:1;background:{TERRA};color:#fff;padding:24px">Terracotta {TERRA}</div><div style="flex:1;background:{INK};color:{CREAM};padding:24px">Encre {INK}</div></div>
</body></html>'''
open('planche_finale.html','w').write(b)
