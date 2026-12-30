# Mission « Finitions du portfolio et mentions légales » — plan proposé le 2026-12-30

Statut : **proposé, en attente du « je valide » de Kinder.** Rien n'est figé avant.
Charte : `docs/PLAN_CARNET.md`. Page actuelle : `docs/PLAN_HISTOIRE.md`.

## 1. État constaté le 2026-12-30

| Constat | Source |
|---|---|
| Le site propose des devis et n'a pas de mentions légales | pages du site |
| `http://keamder.com` s'ouvre sans basculer en https | réglage GitHub Pages lu : https non forcé |
| Aucune protection contre les faux e-mails en `@keamder.com` (ni SPF ni DMARC) ; le domaine ne reçoit pas de courrier | enregistrements du domaine |
| Sur téléphone (390 px), « Pour mon quotidien » mesure 3 436 px, soit environ quatre écrans ; c'est la halte la plus longue | mesuré en ligne |
| La pointe de la bulle d'accueil vise le nom, pas le personnage, sur téléphone | vérification du 2026-12-24 |
| La fiche « Le personnage 3D » n'a pas d'image | `index.html` |
| Pixelium (jeux classiques sur Android), en test fermé depuis le 2026-12-30, n'est pas dans la page | fiche Pixelium |
| Ultimate Frisbee Manager et OPPI n'affichent pas « En ligne » dans leur fiche de détail | `script.js` |
| L'image montrée quand on partage le lien porte l'ancien dessin | `assets/partage.jpg` |

## 2. Choix couverts par le « je valide »

1. **Une seule mission** pour tout ce qui reste.
2. **Les mentions légales ne bloquent pas la clôture** : si les informations de Kinder manquent quand l'étape 5 arrive, elle sort de la mission et le reste se termine.
3. **Pixelium** rejoint la halte « Le déclic », après Escape room. La bulle ne change pas.
4. **« Pour mon quotidien » sur téléphone** : Vault Watch reste en grand, les cinq autres passent en lignes compactes (petite image à gauche, texte à droite). Aucun projet retiré ; rien ne change sur ordinateur.
5. **Domaine non vérifié chez GitHub** : cela couperait le site de L'Atelier Connecté (`docs/CLICS_SECURITE.md` § 3).
6. **Anti-usurpation, cas A** (aucun e-mail envoyé en `@keamder.com`). À ne pas appliquer si Kinder compte en envoyer.

### Textes de Pixelium
- Carte : « Les jeux classiques de Windows, réunis sur mon téléphone. »
- Détail : « Une application Android qui réunit des jeux classiques : solitaire, démineur, FreeCell, Spider, dame de pique. Elle fonctionne sans connexion. »
- État : « En test fermé sur le Play Store depuis décembre 2026 »

## 3. Plan

| # | Étape | Niveau | Design | Fichiers pressentis | Preuve | Critère (ce qu'on voit) |
|---|---|---|---|---|---|---|
| 1 | Fiches : image du personnage 3D et états « En ligne » | H | oui | `index.html`, `script.js` | N1 | La carte et la fiche « Le personnage 3D » montrent `assets/avatar-repos.webp`, déjà sur le site ; les fiches Ultimate Frisbee Manager et OPPI affichent « En ligne ». Rien d'autre ne change. |
| 2 | Pixelium dans « Le déclic » | S | oui | `index.html`, `script.js`, `assets/projects/pixelium.webp`, `tests/banc.py` | N2 | La carte et la fiche portent les textes du § 2, avec une vraie capture tirée de `Pixelium\publication\captures` (dossier lu, jamais modifié). |
| 3 | Confort sur téléphone | S | oui | `style.css`, `index.html`, `tests/banc.py` | N2 | En 390 px, « Pour mon quotidien » mesure au plus 2 300 px, ses six projets sont visibles et lisibles ; la pointe de la bulle d'accueil vise le personnage. En 1280 px, la page est inchangée. |
| 4 | Image de partage avec le personnage 3D | S | oui | `assets/partage.jpg` | fichier et capture | Image de 1200 × 630 au style du carnet, avec le personnage 3D et « Aujourd'hui, je mène une équipe d'IA. » ; textes lisibles en petit. |
| 5 | Mentions légales (**informations de Kinder nécessaires**) | S | oui | `mentions-legales.html`, `index.html`, `sitemap.xml`, `tests/banc.py` | N2 | Lien « Mentions légales » en pied de page ; la page porte les informations données par Kinder et celles de l'hébergeur. La liste des mentions obligatoires est relue sur une source officielle (Légifrance ou service-public), citée au CHANGELOG. Rien n'est inventé. |
| 6 | Clôture | H | non | fiche, CHANGELOG, `sitemap.xml` | N3 | Banc complet vert, vérification finale par une session neuve, fiche et CHANGELOG à jour, branche envoyée. Fusion seulement avec l'accord écrit de Kinder. |

