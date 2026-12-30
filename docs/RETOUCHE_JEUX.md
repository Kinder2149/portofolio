# Retouche « La 3D » et « Jeux mobiles » (mode retouche, R83)

Écrite au relais du 2026-12-30. Rien n'est encore modifié sur le site. Mission concernée : « Finitions du portfolio et mentions légales », toujours en attente du test de Kinder.

## Demande de Kinder, mot pour mot

« Pour Pixellium, Mello qui arrive, paperclip ( on le verra en double) ça va dans jeux mobile, Et longlet déclic est plutot "3D" »

## Contexte

- Kinder ne code pas : français, termes fonctionnels ; aucun texte du site ne doit laisser croire le contraire.
- Fusionner dans `master` met en ligne (keamder.com). Les finitions sont en ligne depuis le 2026-12-30.
- PageSpeed mobile mesuré par Kinder le 2026-12-30 après la mise en ligne : 100 en performance, accessibilité, bonnes pratiques et SEO. Critère constaté, à noter dans la fiche. Le reste de son test (téléphone, messagerie) n'est pas validé.
- Mello : jeu de lettres terminé en version privée, pas publié sur le Play Store.
- L'ordre de l'histoire et les autres bulles restent inchangés.
- Travailler soi-même (pas de session mère), sur la branche `finitions-portfolio`, propre et contenant `origin/master` (vérifié le 2026-12-30).
- À lire : bloc STATUT de `PROJET_CONTEXTE.md`, charte de `docs/PLAN_CARNET.md`, `V:\DEV\CLAUDE_CONFIG\skills\conception\SKILL.md`.

## À faire (`index.html`, `script.js`, `style.css`, `tests/banc.py`)

1. Halte 2 « Le déclic » : titre « La 3D », bulle inchangée. Elle ne garde qu'Escape room et Le personnage 3D, remis côte à côte proprement.
2. Nouvelle halte « Jeux mobiles » juste après, avant « Pour mon quotidien » : ClipFactory Empire, Pixelium, Mello, dans cet ordre. ClipFactory reste aussi dans « Tout part d'un trombone » (doublon voulu, même fiche). Pixelium garde ses textes.
   Bulle proposée : « Les jeux, j'y reviens toujours. Je les imagine, l'IA les code, et ils tiennent dans la poche. »
3. Mello, carte et fiche. Carte : « Un jeu de lettres tout en calme, sans publicité. » Détail : « Un jeu de lettres sur Android, dans un univers de bord de mer. Pas de publicité, juste le plaisir des mots. » État : « Arrive bientôt ».
   Capture : un écran de jeu de `V:\DEV\PROJETS\applications_mobile\Mello\docs\captures` (lecture seule ; par exemple `jeu-trace.png`, à regarder avant), convertie en `assets/projects/mello.webp`. Aucune photo de famille, aucun prénom ni mention de la famille (vérifier l'image à l'œil ; se méfier des écrans « photo »).
4. 12 zones au lieu de 11 : un paysage distinct de plus dans `HALTES`, étoiles sur les haltes de nuit, repères renumérotés, alternance gauche/droite conservée.

## Repères dans le code (lus le 2026-12-30)

- `script.js` : `HALTES` est indexé par zone (ajout en position 3) ; `etoiles` teste `i===7` (devient 8).
- `script.js` : au retour d'une fenêtre, le curseur va au premier titre du projet dans la page ; avec le doublon, il doit revenir au titre de la zone cliquée.
- `index.html` : les classes `droite` alternent ; en insérant une zone, inverser toutes les suivantes. La halte « Et avant l'IA ? » a son propre repère.
- `tests/banc.py` : `haltes.length !== 11` → 12 ; étoiles `'6,7'` → `'7,8'` ; `HISTOIRE` ; `BULLES` ; `[False] * 10` → 11 et `range(1, 11)` → `range(1, 12)` ; `confort_telephone` vise `nth(2)` → `nth(3)` ; `PROJETS` + Mello ; le décompte des titres au clavier compte ClipFactory deux fois.

## Critère

En 1280 et 390 px : les 12 zones dans le bon ordre, chacune avec son paysage et sa bulle ; le personnage s'arrête à la nouvelle halte ; les trois jeux s'ouvrent au clic ; « La 3D » ne montre que ses deux projets ; aucun défilement horizontal ; accueil sous 2 Mo ; banc vert. Regarder soi-même les captures des deux haltes, un tour de correction au plus.

## Ensuite

Ligne au CHANGELOG, REPRISE à jour, commit et envoi de la branche. S'arrêter, montrer à Kinder les captures des deux haltes (ordinateur et téléphone) et les textes proposés (bulle, Mello), demander son accord écrit pour la mise en ligne. Aucune fusion dans `master` sans cet accord. Après accord : fusion, contrôle sur keamder.com, puis attente de sa validation écrite, qui ferme la mission.
