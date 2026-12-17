# PROJET_CONTEXTE — Portfolio (Keamder)

> Source de vérité absolue. Lire EN ENTIER avant toute action.
> Toute décision qui contredit ce fichier est interdite.
> Si une demande sort de ce cadre : poser UNE question avant d'agir.

**Famille** : Perso
**Dernière mise à jour** : 2026-12-16

---

## STATUT — fait foi pour les statuts (lu par Pilotage)

```
STATUT DU PROJET : En production
MISSION : Mise à jour du contenu — Fusionnée et en ligne le 2026-12-17 (accord écrit de Kinder), en attente de ton test ; « Le carnet de route » reste en attente du test de Kinder (en ligne depuis le 2026-12-13)
REPRISE
  Fait : mise à jour du contenu fusionnée et en ligne (2026-12-17) ; Repas en famille retiré du site et Le Comptoir mis en page seul, banc vert, envoyé sur la branche mission-retrait-repas-famille (non fusionnée, il faut l'accord écrit de Kinder) ; capture FlashCard tentée par une sous-conversation Haiku le 2026-12-17 : ÉCHEC, aucune image (Gradle 8.14.0 trop ancien pour la version de Flutter du poste, et l'APK de septembre ne s'installe pas : stockage de l'émulateur Medium_Phone_API_36.1 plein ; fichiers du projet FlashCard remis à l'état git, reste android/build/ non suivi)
  Reste : (1) captures Ultimate Frisbee : Chrome est déjà connecté, onglet « Ulti Coach » (lecteur, 39 exercices, 51 entraînements, 44 situations au tableau de bord) et onglet « Espace de Vcoutry » (gestionnaire, vide, pour montrer un formulaire de création sans rien enregistrer) ; la page /exercices de Ulti Coach affichait « Aucun exercice » après chargement, alors que le tableau de bord en annonce 39 : à revérifier avant de capturer ; ne montrer aucun nom réel ; (2) FlashCard : fait ; (3) Escape room : fait ; (4) légende Hermès : faite ; (5) vérification finale, accord écrit de Kinder, fusion ; (6) test de Kinder sur keamder.com
  Fait le 2026-12-17 (suite) : capture Ultimate Frisbee refaite (tableau de bord de l'espace Ulti Coach, lecteur : 89 exercices, 61 entraînements, 86 échauffements, 44 situations ; 1280×800) et enregistrée en assets/projects/ultimate-frisbee-manager.png ; la page /exercices reste vide (« Aucun exercice ») : anomalie de l'application, non traitée ; le curseur de souris est visible sur l'image et le menu est coupé à droite : à refaire si Kinder le demande
  Fait le 2026-12-17 (FlashCard) : Gradle mis à jour dans FlashCard_Memory (Gradle 9.5.0, AGP 9.3.1, Kotlin intégré, SDK 36 imposé aux extensions), build debug et release réussis, branche maj-gradle envoyée (non fusionnée, accord de Kinder requis) ; capture assets/projects/flashcard-memory.png refaite (écran de jeu « Carte 1 / 4 », 4 cartes de démonstration chat/maison/pomme/livre, 1080×2400) depuis l'APK de production sur l'émulateur Medium_Phone_API_36.1 (l'APK de débogage est trop lourd pour son stockage)
  Fait le 2026-12-17 (Escape room) : capture refaite par une sous-conversation Haiku (salle du manoir, 1280×800, commit bdd6eb7 envoyé), relue et validée
  Fait le 2026-12-17 (Hermès) : légende de l'image (texte alternatif dans index.html) sans « Chef » : Technique, Recherche, Secrétaire, Notion, Instagram (choix de Kinder : les agents qui ont une icône) ; banc d'essai réparé (erreur de syntaxe sur un commentaire, ligne 145 de tests/banc.py) et vert
  Vérification finale (2026-12-17, session neuve) : tous les points satisfaits ; CHANGELOG et texte alternatif d'Ultimate Frisbee corrigés ensuite
  Prochaine action : demander l'accord écrit de Kinder pour la fusion (et s'il veut refaire la capture Ultimate Frisbee : curseur visible, menu coupé), puis son test sur keamder.com
  Branche : mission-retrait-repas-famille (non fusionnée), dépôt Kinder2149/portofolio ; master est à jour avec la mise en ligne du 2026-12-17
  Date : 2026-12-17
SERVICES : section 2
IDÉES PARQUÉES :
  - mettre le portfolio à jour avec les projets passés en production (rattrapage)
  - statut « En ligne » absent sur Ultimate Frisbee Manager et OPPI
  - clavier : faire entrer le focus dans la fenêtre ouverte et le rendre à la fermeture
```
*(Bloc ajouté le 2026-10-30, validé par Kinder.)*

