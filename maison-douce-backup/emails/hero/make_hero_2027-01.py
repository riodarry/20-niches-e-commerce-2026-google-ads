from PIL import Image, ImageDraw, ImageFont
W=1200; T=392; G=12; BAND=250
H=G+T+G+BAND+G+T+G
BORD=(94,39,51); CREAM=(245,241,235)
F="/usr/share/fonts/truetype/liberation/"
serif=lambda s:ImageFont.truetype(F+"LiberationSerif-Regular.ttf",s)
sans=lambda s:ImageFont.truetype(F+"LiberationSans-Regular.ttf",s)
sansb=lambda s:ImageFont.truetype(F+"LiberationSans-Bold.ttf",s)
im=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(im)
rows=[[("sansfil","Lampes sans fil"),("chevet","Lampes de chevet"),("suspension","Suspensions")],
      [("applique2","Appliques"),("lampadaire","Lampadaires"),("lustre","Lustres")]]
tw=(W-4*G)//3
for r,row in enumerate(rows):
    y=G if r==0 else G+T+G+BAND+G
    for c,(n,label) in enumerate(row):
        x=G+c*(tw+G)
        t=Image.open(f"src-2027-01/{n}.jpg").convert("RGBA")
        bg=Image.new("RGBA",t.size,(255,255,255,255)); bg.alpha_composite(t)
        t=bg.convert("RGB").resize((T,T),Image.LANCZOS).crop(((T-tw)//2,0,(T-tw)//2+tw,T))
        # gradient
        grad=Image.new("L",(1,T),0)
        for i in range(T):
            grad.putpixel((0,i),int(max(0,(i-T*0.62)/(T*0.38))*150))
        t=Image.composite(Image.new("RGB",t.size,(20,14,16)),t,grad.resize(t.size))
        im.paste(t,(x,y))
        d.text((x+20,y+T-22),label,font=sansb(30),fill="white",anchor="ls")
y0=G+T+G
d.rectangle([G,y0,W-G,y0+BAND],fill=BORD)
cx=W//2
d.text((cx,y0+42),"R É S E R V É   À   N O S   C L I E N T S",font=sans(24),fill=CREAM,anchor="mm")
d.text((cx,y0+122),"−20 % sur toute la boutique",font=serif(72),fill="white",anchor="mm")
d.text((cx,y0+205),"avec le code  LUMIERE20",font=sans(32),fill=CREAM,anchor="mm")
im.save("lumiere20-banniere-2027-01.jpg",quality=86,optimize=True,progressive=True)
print(im.size)
