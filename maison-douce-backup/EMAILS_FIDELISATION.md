# Maison Douce — e-mails après achat et fidélisation

Préparé le 4 décembre 2026. Rien de ce document n'est encore en ligne : ce sont des textes et des réglages prêts à installer.

## Charte à utiliser partout

- **Logo :** `maison-douce-logo-bordeaux-drapeau-20261028.png` (celui de l'en-tête du site, dans Shopify > Contenu > Fichiers)
- **Couleur principale :** bordeaux `#5E2733`
- **Fond :** crème `#F5F1EB`
- **Texte :** `#33292B`
- **Signature :** Rio — Maison Douce & Compagnie
- **Contact :** contact@maisondoucecompagnie.com
- **Promesses vérifiées, à reprendre telles quelles :** livraison suivie offerte en France et en Belgique, 5 à 8 jours ouvrés, retours offerts 90 jours, garantie 2 ans.
- **Code de remerciement existant :** `MERCI10`, −10 %, valable jusqu'au 21 janvier 2027.

---

## Partie 1 — E-mails Shopify (confirmation, expédition, facture)

À régler dans **Shopify > Paramètres > Notifications**. Ces modèles ne sont pas modifiables par mes outils : c'est à faire à la main ou par l'assistant Chrome.

### 1.1 Logo et couleur (2 minutes)
Paramètres > Notifications > « Personnaliser les modèles d'e-mail » :
- Logo : téléverser le logo bordeaux, largeur 180 px.
- Couleur d'accentuation : `#5E2733`.

Ce réglage s'applique d'un coup à tous les e-mails : confirmation de commande, expédition, livraison, remboursement.

### 1.2 Confirmation de commande : bloc à ajouter
Dans le modèle « Confirmation de commande », remplacer le texte d'introduction par :

> **Merci {{ customer.first_name }}, votre commande est bien enregistrée.**
>
> Nous préparons votre colis. Vous recevrez un e-mail avec votre numéro de suivi dès son expédition, généralement sous 24 heures ouvrées. La livraison prend 5 à 8 jours ouvrés.

Puis, juste avant le pied de page, coller ce bloc :

```liquid
<table class="row" style="margin-top:24px;background:#F5F1EB;border-radius:8px">
  <tr>
    <td style="padding:20px 24px;color:#33292B;font-size:15px;line-height:1.6">
      <p style="margin:0 0 8px"><strong>Vos garanties Maison Douce</strong></p>
      <p style="margin:0">Retours offerts pendant 90 jours · Garantie 2 ans · Une question ? Répondez simplement à cet e-mail.</p>
    </td>
  </tr>
</table>
<table class="row" style="margin-top:16px;border:1px dashed #5E2733;border-radius:8px">
  <tr>
    <td style="padding:20px 24px;color:#33292B;font-size:15px;line-height:1.6;text-align:center">
      <p style="margin:0 0 6px"><strong>Un merci pour votre prochaine commande</strong></p>
      <p style="margin:0">−20 % avec le code <strong style="color:#5E2733">LUMIERE20</strong>, une fois par mois, réservé à nos clients.</p>
    </td>
  </tr>
</table>
```

### 1.3 Confirmation d'expédition : texte d'introduction
> **Votre colis est parti.**
>
> Vous pouvez le suivre avec le lien ci-dessous. Le suivi peut mettre 24 à 48 heures à s'actualiser après le départ.

### 1.4 Facture et bon de livraison
- La **facture** envoyée au client reprend automatiquement le logo et la couleur du point 1.1.
- Le **bon de livraison** se modifie dans Paramètres > Expédition et livraison > Bons de livraison. Il n'est utile que si vous glissez vous-même un papier dans le colis. Comme vos colis partent du fournisseur, ce papier n'accompagne pas la commande : je ne recommande pas d'y passer du temps.

---

## Partie 2 — Séquence d'e-mails après achat (Klaviyo, déjà installé)

Quatre e-mails automatiques. Aucun n'invente d'urgence ni de fausse rareté.

### E-mail 1 — J+2 après la commande : « Bien installer votre luminaire »
**Objet :** Votre luminaire arrive : 3 conseils pour bien le poser
**Contenu :**
> Bonjour {{ first_name }},
>
> Votre commande est en route. En attendant, voici trois repères utiles :
>
> 1. **La hauteur.** Au-dessus d'une table, laissez environ 75 cm entre le bas de la suspension et le plateau.
> 2. **L'ampoule.** Vérifiez le culot indiqué sur la fiche (E27 le plus souvent) et préférez une lumière blanc chaud pour une ambiance douce.
> 3. **L'installation.** Pour un raccordement au plafond, faites appel à un électricien.
>
> Une question avant la réception ? Répondez à cet e-mail.
>
> Rio — Maison Douce & Compagnie

Bouton : « Lire nos conseils » → `https://maisondoucecompagnie.com/blogs/actualites`

### E-mail 2 — J+14 après l'expédition : demande d'avis
Déjà géré par Judge.me (réglé à 14 jours). **Ne pas créer de doublon dans Klaviyo.**

### E-mail 3 — J+30 : « Compléter la pièce »
**Objet :** Une idée pour accompagner votre {{ nom du produit acheté }}
**Contenu :**
> Bonjour {{ first_name }},
>
> Vous avez votre luminaire depuis quelques semaines. Une pièce est souvent plus agréable avec deux ou trois sources de lumière à des hauteurs différentes : une suspension, une lampe à poser, une applique.
>
> Voici une sélection qui va bien avec votre achat.
>
> Et pour vous remercier : −10 % avec le code **MERCI10**, jusqu'au 21 janvier 2027.

Bloc produits : recommandations automatiques de Klaviyo, ou la collection « Lampes sans fil rechargeables ».

### E-mail 4 — J+90 : « Des nouveautés »
**Objet :** Les nouvelles pièces de la saison
**Contenu :** trois nouveautés avec photo, une phrase chacune, un bouton « Voir les nouveautés ». Pas de code promo : celui de l'e-mail 3 suffit.

---

## Partie 3 — Lettre d'information, à la manière des grandes enseignes

Les enseignes comme Bath & Body Works envoient plusieurs e-mails promotionnels par semaine. Cela fonctionne pour elles parce qu'on rachète du savon tous les mois. Un luminaire s'achète une ou deux fois par an : à ce rythme, vos abonnés se désabonneraient vite.

**Ce qui se transpose bien à Maison Douce :**
- un **visuel fort en haut**, un seul message par e-mail, un seul bouton ;
- un **rendez-vous saisonnier** que le client attend ;
- une **offre réservée aux abonnés**, annoncée comme telle.

**Rythme conseillé : deux e-mails par mois.**

| Moment | Sujet |
|---|---|
| Début du mois | Le code du mois (aujourd'hui MAISON15), avec trois produits |
| Milieu du mois | Un conseil déco tiré du blog, sans promotion |
| Mi-novembre | Idées cadeaux de Noël, date limite de commande |
| Janvier | Nouveautés et lumière d'hiver |
| Avril | Éclairage extérieur et ventilateurs de plafond |
| Septembre | Rentrée : bureau et coin lecture |

**À ne pas faire :**
- compte à rebours ou « plus que 2 en stock » s'il ne sont pas vrais ;
- prix barrés qui ne correspondent pas à un ancien prix réel ;
- envoyer à des clients qui n'ont pas accepté de recevoir vos offres.

---

## Consigne pour l'assistant Chrome ou Codex

```text
Pour Maison Douce (Shopify + Klaviyo). Suis le fichier EMAILS_FIDELISATION.md.

1. Shopify > Paramètres > Notifications > Personnaliser les modèles d'e-mail : mets le logo bordeaux (Contenu > Fichiers, maison-douce-logo-bordeaux-drapeau-20261028.png), largeur 180 px, couleur d'accentuation #5E2733. Enregistre.
2. Modèle « Confirmation de commande » : remplace l'introduction par le texte du point 1.2 et colle le bloc Liquid avant le pied de page. Envoie-toi un e-mail de test et vérifie qu'il s'affiche bien sur mobile.
3. Modèle « Confirmation d'expédition » : remplace l'introduction par le texte du point 1.3.
4. Klaviyo : crée un flux « Après achat » déclenché par « Commande passée », avec les e-mails 1, 3 et 4 aux délais indiqués. Laisse le flux en brouillon et montre-le à Rio avant de l'activer.
5. Ne crée pas d'e-mail de demande d'avis : Judge.me s'en charge.
6. N'envoie aucune campagne et n'active aucun flux sans l'accord de Rio. N'invente aucune promesse, aucun délai, aucun avis.

Compte rendu : ce qui est fait, capture de l'e-mail de test, ce qui attend l'accord de Rio.
```


---

## Partie 4 — Code LUMIERE20 et e-mail du mois (ajout du 4 décembre)

- **Code :** `LUMIERE20`, −20 % sur tout le catalogue, une utilisation par client, non cumulable avec MAISON15, compatible avec le cadeau offert. Actif jusqu'au 31 décembre 2026 ; recréé le 1er de chaque mois pour que chaque client puisse le réutiliser.
- **Lien qui applique le code tout seul :** `https://maisondoucecompagnie.com/discount/LUMIERE20`
- **E-mail prêt à envoyer :** `emails/lumiere20_decembre.html` (un seul visuel de marque, trois produits, un bouton, environ 6 Ko).
- **Objet :** Pas de prise près du lit ?
- **Texte d'aperçu :** −20 % avec le code LUMIERE20, réservé à nos clients.

### Consigne pour l'envoi (assistant Chrome ou Codex)

```text
Pour Maison Douce, dans Klaviyo :
1. Crée un segment « Clients ayant commandé » : a passé au moins 1 commande, et n'est ni désabonné ni supprimé.
2. Crée une campagne e-mail avec le code HTML du fichier emails/lumiere20_decembre.html. Objet : « Pas de prise près du lit ? ». Texte d'aperçu : « −20 % avec le code LUMIERE20, réservé à nos clients. » Expéditeur : Rio — Maison Douce, contact@maisondoucecompagnie.com.
3. Vérifie que le lien de désabonnement fonctionne (remplace la balise {% unsubscribe_link %} par celle de Klaviyo si besoin) et que les trois images s'affichent.
4. Envoie-toi un test, vérifie sur mobile, puis montre l'aperçu à Rio.
5. N'envoie la campagne qu'après l'accord de Rio. Ne modifie pas le statut d'abonnement des clients dans Shopify.
```
