# Mission « L'histoire racontée par le compagnon » — plan proposé le 2026-12-24

Statut : **validé par Kinder le 2026-12-24** (« Je valide »). Plan prêt : « Clôture propre du portfolio » est close depuis le 2026-12-24.
Récit, faits vérifiés et pistes techniques : `docs/REFLEXION_HISTOIRE.md`. Charte : `docs/PLAN_CARNET.md`.

## 1. Ce que Kinder verra

La page raconte son histoire dans l'ordre. Le personnage descend le sentier, s'arrête à chaque halte, et une bulle de bande dessinée s'ouvre : il raconte. Les projets de la halte sont juste en dessous.

## 2. Choix couverts par le « je valide »

1. **Ordre de la page** : celui de l'histoire (déjà choisi par Kinder le 2026-12-24). Il remplace le rangement par destinataire du 2026-12-13.
2. **Bulle qui apparaît** : exception à la charte, pour la seule bulle du personnage.
3. **Bulle qui reste affichée** quand il repart, dans les deux sens de défilement.
4. **SebARTian** : pas montré ; il le sera après livraison et accord de l'artiste.
5. **Aucune durée écrite** (« trois ans » n'est pas confirmé).
6. **Titre d'accueil** gardé.
7. **Jarvis** : trois petits croquis dessinés dans le style du carnet, pas de captures. Les anciennes versions sont archivées, on n'y touche pas.
8. **Hermès** : la bulle dit « une équipe d'agents », sans nombre. Il y en a 6 aujourd'hui, un agent Testeur est en chantier, et l'image actuelle en montre 5 : un chiffre serait vite faux.
9. **Monetico** s'affiche sous le nom de l'application, « Moneta », avec l'état « En pause ».

## 3. Textes des haltes

| # | Titre | Bulle | Projets, dans l'ordre |
|---|---|---|---|
| 0 | (accueil inchangé) | « Moi, c'est Valentin. Suivez-moi, je vous raconte. » | aucun |
| 1 | Tout part d'un trombone | « Une vidéo sur les risques de l'IA : on lui demande de fabriquer des trombones, et elle finit par y sacrifier le monde entier. J'ai voulu en faire un jeu, sans savoir coder : c'est l'IA qui écrivait le code. Elle n'était pas encore dans mon ordinateur, alors je faisais les allers-retours à la main, en cherchant à comprendre. » | ClipFactory Empire |
| 2 | Le déclic | « Je ne suis pas doué de mes mains, ni pour dessiner, ni pour bricoler. Avec l'IA, mes idées prennent forme quand même. Même moi, en 3D. » | Escape room, Le personnage 3D |
| 3 | Pour mon quotidien | « Alors j'ai imaginé ce qui me manquait, et l'IA l'a codé : suivre mes séries et mes lectures, réviser, tenir mes comptes, partager le ménage. » | Vault Watch, Vault Read, FlashCard Memory, Moneta, Nickel, Vie en jeu |
| 4 | Pour mon entourage | « Puis pour les autres : un club, une buvette. » | Ultimate Frisbee Manager, Le Comptoir |
| 5 | Pour des clients | « On m'a aussi confié des boutiques en ligne. » | OPPI, Subteal, Pointe de Rêve, Le Tourbillon de la Vigne |
| 6 | Trouver ma méthode | « J'ai voulu mieux travailler avec l'IA, alors j'ai écrit ma méthode. Elle est montée à 28 fichiers. Je l'ai ramenée à 5. » | Les six règles du jeu, inchangées |
| 7 | À la recherche de Jarvis | « Je voulais mon Jarvis. J'en ai fait construire trois versions par l'IA. Aucune n'est restée, mais j'ai continué. » | Jarvis (trois croquis) |
| 8 | Mon équipe | « Aujourd'hui, j'ai Hermès : une équipe d'agents, sur mon propre serveur. Et Pilotage me montre où en sont mes projets, jusque sur mon téléphone. » | Hermès, Pilotage |
| 9 | Et avant l'IA ? | « Je trifouillais déjà : des petits sites sur Wix, pour les jeux de piste et les séjours que j'organisais. » | La légende du Graoully, puis les quatre sites des débuts |
| 10 | (arrivée inchangée) | « À vous : on fait la suite ensemble ? » | contact |

La halte 9 réunit les deux sections actuelles « le point de départ » et « Les débuts », avec leurs textes et leurs images.

### Fiches de détail à poser telles quelles (étape 3)

| Projet | Phrase de la carte | Détail au clic | État |
|---|---|---|---|
| Moneta | Mes comptes personnels, saisis à la main. | Une application Android de comptes personnels en saisie manuelle, qui fonctionne hors ligne. Aucune connexion à la banque. | En pause |
| Nickel | Le ménage, partagé à la maison. | Une application pour se répartir le ménage entre les habitants de la maison. | En test fermé sur le Play Store depuis octobre 2026 |
| Le personnage 3D | Celui qui marche à côté de vous. | Mon personnage, en 3D : il salue, marche le long du sentier et suit la souris du regard. | En ligne depuis décembre 2026 |
| Jarvis | Trois essais, trois leçons. | Une application sur mon PC en janvier 2026, un outil pour préparer mes missions en août, puis un chat accessible depuis mon téléphone, en août aussi. Aucune version n'est restée ; Hermès a pris la suite. | Archivé |

## 4. Plan

| # | Étape | Niveau | Design | Fichiers pressentis | Preuve | Critère (ce qu'on voit) |
|---|---|---|---|---|---|---|
| 1 | Maquette de la halte 1 avec sa bulle, puis **arrêt pour l'accord de Kinder** | S | oui | `docs/maquette_histoire.html` | captures | La maquette s'ouvre dans un navigateur. En 1280 px, la bulle est à côté du personnage et pointe vers lui ; en 390 px, elle est au-dessus du titre, dans la largeur du texte. Elle s'ouvre au défilement sans faire sauter la page. |
| 2 | Captures de Moneta et de Nickel | S | non | `assets/projects/moneta.webp`, `assets/projects/nickel.webp` | contrôle des fichiers | Une capture nette par application, au format des autres téléphones de la page, avec des données de démonstration : aucun nom ni montant réel. |
| 3 | Fiches de Moneta, Nickel, du personnage 3D et de Jarvis | H | non | `script.js` (tableau `projets`) | N1 | Les quatre fiches portent mot pour mot les textes de la section 3 ; les fiches existantes sont inchangées. |
| 4 | La page dans l'ordre de l'histoire | S | oui | `index.html`, `style.css`, `script.js`, `tests/banc.py` | N2 | Les 11 zones se suivent dans l'ordre de la section 3, chacune avec son paysage ; les étoiles sont sur les haltes de nuit. Aucun projet ni lien actuel n'a disparu ; les nouveaux projets s'ouvrent au clic. Aucun défilement horizontal en 1280 et 390 px. |
| 5 | Les bulles des 11 zones | S | oui | `index.html`, `style.css`, `script.js`, `tests/banc.py` | N2 | Chaque zone a sa bulle, au texte de la section 3, conforme à la maquette acceptée. Elle s'ouvre à l'arrivée du personnage et reste ouverte ; rien ne bouge autour. Animations réduites, 3D absente ou JavaScript coupé : toutes les bulles sont lisibles. |
| 6 | Le personnage s'arrête aux haltes | S | oui | `script.js`, `avatar.js` si nécessaire, `tests/banc.py` | N2 | À chaque balise, il s'arrête, on lit la bulle, puis il repart et rattrape le sentier sans saut. Même chose en remontant. La balise ne cache pas sa tête. À l'arrivée, il fait son geste de victoire. |
| 7 | Clôture | S | non | fiche, CHANGELOG, `sitemap.xml` (date) | N3 | Banc complet vert, vérification finale par une session neuve, fiche et CHANGELOG à jour, branche envoyée. Fusion seulement avec l'accord écrit de Kinder. |

Dépendances : 1 avant tout le reste ; 2 et 3 avant 4 ; 4 avant 5 ; 5 avant 6.
**Comptes** : Haiku 1, Sonnet 6, Opus 0. Moins de Haiku que le tiers visé : presque toutes les étapes touchent à l'écran.

**Critère de fin de mission** (test de Kinder sur keamder.com, à l'ordinateur et sur téléphone) : en descendant la page, le personnage s'arrête à chaque halte et sa bulle raconte l'histoire dans l'ordre de la section 3 ; tous les projets s'ouvrent au clic ; PageSpeed (mobile) donne au moins 90 en performance, accessibilité et référencement.

**À tenir à chaque étape** : accueil sous 2 Mo au premier chargement (1,92 Mo mesuré le 2026-12-24 en 1280 px, donc très peu de marge : toute nouvelle image se charge au défilement) ; aucun appel extérieur ; chaque étape adapte elle-même les contrôles du banc qu'elle périme.

**Hors périmètre** : image de partage, SebARTian, mentions légales, nouvelle animation 3D, tout projet autre que le portfolio (Moneta et Nickel sont ouverts pour les capturer, jamais modifiés).

**Interventions de Kinder** : ce « je valide » ; son accord sur la maquette (étape 1) ; l'accord de fusion ; son test et sa validation écrite.

## 5. Avant de lancer le chantier

La mission « Clôture propre du portfolio » doit être close (R29). Il lui manque la lecture du plan du site par Google, et une décision de Kinder sur les mentions légales, qu'il a reportées : tant qu'elles restent une étape de cette mission, elle ne peut pas se fermer.

Décisions inscrites en section 6 de la fiche le 2026-12-24. À la clôture de « Clôture propre », le bloc STATUT passe à cette mission, « Plan prêt ».

## 6. Prompt de la conversation mère

Modèle : Sonnet, conversation neuve. À ne coller qu'une fois « Clôture propre » close et ce plan validé.

```
CHANTIER — phases 5 et 6, puis clôture
Projet : Portfolio
Dossier : V:\DEV\PROJETS\applications_web\portfolio
Statut du projet : En production
Mission : L'histoire racontée par le compagnon

Lis V:\DEV\METHODO\3_CHANTIER.md, puis le bloc STATUT et les décisions
figées de PROJET_CONTEXTE.md, le plan docs/PLAN_HISTOIRE.md, et la dernière
entrée du CHANGELOG.

Vérifie avant de commencer : la mission est bien « Plan prêt », aucune autre
mission du projet n'est en cours, et les conditions de R29 sur les
missions « En attente de ton test » sont remplies
(V:\DEV\METHODO\1_GUIDE.md §5). Sinon, arrête-toi et dis-le-moi.

Travaille sur la branche histoire-du-compagnon. Confie chaque étape à
l'agent de son niveau, une à la fois. Après l'étape 1, arrête-toi :
montre-moi la maquette et attends mon accord écrit.

Avance ensuite seul jusqu'à la vérification finale.
Arrêts : l'étape 1 et les cas de R12 seulement. Fusion sur mon accord écrit.
```
