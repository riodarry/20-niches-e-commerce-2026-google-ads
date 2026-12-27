import json,sys
from PIL import Image,ImageDraw
idx=json.load(open('index.json'))
gs=sorted({k.split('_')[0] for k in idx})
for g in gs:
    sh=Image.new('RGB',(6*250,6*270),'white');d=ImageDraw.Draw(sh)
    for k,v in idx.items():
        if not k.startswith(g+'_'): continue
        pi,ii=int(k[-2]),int(k[-1])
        try: im=Image.open(f'thumbs/{k}.jpg').convert('RGB')
        except Exception as e: continue
        im.thumbnail((246,246))
        sh.paste(im,(ii*250+2,pi*270+2))
        d.text((ii*250+4,pi*270+250),f"{k[-2:]} {v['w']}x{v['h']} {v['handle'][:22]}",fill='black')
    sh.save(f'sheet_{g}.jpg',quality=80)
print(gs)