---

## 1. IDENTITÉ

| Champ | Valeur |
|---|---|
| Nom | Portfolio Keamder |
| Famille | Perso |
| Type | Site statique |
| Profil de design | Vitrine |
| Objectif (1 phrase) | Portfolio personnel de Kinder présentant ses réalisations (architecture IA, applications & jeux, missions clientes). |
| Statut | Actif — remis à jour le 2026-09-07 pour mise en production (ajout Vault Watch/Vault Read, retrait des projets non pertinents, confirmé après audit croisé des projets sources) |
| Publié | en ligne (https://keamder.com), vérifié le 2026-11-28 |
| Utilisateurs | Visiteurs du portfolio, recruteurs |
| Dernière mise à jour | Session du 2026-09-07 : contenu revu après audit + graphify sur les projets sources (Vault Read, FlashCard_Memory, escape-room, tourbillon-de-la-vigne, Restaurant_Pointe_de_Rêve, TerraNova) |

---

## 2. STACK TECHNIQUE

**Frontend :** HTML/CSS/JS vanilla, un seul fichier par type (`index.html`, `style.css`, `script.js`).

**Backend :** Aucun.

**Base de données :** Aucune.

**Services externes :** Aucun identifié à l'inspection rapide.

**Services** (R84)

| Service | À quoi il sert | Outil d'accès | État |
|---|---|---|---|
| Hébergement keamder.com | Mise en ligne du site statique | à vérifier | à vérifier (en ligne, vérifié le 2026-11-28) |



---

## 3. ARCHITECTURE

```
portofolio/
├── index.html
├── style.css
├── script.js
├── confidentialite.html · conditions.html
├── tasknowt/                            ← pages publiques de TaskNow't
├── tests/banc.py                        ← banc d'essai (`python tests/banc.py`)
├── assets/
└── _archives/
    └── PROFIL_DEVELOPPEUR_KEAMDER.md   ← archivé : profil généré automatiquement, pas un document de projet
```

**Services actifs :** 1 (site unique statique) / 20 maximum

---

## 4. FONCTIONNALITÉS

**✅ Stables**
- Page en carnet de route, en sections : Pour moi (Vault Watch, FlashCard Memory, Vie en jeu, Vault Read) · Pour les associations et les miens (Ultimate Frisbee Manager, Le Comptoir ; Repas en famille retiré du site le 2026-12-17, décision de Kinder) · Pour jouer (ClipFactory Empire, Escape room) · Pour des clients (OPPI, Subteal, Pointe de Rêve, Le Tourbillon de la Vigne) · Pour mon équipe d'IA (Hermès, Pilotage) · règles du jeu, débuts, contact (relevé dans `index.html` le 2026-12-16)
- Pages Confidentialité et Conditions, pages publiques de TaskNow't

**🚧 En cours**
- Mission « Le carnet de route » : en attente du test de Kinder (voir bloc STATUT)

**❌ Bugs connus**
- Captures Ultimate Frisbee, FlashCard et Escape room à refaire (voir bloc STATUT)

**🔒 Hors scope**
- (non documenté)

---

## 5. RÈGLES SPÉCIFIQUES AU PROJET

- Aucune règle spécifique documentée avant cet audit.

---

## 6. DÉCISIONS FIGÉES

| Date | Décision | Raison |
|---|---|---|
| 2026-11-06 | **Critère de fin de la mission « Capture de Vault Read et rangement du doublon »** (écrit et validé par Kinder) : « Sur la page du portfolio ouverte dans un navigateur, la carte Vault Read affiche une vraie capture de l'application (écran bibliothèque, données de démonstration) à la place de l'icône. Le doublon PROFIL_DEVELOPPEUR_KEAMDER.md n'est plus à la racine du portfolio. » | Mission réelle de test de la méthode v2, issue des deux idées parquées du projet |
| 2026-11-06 | La capture utilise des données de démonstration, jamais les vraies lectures de Kinder. Aucune mise en production ; la mission s'arrête à l'envoi de la branche de travail. | Le portfolio est public ; la fusion et la mise en ligne restent à la décision de Kinder |
| 2026-12-13 | **Charte de design** (acceptée par Kinder), profil Vitrine, en six lignes ci-dessous | Identité propre, qui ne fasse pas « site généré par une IA » |

### Charte de design (2026-12-13)

1. **Parti pris** : « Voici qui je suis et ce que j'ai livré, preuves à l'appui. » Ton : à la première personne, phrases courtes, des faits, aucun superlatif.
2. **Couleurs** : bleu ardoise du personnage `#59728f` (haut de page) ; neutres teintés vers lui : fond `#eef1f5`, filet `#cdd5df`, encre `#222428` ; jaune du sac `#ddbd3e` pour l'action ; état « en ligne » : point vert `#2f7d4f` toujours accompagné d'un mot.
3. **Forme** : aplats, coins de 8 px partout, filet de 1 px, aucune ombre hors fenêtre de détail.
4. **Police** : Bricolage Grotesque seule (Google Fonts), à la place de Poppins ; graisses 400, 600, 800.
5. **Détail signature** : la bande jaune du sac à dos, sous le nom et sur le bouton principal.
6. **Interdits** : dégradés, verre dépoli, halos, fond animé, émojis et icônes décoratives, boutons et puces en pilule, apparitions au défilement, carrousels, rangées de cartes identiques.

Écart à l'échelle : celui du profil Vitrine (titres 28 à 64, texte 18, sections séparées de 80).

---

### Retour de Kinder sur la charte du 2026-12-13

Après mise en ligne, vérification C1 à C8 réussie : « c'est pas mal, mais c'est moche, sans âme et personnalité ». La mission n'est pas validée, et a été close par arrêt le 2026-12-13. La direction artistique est à revoir en réflexion ; la charte ci-dessus reste celle du site en ligne tant qu'une nouvelle n'est pas acceptée.

---

### Direction retenue en réflexion : « Le carnet de route » (acceptée par Kinder le 2026-12-13)

Phase 2. Ni charte ni plan encore : ils se valideront sur maquettes de page entière (ordinateur et 390 px).

- Idée : « Avant, j'organisais des jeux de piste pour des jeunes. Aujourd'hui, je mène une équipe d'IA. » Le site dit clairement que Kinder dirige des IA plutôt qu'il ne code.
- Écran : carnet de terrain (papier, tracé qui descend la page, balises, annotations), personnage en tête, jaune du sac comme couleur de balisage. Parcours sans jeu : tout reste visible.
- Projets rangés par destinataire : pour moi (Vault Read, Vault Watch, FlashCard Memory), pour un club (Ultimate Frisbee Manager), pour jouer (ClipFactory, Escape room), pour des clients (OPPI, Subteal, les restaurants), pour mon équipe d'IA (Jarvis, Big Bertha, Brain).
- Chaque grand projet : pourquoi il existe et où il en est, avec les mots de Kinder. La méthode devient « les règles du jeu ».
- Images : nouvelles captures propres, à inclure dans la mission.
- Reste : phrases de Kinder sur ses projets, maquettes (après le 2026-12-15, forfait), charte, plan, critères.

---

### Décision du 2026-12-13 : mission « Le carnet de route » validée (« Je valide »)

La charte, le plan, les critères (dont le critère de fin) et les phrases de `docs/PLAN_CARNET.md` sont figés. Cette charte remplace celle du 2026-12-13 ci-dessus dès la mise en ligne. Fusion dans `master` seulement avec l'accord écrit de Kinder.

---

## 7. FICHIERS DE DOCUMENTATION

| Fichier | Statut | Note |
|---|---|---|
| PROJET_CONTEXTE.md | ✅ créé le 2026-08-06 (absent avant) | |
| CHANGELOG.md | ✅ créé le 2026-11-06 pour la mission de test de la méthode v2 (le gardien d'étape en a besoin) | |
| PROFIL_DEVELOPPEUR_KEAMDER.md | Archivé dans `_archives/` (n'est plus à la racine) — généré automatiquement à partir de ce projet, doublon conceptuel avec le profil Kinder global tenu par Claude Code | |

---

## 8. SESSION EN COURS

**Graphify :** ☐ Absent → dispensable vu la taille (3 fichiers de code)
**Objectif de la session :** chantier « Charte de design du portfolio » (2026-12-13)
**Résultat fin de session :** étapes 1 à 7 faites, vérification finale réussie, branche envoyée ; fusion et test de Kinder à venir

---

## 9. BACKLOG

1. ~~Confirmer avec Kinder si ce portfolio est toujours d'actualité~~ — **Résolu 2026-09-07** : toujours d'actualité, remis à jour pour envoi en production.
2. ~~`PROFIL_DEVELOPPEUR_KEAMDER.md` fait doublon avec le profil Kinder global tenu par Claude Code (`~/.claude/projects/V--DEV/memory/user_kinder.md`) — à archiver ici~~ — **Fait 2026-11-06** : archivé dans `_archives/` (commit 7dc0ab2).
3. ~~Pas de `CHANGELOG.md`~~ — **Périmé, constaté le 2026-12-16** : `CHANGELOG.md` existe et est tenu.
4. ~~Vault Read n'a pas de vraie capture d'écran~~ — **Périmé, constaté le 2026-11-06** : `assets/projects/vault-read.png` est une vraie capture de l'écran Bibliothèque (ajoutée le 2026-09-08, commit 12a447b) et la carte l'utilise déjà (`script.js`). Une capture plus fidèle (1080×1920, plus de données) reste une amélioration possible, non retenue ici.

### Plan de la mission « Capture de Vault Read et rangement du doublon » (2026-11-06) — validé par Kinder le 2026-11-06

Critère de fin de mission : voir section 6, décision du 2026-11-06.

1. ✅ **Étape 1 — Archiver le doublon du profil** *(faite, commit 7dc0ab2)*
   *Critère :* le fichier PROFIL_DEVELOPPEUR_KEAMDER.md n'est plus à la racine du portfolio ; il est dans `_archives/`, contenu intact, et la section 3 (architecture) et la section 7 (documentation) de ce PROJET_CONTEXTE ne le donnent plus comme présent à la racine.

2. ✅ **(close par constat le 2026-11-06, décision de Kinder : la capture existait déjà)** **Étape 2 — Capture de l'écran bibliothèque de Vault Read**
   *Critère :* le fichier `assets/projects/vault-read.png` est une vraie capture de l'écran bibliothèque de Vault Read, avec des livres de démonstration (aucune donnée personnelle de Kinder), lisible et au même format que les autres images du dossier `assets/projects/`.

3. ✅ **(close par constat le 2026-11-06, la carte affichait déjà la capture ; aucun changement de code)** **Étape 3 — La carte Vault Read du portfolio affiche la capture**
   *Critère :* page `index.html` ouverte dans un navigateur : la carte Vault Read montre la capture à la place de l'icône, sans image cassée et sans autre carte modifiée.

4. **Étape 4 — Clôture** *(dernière étape du plan)*
   *Critère :* vérification finale par une autre IA, sur Sonnet, dans une conversation neuve : le critère de fin de mission est constaté à l'écran ; PROJET_CONTEXTE et CHANGELOG sont à jour ; la branche de travail est envoyée en ligne, sans fusion dans la branche principale.
