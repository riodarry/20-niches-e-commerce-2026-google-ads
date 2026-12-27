import json,sys
exec(open('groups.py').read().split("import sys")[0])
B="https://cdn.shopify.com/s/files/1/0988/6174/4446/files/"
IMG={"suspensions":("maison-douce-zb-31-vue-1",".jpg?v=1788746827"),
"appliques":("mdc-12591839969598-clair-ambiance-9",".png?v=1789226881"),
"lampes":("solinette-08-bureau-20261122",".jpg?v=1795351772"),
"plafonniers":("sameness-eranthia-violet-hero-20261122",".jpg?v=1795355853"),
"exterieur":("seuil-lanterne-murale-exterieure-verre-strie-remplacement-11-porte-vitree-20261122",".jpg?v=1795352047"),
"noel":("sameness-traineau-hero-20261122",".jpg?v=1795355711"),
"ventilateurs":("boreal-08-salon-20261122",".jpg?v=1795352136"),
"lampadaires":("dome-orange-05-lecture-hd-20261122",".jpg?v=1795351994")}
def grp(k,be):
    g=G[k]; d=list(g['d'])
    if be: d=[x.replace("Livraison offerte.","Livré offert en Belgique.") if len(x.replace("Livraison offerte.","Livré offert en Belgique."))<=90 else x for x in d]
    conds=[{"dimension":"product_type_l1","values":g['types']}]
    if not be: conds=[{"dimension":"custom_label_0","values":["pmax_top40"]}]+conds
    f,e=IMG[k]
    return {"name":g['name'],"status":"ENABLED","platform_settings":{"search_themes":g['t'],"audience_signals":["customers/3361898592/audiences/363927555"],"product_filter":{"mode":"include","conditions":conds}},
      "ads":[{"name":g['name'],"creative":{"headlines":g['h'],"long_headlines":g['lh'],"descriptions":d,"final_urls":[g['url']],
      "assets":[{"asset_url":B+f+"_1200x628_crop_center"+e,"asset_type":"image"},{"asset_url":B+f+"_1200x1200_crop_center"+e,"asset_type":"image"}]}}]}
be=sys.argv[1]=="be"
print(json.dumps([grp(k,be) for k in sys.argv[2:]],ensure_ascii=True))
