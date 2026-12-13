# Mission « Charte de design du portfolio »

> Charte : PROJET_CONTEXTE.md, section 6. Maquette de référence : `docs/maquette_charte.html` (haut de page et début d'une section).
> Plan et critères validés par Kinder : **le 2026-12-13** (« Je valide »).

## Critère de fin de mission (test de Kinder)

Le portfolio ouvert sur ordinateur puis sur téléphone (390 px) :

- **C1** Sans défiler, on lit le nom, la phrase « quoi », la phrase de preuve, le bouton jaune « Demander un devis », et on voit le personnage (sur téléphone : le personnage commence à l'écran ou juste en dessous).
- **C2** Haut de page bleu ardoise, reste sur fond clair, bande jaune sous le nom, une seule police (Bricolage Grotesque).
- **C3** Aucun interdit de la capsule ni de la charte n'apparaît : pas de dégradé, verre dépoli, halo, fond animé, émoji ou icône décorative, pilule, apparition au défilement, carrousel ou rangée de cartes identiques, étiquette en majuscules.
- **C4** Les 13 projets sont tous visibles en faisant défiler, sans flèche : un projet en grand par section, les autres en liste.
- **C5** Toucher un projet ouvre sa fenêtre de détail, qui se ferme par la croix, par un clic à côté et par la touche Échap.
- **C6** Aucun défilement horizontal à 390 px ; les boutons et liens du menu se touchent sans viser.
- **C7** Les pages Confidentialité et Conditions ont la même identité ; leur texte est inchangé.
- **C8** Les textes affichés sont ceux de la partie « Textes » ci-dessous.

## Plan

Compte par niveau : H 2 · S 5 · O 0.

| n° | Étape | Niveau | Design | Périmètre pressenti | Critère de l'étape (preuve) | Dépend de |
|---|---|---|---|---|---|---|
| 1 | Banc et état de départ | S | non | `tests/` (nouveau) | Une commande ouvre le site en local en 1280 et 390 px, signale tout défilement horizontal, image cassée ou erreur, et produit une capture par écran touché (N1 : la commande tourne sur le site actuel et rend son résumé). Playwright pour Python est déjà installé sur le PC fixe : aucun paquet ajouté | — |
| 2 | Fondations : couleurs, police, formes | S | oui | `style.css`, `index.html`, `script.js` | À l'écran : fond clair, texte encre, Bricolage Grotesque, coins de 8 px ; plus de dégradé, halo, fond animé ni verre dépoli (N1 + capture) | 1 |
| 3 | Premier écran | S | oui | `index.html`, `style.css`, `script.js` | C1, C2 ; menu en texte simple qui défile avec la page ; la photo ronde fixe disparaît au profit du grand personnage, qui ouvre toujours la fiche contact ; aucun cercle visible autour du personnage (N1 + captures) | 2 |
| 4 | Sections de projets | S | oui | `script.js`, `style.css`, `index.html` | C4 et C5 ; en grand : Librechat_Jarvis, Ultimate Frisbee Manager, OPPI ; vignettes au même format, les captures de téléphone entières ; « en ligne » écrit avec point vert et mot (N1 + captures) | 2 |
| 5 | Fenêtre de détail, contact, Méthode, Débuts, pied de page | S | oui | `script.js`, `style.css`, `index.html` | Fenêtre et fiche contact à la charte, technologies en liste de texte, plus de « Lien à venir » ; C6 (N1 + captures) | 3, 4 |
| 6 | Pages Confidentialité et Conditions | H | oui | `confidentialite.html`, `conditions.html` | C7 : liens et textes lisibles sur fond clair, police de la charte, aucun mot du texte changé (N1 + captures) | 2 |
| 7 | Textes | H | non | `index.html`, `script.js` | C8 (N1 : le banc retrouve chaque texte) | 3, 4, 5 |

**Clôture** (dernière étape, S, mère) : banc complet, vérification finale par le `verificateur` avec C1 à C8, retrait de `docs/maquette_charte.html`, CHANGELOG et fiche, envoi de la branche. La fusion, qui met le site en ligne, attend l'accord écrit de Kinder.

Points d'intervention de Kinder : la fusion, puis son test. Aucun autre.

Hors périmètre : les pages `tasknowt/`, l'ajout ou le retrait de projets, les statuts des projets, les captures d'écran.

## Textes

**Premier écran**
- Phrase « quoi » : « Je conçois des applications et des agents IA, et je les livre. »
- Preuve : « En ligne aujourd'hui : un outil de club utilisé, un jeu sur le Play Store, des boutiques clientes. »
- Bouton : « Demander un devis » (mène à L'Atelier Connecté). Lien simple : « LinkedIn ».
- Image (texte lu à la place) : « Portrait illustré de Valentin, capuche et sac à dos ».

**Menu et titres de section** : « Architecture IA » · « Apps et jeux » · « Missions clientes » · « Méthode » · « Mes débuts » (sans émojis).

**Méthode**
> Je ne code pas au hasard avec une IA : je suis une méthode écrite et versionnée, la même sur chaque projet. Chaque projet a sa fiche, ses règles et ses critères, fixés avant de commencer. J'utilise aussi graphify, un outil qui dessine la carte d'un projet à partir de son code, pour garder une vue claire quand il grossit.

L'étiquette « Ce que ça démontre… » est retirée.

La formule « J'ai développé graphify » du site actuel est remplacée par « J'utilise aussi graphify » (signalé à Kinder, validé le 2026-12-13).

**Mes débuts**
> Avant les agents IA, j'ai monté des dizaines de petits sites pour les événements que j'organisais comme référent jeunesse (jeux de piste, séjours, nouvelles aux familles), puis mes premières missions indépendantes sur Shopify.

**Projets** (les autres phrases restent telles quelles)
- Ultimate Frisbee Manager (titre sans traits d'union) : « La gestion complète d'un club de sport : exercices, entraînements et matchs. Une dizaine de personnes l'utilisent. »
- ClipFactory Empire : « Un jeu de gestion : on part d'une machine et on bâtit un empire du trombone. »
- Titres « Escape room », « FlashCard Memory », « LibreChat Jarvis » (sans tirets bas).

## Prompt de lancement du chantier

Conversation neuve, modèle **Sonnet**, dans `V:\DEV\PROJETS\applications_web\portfolio`.

```
CHANTIER — Portfolio — Charte de design du portfolio
Tu es la mère du chantier. Lis V:\DEV\METHODO\3_CHANTIER.md, puis le bloc STATUT et la section 6 (charte) de V:\DEV\PROJETS\applications_web\portfolio\PROJET_CONTEXTE.md et le dernier état du CHANGELOG.
Plan, critères et textes validés par Kinder : docs/MISSION_CHARTE_DESIGN.md (date de validation écrite en tête).
Branche de travail : mission-charte-design (la récupérer avant de commencer).
Critère de fin de mission (vérifiable à l'écran) : C1 à C8 du fichier de mission, sur ordinateur et à 390 px, dont « aucun interdit de la capsule n'apparaît ».
Points d'intervention de Kinder prévus au plan : la fusion (qui met le site en ligne), puis son test.
Particularités : étapes « design touché » avec la capsule V:\DEV\CLAUDE_CONFIG\skills\conception\SKILL.md et profils\vitrine.md ; maquette de référence docs/maquette_charte.html ; aucune dépendance ajoutée hors la police figée.
Vérifie que le statut est « Plan prêt », puis avance seul.
```
