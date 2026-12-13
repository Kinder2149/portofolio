# Mission « Le carnet de route » : charte, plan, critères

**Statut : à valider par Kinder en une fois. Aucun code du site avant son « je valide ».**
Modèle visé : `docs/maquette_carnet.html` (ouvrable dans un navigateur).

## Charte (remplacera celle du 2026-12-13 une fois validée)

1. **Parti pris** : un carnet de route. « Avant, j'organisais des jeux de piste ; aujourd'hui, je mène une équipe d'IA. » À la première personne, phrases courtes, des faits.
2. **Couleurs** : un paysage et une couleur par halte (petit matin, braise, lac, prairie, veillée, terre cuite, nuit, sable, lever de soleil) ; jaune du sac `#ddbd3e` pour surligner, baliser et agir, jamais en texte sur fond clair.
3. **Forme** : papier, photos scotchées ou punaisées et légèrement tournées, tampons, bords irréguliers ; jamais de rangée de cartes identiques.
4. **Polices** : Permanent Marker (titres), Caveat (annotations), Patrick Hand (texte), après contrôle de leur licence.
5. **Signature** : le sentier en pointillés qui se dessine au défilement, avec ses balises.
6. **Interdits** : verre dépoli, halos, émojis, carrousels, apparitions de blocs au défilement ; tout reste lisible et visible si les animations sont réduites.

Changement assumé par rapport à l'ancienne charte : les reliefs dessinés, les paysages et le fond animé par le sentier sont désormais permis.

## Plan (niveaux : 1 Haiku, 5 Sonnet, 0 Opus)

| # | Étape | Niveau | Fichiers | Critère (ce qu'on voit) |
|---|---|---|---|---|
| 1 | Polices et matières | H | `assets/fonts/`, `docs/LICENCES.md` | La licence de chaque police est lue à la source et notée ; les polices sont dans le site, qui n'appelle plus Google Fonts. |
| 2 | La page | S, design | `index.html`, `style.css`, `script.js` | La page en ligne ressemble à la maquette, à l'ordinateur et à 390 px de large, sans défilement horizontal ; chaque halte a son paysage. |
| 3 | Les détails | S, design | mêmes fichiers | Cliquer sur un projet montre son détail comme aujourd'hui ; tous les liens mènent à la bonne adresse ; au clavier, on atteint chaque lien ; animations réduites : sentier tracé en entier. |
| 4 | Les captures | S | `assets/projects/` | Ultimate Frisbee, FlashCard, Escape room, Pointe de Rêve et Hermès refaites ; Vie en jeu, Le Comptoir, Repas en famille et Pilotage faites. Données de démonstration seulement, aucun nom réel. |
| 5 | Textes et pages annexes | S, design | `index.html`, `confidentialite.html`, `conditions.html`, `tests/banc.py` | Aucun « capture à venir » ; FlashCard Memory et Vault Watch annoncés sur le Play Store ; les pages Confidentialité et Conditions portent le même habit ; `python tests/banc.py` réussit. |
| 6 | Clôture | S | fiche, CHANGELOG | Vérification finale par une session neuve ; fiche et CHANGELOG à jour ; branche envoyée ; fusion seulement avec l'accord écrit de Kinder. |

**Critère de fin de mission** : sur keamder.com, à l'ordinateur et sur téléphone, Kinder voit le carnet de route tel que la maquette, avec les vraies captures de ses projets et aucune erreur d'état, et le valide par écrit après son test.

**Intervention de Kinder** : ce « je valide », l'accord de fusion, puis son test. Si une capture demande sa connexion, on la lui demande (il ne donne jamais de mot de passe dans la conversation).

## Phrases à confirmer (gardées telles quelles si Kinder valide sans remarque)

- Pilotage : « Un de mes outils de travail. »
- Arrivée : « Les sites, c'est mon activité : L'Atelier Connecté. »
- Escape room : « Lampe au poing, dans le noir. » (« Escape room » est dit « En pause ».)
- Règles du jeu : « Chaque projet a sa fiche. » · « La règle de réussite s'écrit avant de commencer. » · « La même méthode sur tous les projets, écrite et gardée à jour. » · « L'IA code, je dirige et je tranche. » · « Je vérifie à chaque étape. » · « Quand un projet grossit, on dessine sa carte. »
- FlashCard Memory : tampon « Sur le Play Store, août 2026 » (le site actuel dit « En ligne »).
- Repas en famille : « En ligne » (confirmé par sa fiche), sans lien public : c'est l'appli de la famille.
