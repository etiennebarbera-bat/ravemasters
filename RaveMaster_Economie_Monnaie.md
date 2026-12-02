# RaveMaster — proposition d’économie de monnaie en jeu

**Statut : proposition de réglage**, à tester en bêta. Les montants ci-dessous sont des unités de monnaie fictives, sans valeur en argent réel et sans achat réel activé dans le prototype.

## 1. Monnaie proposée : les « Pulsars » (PUL)

Une monnaie simple, thématique, non convertible et utilisable uniquement dans le jeu. Afficher séparément et sans confusion : solde PUL, monnaie achetée le cas échéant, monnaie gagnée en jeu, et prix en argent réel. Éviter toute promesse de valeur ou de revente.

## 2. Gains en jeu et cadence cible

Objectif de départ : un joueur régulier peut ouvrir environ **un booster Classique par jour** grâce aux défis, tandis que les gratuits et le temps de recharge restent indépendants de la boutique. Ne pas attribuer de PUL aux actions répétitives sans limite.

| Source / défi (exemples) | Récompense indicative | Limite indicative |
|---|---:|---|
| Connexion quotidienne | 25 PUL | 1 fois par jour |
| Répondre à 5 questions de quiz | 20 PUL | 1 fois par jour |
| Réussir 3 réponses de quiz | +15 PUL | 1 fois par jour, cumul plafonné |
| Compléter un défi thématique (ex. 5 cartes d’un même type révélées) | 40 PUL | 1 défi quotidien |
| Défi hebdomadaire (ex. 5 jours actifs ou 20 bonnes réponses) | 150 PUL | 1 fois par semaine |
| Premier set/collection de saison achevé | 100–300 PUL | Récompense ponctuelle, montant selon difficulté |

Plafond de départ conseillé : **60 PUL par jour** via les défis quotidiens et **250 PUL par semaine** via les défis hebdomadaires, hors récompenses ponctuelles. Afficher la progression et les plafonds avant de commencer. Ne pas pénaliser les joueurs qui ne se connectent pas chaque jour.

## 3. Tarifs proposés

| Article | Prix indicatif | Contenu / règle |
|---|---:|---|
| Booster Classique | **100 PUL** | 5 versions différentes par VersionID dans le booster; tirage selon les probabilités configurées. Aussi 10 gratuits à la création, puis 1 gratuit toutes les 2 h dans le prototype. |
| Booster Rare | **280 PUL** | 5 versions distinctes; garanties Rare selon la règle existante du prototype (2 minimum si le pool le permet, 3 avec 8 %, 4 avec 1 %). |
| Booster Légendaire | **650 PUL** | 5 versions distinctes; garanties Légendaires selon la règle existante (2 minimum si le pool le permet, 3 avec 8 %, 4 avec 1 %). |
| Carte Commune à l’unité | **80 PUL** | Choix explicite de la carte/variante disponible. |
| Carte Rare à l’unité | **350 PUL** | Choix explicite; pas de tirage aléatoire. |
| Carte Légendaire à l’unité | **1 000 PUL** | Choix explicite; proposer aussi une rotation de catalogue pour limiter l’avantage des joueurs anciens. |
| Carte Unique à l’unité | **3 000 PUL** | Choix explicite; disponibilité rare, sans enchère ni marché spéculatif au lancement. |

Les valeurs de tirage conditionnelles des boosters Rare/Légendaire ci-dessus reprennent la logique visible dans le prototype; elles doivent être confirmées contre les règles finales et publiées avec le contenu exact. Si une rareté garantie n’existe plus dans le pool éligible, le jeu doit annoncer le comportement de remplacement avant achat et ne jamais consommer une monnaie sans résultat clair.

## 4. Packs en argent réel — hypothèse à valider, aucun paiement implémenté

Exemple de grille dégressive, **à ne pas activer avant validation juridique, fiscale et des règles de chaque boutique**. Les bonus sont indiqués en PUL additionnels; le total est toujours affiché avant confirmation. Ne pas vendre des packs contenant directement un résultat aléatoire dans cette première version.

| Pack | Prix indicatif | PUL de base | Bonus | Total |
|---|---:|---:|---:|---:|
| Petit | 0,99 € | 100 | 0 % | 100 |
| Découverte | 4,99 € | 550 | +10 % (55) | 605 |
| Club | 9,99 € | 1 200 | +15 % (180) | 1 380 |
| Festival | 19,99 € | 2 600 | +20 % (520) | 3 120 |
| Headliner | 49,99 € | 7 000 | +25 % (1 750) | 8 750 |

À revoir avec les prix locaux, taxes incluses, conversion et arrondis selon les boutiques. Le prix unitaire effectif et le pourcentage de bonus doivent être calculables, visibles et cohérents. Éviter les compteurs d’urgence, les prix barrés artificiels, les récompenses quotidiennes conditionnées à l’achat et les interruptions insistantes.

## 5. Cohérence avec les probabilités et coût attendu

Le prototype emploie actuellement des poids de rareté par résultat de **70 Commune / 22 Rare / 7 Légendaire / 1 Unique**, et tire 5 VersionID sans doublon à l’intérieur d’un booster. Les poids sont renormalisés selon les raretés encore présentes dans le pool. Les boosters Rare et Légendaire ajoutent des garanties; ils ne doivent donc pas être présentés comme ayant les mêmes chances qu’un Classique.

