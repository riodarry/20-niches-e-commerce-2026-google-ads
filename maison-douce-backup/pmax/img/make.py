import json,subprocess,os
from PIL import Image,ImageFilter,ImageEnhance
idx=json.load(open('index.json'))
# (key, mode, param)  L=landscape crop cy ; F=landscape fit blur ; P=portrait crop cx (0.5 default)
SEL={
'suspensions':[('02','L',.30),('14','L',.40),('33','L',.38),('13','P',.5)],
'appliques':[('11','L',.33),('14','L',.32),('34','L',.45),('02','P',.5)],
'lampes':[('12','L',.56),('04','L',.55),('31','L',.50),('35','P',.5)],
'plafonniers':[('01','L',.30),('11','L',.39),('34','L',.28),('04','P',.5)],
'exterieur':[('02','L',.60),('21','L',.60),('12','L',.45),('52','P',.5)],
'noel':[('00','L',.45),('20','L',.30),('12','L',.65),('40','P',.5)],
'ventilateurs':[('21','L',.30),('03','L',.35),('11','L',.30),('45','P',.5)],
'lampadaires':[('00','F',0),('43','F',0),('23','F',0),('31','P',.5)],
}
man=[]
for g,items in SEL.items():
    for n,(k2,mode,p) in enumerate(items):
        k=f'{g}_{k2}';u=idx[k]['url'];src=f'full/{k}'
        if not os.path.exists(src): subprocess.run(['curl','-s','-m','90','-o',src,u],check=True)
        im=Image.open(src).convert('RGB');W,H=im.size
        if mode=='L':
            h=round(W/1.91);top=max(0,min(H-h,round(p*H-h/2)));o=im.crop((0,top,W,top+h))
            if o.width>2400: o=o.resize((2400,round(2400/1.91)),Image.LANCZOS)
            if o.width<1200: o=o.resize((1200,628),Image.LANCZOS)
            o=o.resize((o.width,round(o.width/1.91)),Image.LANCZOS)
        elif mode=='F':
            cw,ch=1910,1000
            bg=im.resize((cw,cw),Image.LANCZOS).crop((0,(cw-ch)//2,cw,(cw-ch)//2+ch)).filter(ImageFilter.GaussianBlur(45))
            bg=ImageEnhance.Brightness(bg).enhance(.92)
            fg=im.resize((ch,ch),Image.LANCZOS);bg.paste(fg,((cw-ch)//2,0));o=bg
        else:
            if abs(W/H-0.8)<0.01: o=im
            elif W/H>0.8:
                w=round(H*0.8);l=max(0,min(W-w,round(p*W-w/2)));o=im.crop((l,0,l+w,H))
            else:
                h=round(W/0.8);t=(H-h)//2;o=im.crop((0,t,W,t+h))
            o=o.resize((1200,1500),Image.LANCZOS) if o.width>1200 else o.resize((960,1200),Image.LANCZOS)
        shape={'L':'paysage','F':'paysage','P':'portrait'}[mode]
        fn=f"out/mdc-pmax-{g}-{shape}-{n+1}-{idx[k]['handle'][:28]}.jpg"
        o.save(fn,quality=90,optimize=True)
        man.append({'group':g,'shape':shape,'file':fn,'size':o.size,'src':u,'kb':os.path.getsize(fn)//1024})
json.dump(man,open('manifest.json','w'),indent=1,ensure_ascii=False)
for m in man: print(m['file'],m['size'],m['kb'])
# preview sheet
sh=Image.new('RGB',(4*410,8*220),'white')
for i,m in enumerate(man):
    t=Image.open(m['file']);t.thumbnail((400,210));sh.paste(t,((i%4)*410+5,(i//4)*220+5))
sh.save('preview.jpg',quality=82)
