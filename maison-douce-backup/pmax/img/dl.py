import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('/root/.claude/projects/-home-user/116bc2ad-f02f-5e5e-a3ba-a778e7bf9583/tool-results/mcp-Shopify-graphql_query-1796245949908-bmkd48.txt'))['data']
idx={};jobs=[]
for g,c in d.items():
    for pi,p in enumerate(c['products']['nodes'][:6]):
        ims=[m['image'] for m in p['media']['nodes'] if m.get('image')][:6]
        for ii,im in enumerate(ims):
            k=f"{g}_{pi}{ii}"
            idx[k]={'handle':p['handle'],'url':im['url'],'w':im['width'],'h':im['height']}
            sep='&' if '?' in im['url'] else '?'
            jobs.append((k,im['url']+sep+'width=400'))
json.dump(idx,open('index.json','w'),indent=1)
def f(j):
    k,u=j;o=f'thumbs/{k}.jpg'
    if os.path.exists(o) and os.path.getsize(o)>1000: return 0
    return subprocess.run(['curl','-s','-m','40','-o',o,u]).returncode
with ThreadPoolExecutor(8) as ex: r=list(ex.map(f,jobs))
print(len(jobs),sum(1 for x in r if x))
