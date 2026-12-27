# E-mails automatiques Shopify (« factures ») — Maison Douce

Ces e-mails partent tout seuls à chaque commande, à TOUS les clients, abonnés ou non.
Ils se règlent dans **Shopify > Paramètres > Notifications**. Aucun outil d'API n'y donne accès : il faut le faire à la main (10 minutes) ou le confier à l'assistant Chrome.

## Étape 1 — Logo et couleur (vaut pour tous les e-mails et la facture)
Paramètres > Notifications > Notifications client > **Personnaliser les modèles d'e-mail**
- Logo : `maison-douce-logo-bordeaux-drapeau-20261028.png` (Contenu > Fichiers), largeur **180 px**
- Couleur d'accentuation : **#5E2733**
- Enregistrer.

## Étape 2 — Confirmation de commande
Notifications client > **Confirmation de commande** > Modifier le code.
1. Chercher la phrase `Merci pour votre achat` et la remplacer par :
   `Merci{% if customer.first_name %} {{ customer.first_name }}{% endif %}, votre commande est bien enregistrée`
2. Chercher la phrase qui commence par `Nous préparons votre commande` et la remplacer par :
   `Nous préparons votre colis. Vous recevrez un e-mail avec votre numéro de suivi dès son expédition. La livraison prend 5 à 8 jours ouvrés.`
3. Chercher `<table class="row footer">` et coller, juste AVANT cette ligne, tout le contenu de `bloc_confirmation_commande.liquid`.
4. Cliquer sur **Aperçu**, puis **Envoyer un e-mail de test**. Enregistrer seulement si l'aperçu est correct.

## Étape 3 — Confirmation d'expédition
Notifications client > **Confirmation d'expédition** > Modifier le code.
1. Chercher `<table class="row footer">` et coller juste AVANT le contenu de `bloc_expedition.liquid`.
2. Aperçu, test, Enregistrer.

## Ne pas toucher
- Le reste du code (liste des articles, totaux, adresses) : c'est Shopify qui le remplit.
- En cas d'erreur : bouton **Rétablir la valeur par défaut** en bas du modèle.

## À savoir
- Le code LUMIERE20 est renouvelé le 25 de chaque mois : le bloc ne contient aucune date, il reste donc juste toute l'année.
- Si un jour le code ou la remise change, ce bloc est à corriger ici aussi.

## Consigne pour l'assistant Chrome
```text
Pour Maison Douce, dans Shopify > Paramètres > Notifications. Suis LISEZ-MOI.md du dossier emails/notifications, étapes 1 à 3, dans l'ordre.
- Ne modifie que les deux phrases indiquées et n'ajoute que les deux blocs fournis, sans les réécrire.
- Avant chaque Enregistrer : ouvre l'aperçu, vérifie le logo, la couleur bordeaux, le bloc −20 % LUMIERE20 et qu'aucun code Liquid n'apparaît en clair.
- Envoie un e-mail de test de chaque modèle à contact@maisondoucecompagnie.com.
- Si une phrase à remplacer est introuvable, ne devine pas : laisse-la, colle seulement le bloc, et signale-le.
Compte rendu : ce qui est enregistré, ce qui n'a pas pu l'être, captures des deux aperçus.
```
