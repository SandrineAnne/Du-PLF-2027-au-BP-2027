# Simulateurs PLF 2027 pour les collectivités

Deux outils gratuits pour chiffrer l’effet du projet de loi de finances (PLF) 2027, du PLFSS et de la hausse des cotisations CNRACL sur le budget d’une collectivité, avec les données publiques.

| Outil | Fichier | Couverture |
|---|---|---|
| Départements | `departements.html` | 95 départements de métropole |
| Communes et intercommunalités | `communes-intercommunalites.html` | 34 961 communes, 1 230 intercommunalités, budgets annexes compris |

**Utiliser en ligne** : ouvrez la page d’accueil du site (GitHub Pages), puis choisissez l’outil.

**Utiliser hors ligne** : téléchargez le fichier HTML et ouvrez-le dans un navigateur récent (Edge, Chrome, Firefox, Safari). Aucune installation, aucune connexion nécessaire.

## En un coup d’œil

![Effort estimé des collectivités en 2027 selon la version du texte](visuels/effort-par-version.png)

*Le texte engagé par 49.3 le 11 décembre revient presque à la copie du Gouvernement : environ 5,6 Md€ d’effort en 2027, contre 2,2 Md€ dans la version du Sénat. Totaux des simulateurs, état au 12 décembre 2026.*

| | |
|---|---|
| ![Carte de l’effort par habitant](visuels/communes-carte.png) | ![Résultat pour une commune](visuels/communes-resultat.png) |
| **La France, commune par commune** : effort par habitant, puis liste des communes d’un département. | **Le résultat d’une collectivité** : effet sur l’épargne brute, taux d’épargne, désendettement, pont d’épargne mesure par mesure. |
| ![Résultat pour un département](visuels/departements-resultat.png) | ![Perspective BP 2027](visuels/communes-perspective-bp2027.png) |
| **Les départements** : effet du PLF et du PLFSS, fourchette, solidité du chiffrage, données à renseigner. | **Du BP 2026 au BP 2027** : vos propositions 2027 et les mesures du texte, export Excel. |

![Diapositive de la présentation aux élus](visuels/presentation-elus.png)

*Une présentation prête pour les élus, calculée avec les chiffres de la collectivité : ici, l’effort selon chaque version du texte.*

## Ce que font les outils

- Effet de chaque mesure du PLF 2027 sur l’épargne brute et le FCTVA, selon la version du texte : texte déposé, votes de l’Assemblée, version du Sénat, ordonnance, 49.3.
- Épargne, taux d’épargne, encours, capacité de désendettement ; prospective 2027-2029.
- Perspective BP 2027 : BP 2026, propositions 2027 saisies ou importées (Excel .xlsx, CSV, copier-coller), saisie par chapitres M57, export Excel, enregistrement dans un fichier à transmettre.
- Note de synthèse imprimable, paragraphe pour le rapport d’orientation budgétaire, présentation pour les élus.
- Communes et intercommunalités : budget principal, budgets annexes ou consolidé ; commune et part de l’intercommunalité ; FDPTP et fonds départemental des droits de mutation ; dotations nouvelles (articles 85 et 87) ; mode simplifié pour les petites communes.

## Confidentialité

Tout fonctionne dans le navigateur. Les fichiers importés et les saisies restent sur le poste de l’utilisateur ; rien n’est transmis.

## Sources des données

- Chiffrage du PLF 2027 par collectivité, texte déposé : Bouilland Poilbout Avocats, data.gouv.fr.
- Comptes 2018-2025 des collectivités : OFGL, data.ofgl.fr.
- Balances comptables 2025 des communes : DGFiP, data.economie.gouv.fr.
- Textes et amendements : Assemblée nationale et Sénat (texte adopté par le Sénat, liste des amendements retenus pour le 49.3).
- Fonds de carte : IGN Admin Express.

Toutes ces données sont publiées sous Licence Ouverte 2.0 (Etalab).

## Limites

- Estimations sur des textes en cours d’examen : elles ne valent pas notification.
- Plusieurs mesures sont réparties faute de clé publiée ; leur fiabilité est indiquée dans les outils.
- Version du Sénat : le rang de chaque collectivité pour la CPEB est approché à partir du chiffrage du texte déposé, puis recalé sur le total de 1,5 Md€ annoncé ; l’outil trouve environ 5 300 communes contributrices, contre environ 4 000 annoncées.
- Lecture 49.3 : la baisse du FCTVA rétablie est appliquée avec la moindre baisse nationale (71 M€ sur 2,1 Md€), faute de détail par collectivité ; le barème de la CPEB et la seconde partie du PLF ne sont pas encore engagés (copie initiale par défaut).
- Les dotations nouvelles du bloc communal (articles 85 et 87) s’ajoutent sur déclaration : leurs critères ne sont pas applicables avec les données publiques.
- Certaines communes comptabilisent le fonds départemental des droits de mutation avec un an de décalage ou sur un autre compte : elles apparaissent sans montant.

## Retours de test

Chaque outil propose, dans « Prise en main », un compte rendu de test à copier. Ouvrez une *issue* sur ce dépôt ou écrivez à l’auteur.

## Mises à jour

L’état des textes est daté dans chaque outil. Les chiffres seront actualisés après l’engagement de la seconde partie du PLF et l’adoption définitive.

**12 décembre 2026** : version du Sénat adoptée le 9 décembre (CPEB selon les taux progressifs de l’article 37 : communes et intercommunalités les moins riches exonérées, la moitié des départements exonérée) ; lecture 49.3 recalée sur la liste officielle des amendements retenus le 11 décembre : baisse du FCTVA rétablie, avec le taux de 16,404 % gardé pour les écoles, les SDIS, la voirie et la transition écologique ; CPEB maintenue mais restituable en 2028 (barème à venir en seconde partie) ; au PLFSS, hausse de 3 points de la cotisation CNRACL rétablie et fraction de CSG des départements portée à 500 M€. Correction : la perspective BP 2027 affiche désormais la version du texte choisie. Ajout de visuels.

**4 décembre 2026** : état des textes après les votes du Sénat du 28 novembre (CPEB ramenée à 1,5 Md€, rabot supplémentaire des variables d’ajustement rejeté), l’échec de la commission mixte paritaire sur le PLFSS et la délibération du Conseil des ministres sur le 49.3. Départements : l’écrêtement de la TVA porte désormais sur les fractions foncier bâti et CVAE (article 36) ; version « Sénat » avec une CPEB au plus divisée par deux.

## Licence

Code sous licence MIT (voir `LICENSE`). Données sous Licence Ouverte 2.0.
