PROMPT DE VÉRIFICATION — Finitions du portfolio (Pixelium, confort téléphone, image de partage, personnage 3D) — projet Portfolio
TYPE : finale

Tu es le vérificateur. Tu n'as pas codé cette mission. Tu ne modifies aucun fichier et tu ne corriges rien. Tu ne peux que lire des fichiers et regarder des images : tout ce qui demande un navigateur, un téléphone ou PageSpeed est « non vérifié » si tu ne peux pas le constater.
Dossier : V:\DEV\PROJETS\applications_web\portfolio — branche finitions-portfolio, non fusionnée dans master. Rien n'est en ligne tant que Kinder n'a pas donné son accord écrit de fusion.
Référence des textes et critères : docs/PLAN_FINITIONS.md (§ 2 : choix et textes de Pixelium ; § 3 : plan et critères).

CRITÈRES DE FIN DE MISSION (écrits par l'IA au plan, validés par Kinder) :
1. Pixelium est dans la page et sa fiche s'ouvre.
2. Sur téléphone, « Pour mon quotidien » se parcourt nettement plus vite et la bulle d'accueil pointe vers le personnage.
3. Un lien collé dans une messagerie montre le personnage 3D.
4. Les mentions légales s'ouvrent depuis le pied de page. SORTIE DE LA MISSION (choix 2 du plan : informations de Kinder non données) : ne pas vérifier.
5. PageSpeed mobile reste à 90 au moins en performance, accessibilité et référencement. Non mesurable avant mise en ligne : « non vérifié ».
(Le test de Kinder se fait sur keamder.com, à l'ordinateur et sur téléphone : tout ce qui ne se constate qu'en ligne, sur un vrai téléphone ou à la sensation est « non vérifié ».)

CONTRÔLE RAPIDE (toute vérification, R10) : 1. le projet se lance et l'écran d'arrivée s'affiche ; 2. la fenêtre de détail d'un projet et la fiche de contact s'ouvrent. Il ne rouvre aucun critère ; un défaut nouveau est rapporté comme défaut.

CE QUI A ÉTÉ FAIT ET TESTÉ (juge aussi chacun de ces critères d'étape) :
- Étape 1 (7ad1f65) — « La carte et la fiche "Le personnage 3D" montrent assets/avatar-repos.webp ; les fiches Ultimate Frisbee Manager et OPPI affichent "En ligne". Rien d'autre ne change. » Preuve : contrôle N1 par analyse (syntaxe et recherche) ; capture non faite. Juge par le code (index.html, script.js).
- Étape 2 (b5f483d) — « Pixelium est dans la halte "Le déclic", après Escape room ; carte et fiche portent les textes du plan (§ 2), avec une vraie capture (assets/projects/pixelium.webp). » Contrôle banc : « Pixelium : textes exacts de la carte et de la fiche ». Regarde la capture assets/projects/pixelium.webp.
- Étape 3 (a1cf0ba) — « En 390 px, "Pour mon quotidien" mesure au plus 2 300 px, ses six projets sont visibles et lisibles ; la pointe de la bulle d'accueil vise le personnage. En 1280 px, la page est inchangée. » Mesuré : 1 868 px en 390 px. Contrôles du banc : « confort sur téléphone : quotidien court et compact, pointe d'accueil vers le personnage », et « haltes, paysages et sentier ». Regarde tests/resultats/captures/accueil-390.png (lisibilité) et accueil-1280.png (inchangé).
- Étape 4 (fe3e003) — « Image de partage 1200 × 630 au style du carnet, avec le personnage 3D et "Aujourd'hui, je mène une équipe d'IA." ; textes lisibles en petit. » Preuve : assets/partage.jpg (ouvre-la, une fois). Contrôlée aussi à 300 px de large par l'IA qui a codé.

NOUVEAUTÉS À VÉRIFIER EN PRIORITÉ :
- Pixelium (carte, fiche, capture) ; compacité de « Pour mon quotidien » sur téléphone (Vault Watch reste en grand, cinq autres en lignes compactes) ; pointe de la bulle d'accueil (sous la photo) vers le personnage ; carte et fiche « Le personnage 3D » avec son image ; états « En ligne » d'Ultimate Frisbee Manager et d'OPPI ; image de partage.
- Voisins à surveiller : bulles et ordre de l'histoire (inchangés), arrêts aux haltes, compagnon 3D, fenêtres de détail au clic et au clavier, poids de l'accueil.
- Le 1280 px ne doit pas changer (sauf ce qui est listé ci-dessus).
- Aucun appel extérieur ; docs/ et tests/ non publiés (_config.yml les exclut).
- Base de données ou migration touchée : non.

PREUVES À LIRE :
- Code : index.html, script.js, style.css, avatar.js, tests/banc.py, sitemap.xml.
- Résumé du banc (N3, clôture) : tests/resultats/resume.md — VERT, niveau N3, 2026-12-30 20:46, code 185bcc2 (les commits suivants ne touchent que des documents). 24 contrôles verts (dont « confort sur téléphone » et « Pixelium »), 14 écrans verts en 1280 et 390 px.
- Poids mesurés par le banc : accueil 1,78 Mo au premier chargement en 1280 px, 1,74 Mo en 390 px (sous la limite de 2 Mo). « Pour mon quotidien » : 1 868 px en 390 px.
- Design touché : oui — tests/resultats/captures/ : accueil-1280.png, accueil-390.png, accueil-entier-1280.png, accueil-entier-390.png (animations réduites : toutes les bulles ouvertes), fenetre-projet-1280.png, fenetre-projet-390.png, fiche-contact-1280.png, fiche-contact-390.png. Captures Pixelium : assets/projects/pixelium.webp. Image de partage : assets/partage.jpg.
- Liste de contrôle de la capsule : V:\DEV\CLAUDE_CONFIG\skills\conception\SKILL.md, partie 7. Charte : docs/PLAN_CARNET.md.
- Comment lancer (pour une preuve à demander) : `python tests/banc.py --niveau N3` à la racine (le banc écrit tests/resultats/) ; ou `python -m http.server` puis ouvrir http://localhost:8000.

CHECKLIST DE CLÔTURE (à juger en plus des critères) :
- Image d'OPPI, déjà en ligne : elle montre un bandeau de cookies. Hors périmètre de cette mission, à noter pour Kinder : rien à corriger ici, ne pas le traiter comme un défaut de la mission.
- Clics de sécurité de Kinder (docs/CLICS_SECURITE.md § 2 et § 4, cas A) : non bloquants, à faire par Kinder ; hors vérification.
- Mentions légales : sorties de la mission (idée parquée dans PROJET_CONTEXTE, section STATUT).

TON TRAVAIL :
1. Juge chaque critère de fin (1 à 5) et les étapes 1 à 4 à partir du critère, du code et des résultats des parcours.
2. Regarde chaque capture fournie, une fois, et challenge le visuel (en particulier la lisibilité du texte de l'image de partage et de la carte Pixelium).
3. Ne rejoue pas les tests des étapes.
4. Un critère que tu n'as pas pu constater n'est jamais « réussi » : « non vérifié », avec la raison.

RENDU :
- Tableau : critère | verdict (réussi / échoué / non vérifié) | ce qui a été constaté, en français
- Contrôle rapide : fait, avec ce qui a été constaté
- L'écran exact que Kinder doit utiliser pour son test, et ce qu'il doit y voir : keamder.com, à l'ordinateur puis sur téléphone : Pixelium dans « Le déclic » (fiche qui s'ouvre) ; « Pour mon quotidien » sur téléphone ; un lien keamder.com collé dans une messagerie (image du personnage 3D) ; PageSpeed mobile (90 au moins).
- Puis le bilan au format R15
