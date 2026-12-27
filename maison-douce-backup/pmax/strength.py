import json
V=["Ak5y9hba5Ow","Y7R8Zw8jWcY","oI16KEPFlEQ"]
T={
"appliques":(["Applique murale design pour la chambre : liseuse orientable, globe en verre ou LED","Applique murale sans fil rechargeable : aucune saignée, aucune prise à prévoir","Livraison offerte et retours sous 90 jours sur toutes les appliques murales"],
 "Applique murale chambre, salon ou couloir : livraison offerte, retours sous 90 jours."),
"exterieur":(["Applique murale extérieure et lampes solaires pour la terrasse, le jardin et l’entrée","Lampe solaire de jardin sans câble : éclairez l’escalier, l’allée ou la terrasse","Livraison offerte et retours sous 90 jours sur tout l’éclairage extérieur"],
 "Luminaire extérieur pour jardin, terrasse ou entrée : livraison offerte, retours 90 jours."),
"noel":(["Sapin de Noël artificiel enneigé avec pommes de pin, de 150 cm à 2,70 m","Village de Noël lumineux et musical : grande roue, traîneau, manège animé","Livraison offerte et retours sous 90 jours sur les décorations de Noël"],
 "Sapin artificiel enneigé et village de Noël lumineux : livraison offerte."),
"ventilateurs":(["Ventilateur de plafond silencieux avec lumière LED et télécommande incluse","Ventilateur de plafond en bois ou noir pour la chambre, le salon ou la véranda","Livraison offerte et retours sous 90 jours sur les ventilateurs de plafond"],
 "Ventilateur plafond silencieux, lumière et télécommande : livraison offerte, retours 90 j."),
"lampadaires":(["Lampadaire de salon design : dôme rétro, arc, globes dorés ou LED d’angle","Lampe sur pied pour le coin lecture, à côté du canapé ou du fauteuil","Livraison offerte et retours sous 90 jours sur tous les lampadaires"],
 "Lampadaire salon et lampe sur pied design : livraison offerte, retours sous 90 jours."),
"lampes":(["Lampe de chevet tactile ou sans fil rechargeable, pour la chambre et le salon","Lampe champignon vintage et lampe de table design à poser sur une console","Livraison offerte et retours sous 90 jours sur toutes les lampes à poser"],
 "Lampe de chevet, lampe de table ou sans fil : livraison offerte, retours sous 90 jours."),
"plafonniers":(["Plafonnier LED design pour le salon et la chambre, lumière réglable","Plafonnier LED extra-plat pour l’entrée, le couloir ou un plafond bas","Livraison offerte et retours sous 90 jours sur tous les plafonniers"],
 "Plafonnier LED salon, chambre ou cuisine : livraison offerte, retours sous 90 jours."),
"suspensions":(["Suspension luminaire design pour le salon, la cuisine ou la salle à manger","Lustre en rotin, suspension nuage en coton ou verre étagé : un style pour chaque pièce","Livraison offerte et retours sous 90 jours sur les suspensions et les lustres"],
 "Suspension luminaire et lustre salon design : livraison offerte, retours sous 90 jours."),
}
IDS={"appliques":["6780400126","6780509241"],"exterieur":["6780400453","6780509280"],"noel":["6780402391","6780426398"],"ventilateurs":["6780406948","6780403672"],"lampadaires":["6780407314","6780426515"],"lampes":["6780423098","6780426200"],"plafonniers":["6780424988","6780509346"],"suspensions":["6780425102","6780426368"]}
for k,(lh,d) in T.items():
    for x in lh+[d]: assert len(x)<=90,(k,len(x),x)
    for g in IDS[k]:
        print(json.dumps({"asset_group_id":g,"add":{"long_headlines":lh,"descriptions":[d],"youtube_video_ids":V}},ensure_ascii=False))
