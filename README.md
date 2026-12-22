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

*Les textes engagés par 49.3 reviennent presque à la copie du Gouvernement : environ 5,4 Md€ d’effort en 2027, contre 2,2 Md€ dans la version du Sénat. Totaux des simulateurs, état au 18 décembre 2026.*

| | |
|---|---|
| ![Carte de l’effort par habitant](visuels/communes-carte.png) | ![Résultat pour une commune](visuels/communes-resultat.png) |
| **La France, commune par commune** : effort par habitant, puis liste des communes d’un département. | **Le résultat d’une collectivité** : effet sur l’épargne brute, taux d’épargne, désendettement, pont d’épargne mesure par mesure. |
| ![Résultat pour un département](visuels/departements-resultat.png) | ![Perspective BP 2027](visuels/communes-perspective-bp2027.png) |
| **Les départements** : effet du PLF et du PLFSS, fourchette, solidité du chiffrage, données à renseigner. | **Du BP 2026 au BP 2027** : vos propositions 2027 et les mesures du texte, export Excel. |

![Diapositive de la présentation aux élus](visuels/presentation-elus.png)

*Une présentation prête pour les élus, calculée avec les chiffres de la collectivité : ici, l’effort selon chaque version du texte.*

## Nouveautés du 15 décembre en images

| | |
|---|---|
| ![Effort des collectivités selon la version du texte](visuels/nouveautes/1-le-49-3-chiffre.png) | ![La perte d’un département traduite en impacts concrets](visuels/nouveautes/2-impacts-departement.png) |
| **Le 49.3 du 14 décembre, déjà chiffré** : 5,6 Md€ d’effort pour les collectivités, contre 2,2 Md€ dans la version du Sénat. | **La perte traduite** : mois de RSA, de PCH, de contribution au SDIS, part de l’investissement routier. |
| ![La perte d’une ville traduite en impacts concrets](visuels/nouveautes/3-impacts-commune.png) | ![Le communiqué de presse produit par l’outil](visuels/nouveautes/4-communique-de-presse.png) |
| **Pour une commune** : euros par habitant, semaines de salaires, part de l’équipement et de la DGF. | **Le communiqué de presse**, chiffré pour la collectivité, à relire et compléter. |
| ![Les alertes sur les données à compléter](visuels/nouveautes/5-alertes-donnees.png) | |
| **Les alertes à l’ouverture** : ce qui manque pour un chiffrage fiable, avec un bouton pour le compléter. | |

*Exemples réels anonymisés (un département de 620 000 habitants, une ville de 120 000 habitants), version 49.3, état des textes au 15 décembre 2026. Ordres de grandeur, pas des coupes décidées.*

## Ce que font les outils

- Effet de chaque mesure du budget 2027 adopté (loi de finances et loi de financement de la sécurité sociale) sur l’épargne brute et le FCTVA ; chaque mesure peut être cochée ou décochée.
- Épargne, taux d’épargne, encours, capacité de désendettement ; prospective 2027-2029.
- Perspective BP 2027 : BP 2026, propositions 2027 saisies ou importées (Excel .xlsx, CSV, copier-coller), saisie par chapitres M57, export Excel, enregistrement dans un fichier à transmettre.
- Note de synthèse imprimable, paragraphe pour le rapport d’orientation budgétaire, présentation pour les élus.
- Projet de communiqué de presse chiffré, avec des équivalences concrètes tirées des comptes publics de la collectivité (mois d’allocations RSA, d’APA ou de PCH pour un département ; salaires, investissement, DGF pour une commune ou une intercommunalité) ; citation et demandes à rédiger.
- Alertes dès l’ouverture sur les données à compléter pour un chiffrage fiable (fonds de sauvegarde 2026 pour un département ; DGF 2027, évolution du budget, effets 2026, fonds de soutien pour une commune).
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

- Estimations sur le texte adopté : elles ne valent pas notification.
- Plusieurs mesures sont réparties faute de clé publiée ; leur fiabilité est indiquée dans les outils.
- Texte adopté : la baisse du FCTVA est appliquée avec la moindre baisse nationale (71 M€ sur 2,1 Md€), faute de détail par collectivité ; la CPEB reprend le barème de la copie initiale (chiffrage BP Avocats), sans prélèvement sous 10 000 €.
- Les dotations nouvelles du bloc communal (articles 85 et 87) s’ajoutent sur déclaration : leurs critères ne sont pas applicables avec les données publiques.
- Certaines communes comptabilisent le fonds départemental des droits de mutation avec un an de décalage ou sur un autre compte : elles apparaissent sans montant.

## Retours de test

Chaque outil propose, dans « Prise en main », un compte rendu de test à copier. Ouvrez une *issue* sur ce dépôt ou écrivez à l’auteur.

## Mises à jour

L’état des textes est daté dans chaque outil. Les chiffres seront actualisés après l’adoption définitive.

