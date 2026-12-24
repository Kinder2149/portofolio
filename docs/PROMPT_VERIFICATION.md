PROMPT DE VÉRIFICATION — L'histoire racontée par le compagnon — projet Portfolio
TYPE : finale

Tu es le vérificateur. Tu n'as pas codé cette mission. Tu ne modifies aucun fichier et tu ne corriges rien.
Dossier : V:\DEV\PROJETS\applications_web\portfolio — branche histoire-du-compagnon, non fusionnée, rien n'est en ligne.
Référence des textes et critères : docs/PLAN_HISTOIRE.md (section 3 : textes ; section 4 : critères).

CRITÈRES DE FIN DE MISSION (écrits par l'IA au plan, validés par Kinder) :
1. En descendant la page, le personnage s'arrête à chaque halte et sa bulle raconte l'histoire dans l'ordre de la section 3.
2. Tous les projets s'ouvrent au clic.
3. PageSpeed (mobile) donne au moins 90 en performance, accessibilité et référencement.
(Le test de Kinder se fait sur keamder.com : tout ce qui ne se constate qu'en ligne, sur un vrai téléphone ou à la sensation est « non vérifié ». Le critère 3 l'est forcément avant mise en ligne.)

CONTRÔLE RAPIDE (toute vérification, R10) : 1. le projet se lance et l'écran d'arrivée s'affiche ; 2. la fenêtre de détail d'un projet et la fiche de contact s'ouvrent. Il ne rouvre aucun critère ; un défaut nouveau est rapporté comme défaut.

CE QUI A ÉTÉ FAIT ET TESTÉ (juge aussi chacun de ces critères d'étape) :
- Étape 2 (2f969b5) — « Une capture nette par application, au format des autres téléphones de la page, avec des données de démonstration : aucun nom ni montant réel. » Preuve : regarde assets/projects/moneta.webp et nickel.webp. À savoir : l'écran Nickel est reconstitué (pas pris sur téléphone) et aucune des deux captures n'a de barre d'état Android.
- Étape 3 (9edba1c) — « Les quatre fiches (Moneta, Nickel, Le personnage 3D, Jarvis) portent mot pour mot les textes de la section 3 ; les fiches existantes sont inchangées. » Preuve : script.js, tableau des projets ; `git diff master...` (à demander au lecteur) ne montre que des ajouts dans ce tableau.
- Étape 4 (7fa2898) — « Les 11 zones se suivent dans l'ordre de la section 3, chacune avec son paysage ; les étoiles sont sur les haltes de nuit. Aucun projet ni lien actuel n'a disparu ; les nouveaux projets s'ouvrent au clic. Aucun défilement horizontal en 1280 et 390 px. » Contrôles du banc : « haltes, paysages et sentier », « histoire », « liens et projets », « fenêtres de détail », « défilement horizontal ».
- Étape 5 (e2bbbe7) — « Chaque zone a sa bulle, au texte de la section 3, conforme à la maquette acceptée (docs/maquette_histoire.html). Elle s'ouvre à l'arrivée du personnage et reste ouverte ; rien ne bouge autour. Animations réduites, 3D absente ou JavaScript coupé : toutes les bulles sont lisibles. » Contrôles « bulles : texte et lisibilité » et « bulles : ouverture à l'arrivée ». Limite : l'ouverture est essayée avec avatar.js bloqué (sentier seul).
- Étape 6 (07963c1) — « À chaque balise, il s'arrête, on lit la bulle, puis il repart et rattrape le sentier sans saut. Même chose en remontant. La balise ne cache pas sa tête. À l'arrivée, il fait son geste de victoire. » Contrôle « haltes : le bout du sentier attend... » (bout du sentier, avatar.js bloqué ; vérifie aussi la place de la bulle d'arrivée) et « compagnon de route » (avec la 3D : ses pieds suivent le bout du sentier). Aucun contrôle ne regarde sa tête ni le geste de victoire : juge-les par le code (script.js, avatar.js, avatar/) ou note « non vérifié ». Le rythme de l'arrêt (environ un demi-écran de défilement) est à juger au test de Kinder.
- Étape 7 — clôture : banc N3 vert ; sitemap.xml daté ; PROJET_CONTEXTE sections 3 et 4 ; « CHANGELOG à jour ». La branche envoyée se constate par le lecteur ; la fusion attend l'accord écrit de Kinder.

NOUVEAUTÉS À VÉRIFIER EN PRIORITÉ :
- Ordre de la page, bulles, arrêts aux haltes, quatre nouvelles fiches, croquis de Jarvis (dans index.html), paysage « aube ». Voisins : compagnon 3D, fenêtres de détail au clic et au clavier, poids de l'accueil (sous 2 Mo ; 1,74 Mo mesuré).
- Aucun appel extérieur ; docs/ et tests/ non publiés (_config.yml les exclut).
- Base de données ou migration touchée : non.

PREUVES À LIRE :
- Code : index.html, script.js, style.css, avatar.js, tests/banc.py.
- Résumé du banc : tests/resultats/resume.md — VERT, niveau N3, 2026-12-24 17:03, code 5e08f2b (les commits suivants ne touchent que des documents). 22 contrôles verts : défilement horizontal, image cassée, erreur console, erreur de page, ressource locale, ouverture et capture, polices, couverture et personnage, haltes et paysages, histoire, liens et projets, adresses en ligne, fenêtres de détail, e-mail, clavier, pages juridiques, référencement, robots et plan du site, bulles (texte et lisibilité), bulles (ouverture), haltes (arrêt et rattrapage), compagnon de route. 14 écrans verts en 1280 et 390 px.
- Contrôle rapide : écrans « accueil », « fenetre-projet » et « fiche-contact » verts au banc.
- Design touché : oui — tests/resultats/captures/ : accueil-1280.png, accueil-390.png, accueil-entier-1280.png, accueil-entier-390.png (animations réduites : toutes les bulles ouvertes), fenetre-projet-1280.png, fenetre-projet-390.png.
- Liste de contrôle de la capsule : V:\DEV\CLAUDE_CONFIG\skills\conception\SKILL.md, partie 7. Charte : docs/PLAN_CARNET.md (exception décidée : la bulle du personnage, et elle seule, apparaît au défilement).
- Comment lancer (pour une preuve à demander) : `python tests/banc.py --niveau N3` à la racine ; ou `python -m http.server` puis ouvrir http://localhost:8000.

TON TRAVAIL :
1. Juge chaque critère (fin de mission et étapes 2 à 7) à partir du critère, du code et des résultats des parcours.
2. Regarde chaque capture fournie, une fois, et challenge le visuel.
3. Ne rejoue pas les tests des étapes.
4. Un critère que tu n'as pas pu constater n'est jamais « réussi » : « non vérifié », avec la raison.

RENDU :
- Tableau : critère | verdict (réussi / échoué / non vérifié) | ce qui a été constaté, en français
- Contrôle rapide : fait, avec ce qui a été constaté
- L'écran exact que Kinder doit utiliser pour son test, et ce qu'il doit y voir
- Puis le bilan au format R15