Une étape à la fois, dans cet ordre.
**Comptes** : Haiku 2, Sonnet 4, Opus 0.

**Critère de fin de mission** (test de Kinder sur keamder.com, à l'ordinateur et sur téléphone) : Pixelium est dans la page et sa fiche s'ouvre ; sur téléphone, « Pour mon quotidien » se parcourt nettement plus vite et la bulle d'accueil pointe vers le personnage ; un lien collé dans une messagerie montre le personnage 3D ; les mentions légales s'ouvrent depuis le pied de page (sauf si l'étape 5 est sortie, choix 2) ; PageSpeed mobile reste à 90 au moins en performance, accessibilité et référencement.

**À tenir à chaque étape** : accueil sous 2 Mo au premier chargement (1,74 Mo le 2026-12-24) ; aucun appel extérieur ; bulles et ordre de l'histoire inchangés ; chaque étape adapte les contrôles du banc qu'elle périme.

**Hors périmètre** : SebARTian, nouveaux textes de bulles, animation 3D, tout autre projet.

## 4. Ce que Kinder fait

1. Dire « je valide ».
2. Pour l'étape 5, donner à la conversation mère : statut (micro-entreprise ou autre), nom ou raison sociale, SIRET, adresse et téléphone professionnels. **Ces informations seront publiques** sur le site et sur GitHub. S'il n'a pas encore de statut, le dire : l'étape sort de la mission.
3. Ses clics de sécurité, quand il veut, sans bloquer le chantier : `docs/CLICS_SECURITE.md` § 2 (https) et § 4, cas A (deux lignes dans Cloudflare). La mère contrôle ensuite le résultat.
4. Donner son accord de fusion, puis tester et valider par écrit.

## 5. Prompt de la conversation mère

Modèle : **Sonnet**, conversation neuve.

```
CHANTIER — phases 5 et 6, puis clôture
Projet : Portfolio
Dossier : V:\DEV\PROJETS\applications_web\portfolio
Statut du projet : En production
Mission : Finitions du portfolio et mentions légales

Lis V:\DEV\METHODO\3_CHANTIER.md, puis le bloc STATUT et les décisions
figées de PROJET_CONTEXTE.md, le plan docs/PLAN_FINITIONS.md, et la dernière
entrée du CHANGELOG.

Vérifie avant de commencer : la mission est bien « Plan prêt », aucune autre
mission du projet n'est en cours, et les conditions de R29 sur les
missions « En attente de ton test » sont remplies
(V:\DEV\METHODO\1_GUIDE.md §5). Sinon, arrête-toi et dis-le-moi.

Travaille sur la branche finitions-portfolio. Confie chaque étape à l'agent
de son niveau, en sous-conversation, une à la fois. Demande-moi dès le début
les informations de l'étape 5, sans attendre ma réponse pour avancer ; si
elles manquent quand son tour arrive, applique le choix 2 du plan.

Avance ensuite seul jusqu'à la vérification finale.
Arrêts : les cas de R12 seulement. Fusion sur mon accord écrit.
```