**22 décembre 2026** : projections 2028-2029 des départements. La loi de financement de la Sécurité sociale 2027 (article 38) généralise au 1er janvier 2028 le forfait global unique des Ehpad : l’ARS finance seule les soins et la dépendance, le département ne verse plus l’APA en établissement et reverse à l’État un montant figé. Le Gouvernement chiffre le gain à 155 M€ par an pour les départements (exposé de son amendement n° 1359). L’outil le répartit au prorata de l’APA en établissement 2024 (DREES) entre les départements qui n’expérimentent pas déjà la réforme ; les 23 expérimentateurs restent à 0. Gain supposé stable en 2029, réglable page Prospective. Calendrier : adoption définitive du 18 décembre. Chiffres 2027 inchangés.

**18 décembre 2026, après-midi** : le texte étant stabilisé, les outils ne proposent plus qu’une version, le budget 2027 adopté par 49.3 ; les versions déposée, Assemblée, Sénat et ordonnance sont retirées, ainsi que la borne « Sénat » de la fourchette. Les hypothèses des projections 2028-2029 restent réglables. La présentation pour les élus est calculée sur le texte adopté (elle reprenait la copie initiale) ; communiqués au présent. Chiffres 2027 inchangés.

**18 décembre 2026** : PLF et PLFSS adoptés en nouvelle lecture le 16 décembre, rejetés par le Sénat le même jour ; ultimes motions de censure le 18, adoption définitive attendue dans la version du 16. Départements : le budget de la Sécurité sociale adopté relève de 200 M€ le concours PCH de la CNSA (article 13, VII), réparti dans l’outil au prorata des concours PCH 2025 inscrits dans la loi ; la CSG versée aux départements est portée à 500 M€, neutre car les concours baissent d’autant. Effort des départements dans la version 49.3 : environ 1,1 Md€ (1,3 Md€ auparavant). Aides exceptionnelles : enveloppe annoncée de 100 M€, non comptée. Communes et intercommunalités : chiffres inchangés.

**15 décembre 2026, midi** : vérification sur le [texte officiel](https://www.assemblee-nationale.fr/dyn/17/textes/l17b3609-n1_rapport-fond) publié par l’Assemblée (seconde partie et ensemble du PLF, articles 35, 84 à 87). Il confirme les chiffres de 2027 : barème de la CPEB identique à la copie initiale, seul le seuil passe de 5 000 à 10 000 € ; DILICO reversé par cinquièmes jusqu’en 2031 ; aides exceptionnelles aux départements sans montant ; fonds de sauvegarde absent. Corrections : la prospective 2028-2029 des départements compte désormais le reversement de 90 % de la CPEB l’année suivante (57 départements concernés) ; le taux plein du FCTVA vise « certaines dépenses liées aux bâtiments scolaires », selon des comptes fixés par arrêté (et non la seule rénovation) ; le montant de 80 M€ du fonds de l’article 87 n’est pas fixé par la loi.

**15 décembre 2026** : 49.3 du 14 décembre sur la partie dépenses du PLF et du PLFSS, après le rejet des motions de censure sur les recettes. Lecture 49.3 : CPEB à son niveau initial avec un seuil de prélèvement relevé de 5 000 à 10 000 € (4 482 communes et 20 intercommunalités de plus exonérées, 32 M€), mise en réserve en 2027 et restitution de 90 % en 2028 ; étalement du DILICO sur cinq ans rétabli ; fonds de sauvegarde des départements non abondé (aides exceptionnelles) ; fonds de soutien de l’article 87 ouvert aux intercommunalités (80 M€ selon la Banque des Territoires) ; taux de FCTVA de 16,404 % gardé pour certaines dépenses des bâtiments scolaires et des SDIS, la voirie et la transition écologique. Ajouts : page « Communiqué de presse » avec impacts concrets, alertes sur les données à compléter.

**12 décembre 2026** : version du Sénat adoptée le 9 décembre (CPEB selon les taux progressifs de l’article 37 : communes et intercommunalités les moins riches exonérées, la moitié des départements exonérée) ; lecture 49.3 recalée sur la liste officielle des amendements retenus le 11 décembre : baisse du FCTVA rétablie, avec le taux de 16,404 % gardé pour les écoles, les SDIS, la voirie et la transition écologique ; CPEB maintenue mais restituable en 2028 (barème à venir en seconde partie) ; au PLFSS, hausse de 3 points de la cotisation CNRACL rétablie et fraction de CSG des départements portée à 500 M€. Correction : la perspective BP 2027 affiche désormais la version du texte choisie. Ajout de visuels.

**4 décembre 2026** : état des textes après les votes du Sénat du 28 novembre (CPEB ramenée à 1,5 Md€, rabot supplémentaire des variables d’ajustement rejeté), l’échec de la commission mixte paritaire sur le PLFSS et la délibération du Conseil des ministres sur le 49.3. Départements : l’écrêtement de la TVA porte désormais sur les fractions foncier bâti et CVAE (article 36) ; version « Sénat » avec une CPEB au plus divisée par deux.

## Licence

Code sous licence MIT (voir `LICENSE`). Données sous Licence Ouverte 2.0.