Calculs indicatifs du Classique, au pool actuel (514 variantes disponibles : 345 Communes, 88 Rares, 54 Légendaires, 27 Uniques) :

- **Toute Légendaire** : avec une chance proche de 7 % par résultat, chance d’en obtenir au moins une dans un booster de 5 ≈ `1 − (1 − 0,07)^5 = 30,4 %`. Attente approximative : **3,3 boosters**, soit environ **326 PUL** à 100 PUL le booster.
- **Toute Unique** : avec une chance proche de 1 % par résultat, chance d’en obtenir au moins une dans un booster ≈ `1 − (1 − 0,01)^5 = 4,9 %`. Attente approximative : **20,2 boosters**, soit environ **2 020 PUL**.
- **Une Légendaire précise parmi les 54 variantes présentes** : approximation par résultat `7 % / 54`; environ **154 boosters** en moyenne au tarif Classique proposé, soit près de **15 400 PUL**.
- **Une Unique précise parmi les 27 présentes** : approximation `1 % / 27`; environ **540 boosters**, soit près de **54 000 PUL**.

Les calculs « une carte précise » sont des approximations (tirage sans doublon à l’intérieur du booster, pool qui se raréfie, rareté renormalisée, règles de disponibilité). Ils ne constituent pas une promesse de résultat. À l’inverse, les boosters Rare/Légendaire réduisent fortement le coût d’obtention d’une carte de la rareté garantie, mais ne garantissent **pas** une variante précise. C’est pourquoi les cartes à l’unité sont proposées à un prix supérieur au coût moyen d’obtention d’une carte de la rareté par booster : elles achètent la certitude du choix, pas un hasard plus favorable.

**Avant lancement**, calculer les probabilités à partir de la table effective de tirage, puis simuler chaque type de booster sur le pool réel, notamment lorsque certaines raretés sont épuisées ou filtrées. Publier les probabilités par emplacement et les garanties distinctement, y compris le taux d’obtention d’une variante précise si techniquement calculable. Recalculer dès que le pool ou les règles changent.

## 6. Anti-inflation et garde-fous d’équilibrage

1. **Sources plafonnées** : plafonds quotidiens/hebdomadaires, récompenses ponctuelles explicites; aucun farming illimité de quiz ni gain par simple rafraîchissement.
2. **Puits de monnaie lisibles** : boosters, cartes ciblées, cosmétiques non compétitifs et événements saisonniers. Ne pas rendre la progression de base dépendante des achats.
3. **Suivi de l’économie** : mesurer PUL créés/dépensés, médiane de solde, temps jusqu’au premier achat, taux de complétion, répétitions et écarts entre joueurs gratuits et payants. Fixer des seuils d’alerte avant lancement.
4. **Récompenses dupliquées** : décider clairement si une copie supplémentaire sert au jeu, peut être échangée ou convertie. Si conversion, taux faible, fixe et public; jamais une valeur laissant générer davantage de monnaie que le prix du tirage.
5. **Pas de marché réel ou de revente** au lancement. En cas d’échange entre joueurs ultérieur, mettre en place limites, journalisation, prévention des abus et analyse juridique.
6. **Ajustements transparents** : ne pas modifier silencieusement probabilités, prix ou garanties sur des achats en cours; conserver la version des règles applicable à chaque achat.
7. **Accessibilité et budget** : limites d’achat configurables, confirmation avant paiement, reçus, remboursement selon règles applicables, outils parentaux et absence de mécaniques de pression.

## 7. Points d’attention juridiques et boutiques

- Les boosters aléatoires payés peuvent relever des règles sur les **loot boxes** et/ou des règles de protection du consommateur, qui varient par pays, âge du public, possibilité d’échange/revente et mode de paiement. Obtenir un avis juridique dans chaque marché visé avant toute monétisation; ce document n’est pas un avis juridique.
- Examiner les règles en vigueur des boutiques (Apple App Store, Google Play et autres plateformes ciblées) au moment du dépôt : paiements intégrés, divulgation des probabilités des objets aléatoires payants, contrôle parental, classification d’âge, remboursements, taxes, monnaie virtuelle et modalités de présentation. Les politiques changent; vérifier la version en vigueur et conserver la preuve de conformité.
- Si des achats aléatoires sont proposés : afficher les chances **avant** achat, près du bouton de confirmation, avec les garanties, le nombre de tirages, la méthode de calcul, le contenu éligible et les limites de disponibilité; rendre les doublons et leur traitement explicites. Une présentation détaillée ne remplace pas la conformité légale locale.
- Éviter toute confusion entre PUL gagnés et PUL achetés. Montrer le prix réel dans la devise locale avant validation, le total du pack et tout bonus; appliquer les règles d’annulation, de remboursement, de consentement parental et de vérification d’âge applicables.
- Envisager une option de progression sans achat aléatoire (cartes à l’unité, défis, récompenses directes), particulièrement si le jeu vise des mineurs. Vérifier aussi les règles de publicité, données personnelles, accessibilité et obligations fiscales.

**Décision recommandée pour le prototype actuel :** conserver les boosters gratuits Classique seulement, ne pas activer les achats, et préparer le système de PUL sous forme de maquette sans transaction jusqu’à validation des probabilités finales, de l’économie et des exigences des marchés/boutiques visés.
