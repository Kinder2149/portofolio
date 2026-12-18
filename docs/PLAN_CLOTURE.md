# Mission « Clôture propre du portfolio » — plan proposé le 2026-12-18

Statut : **validé par Kinder le 2026-12-18** (« Je valide »). Plan prêt.

## 1. État constaté le 2026-12-18

### Sécurité
| Constat | Gravité |
|---|---|
| `PROJET_CONTEXTE.md`, `CHANGELOG.md`, `CLAUDE.md`, `docs/`, `tests/` sont lisibles sur keamder.com | Haute |
| `http://keamder.com` répond sans renvoyer vers https | Moyenne |
| Aucun réglage anti-usurpation d'e-mail sur le domaine (ni SPF ni DMARC) | Moyenne |
| Domaine non vérifié côté GitHub (risque de reprise du domaine) | Moyenne |
| Aucune politique de contenu (CSP) | Faible |
| Aucun mot de passe ni clé repéré par la recherche de motifs dans l'historique ; aucun cookie, aucun appel extérieur au chargement | Bon |

### Poids et assets
- Environ 13 Mo chargés à la première visite (images non compressées, sans chargement différé).
- 8 images publiées mais jamais affichées (environ 6,6 Mo).
- Capture Pointe de Rêve voilée de gris ; capture Ultimate Frisbee coupée à droite.

### Boutons et liens
- Banc d'essai vert en 1280 et 390 px (fenêtres, trois fermetures, aucune image cassée, aucune erreur).
- 6 liens extérieurs répondent ; LinkedIn refuse les robots (à cliquer à la main). La page d'arrivée de chaque lien reste à contrôler à l'œil.
- Le pied de page dit « écrivez-moi » sans adresse : l'e-mail n'est accessible qu'en touchant le personnage.
- Au clavier, le curseur n'entre pas dans les fenêtres ouvertes.

### Référencement
- Manquent : `robots.txt`, plan du site, icône d'onglet, adresse canonique, aperçu de partage, fiche d'identité pour Google, page « introuvable ».
- Titre et description ne disent pas ce que Kinder propose.
- Une recherche web (outil américain, pas Google) n'a pas trouvé le site. État réel chez Google non vérifié.

### Obligation à vérifier
- Le site propose des devis et n'a pas de mentions légales.

## 2. Plan

| # | Étape | Niveau | Design | Critère |
|---|---|---|---|---|
| 1 | Sécurité : ne publier que le site (`_config.yml`), https forcé, politique de contenu, domaine vérifié, anti-usurpation e-mail | O | non | Les adresses `/PROJET_CONTEXTE.md`, `/CLAUDE.md`, `/docs/PLAN_CARNET.md`, `/tests/banc.py` affichent « introuvable » ; `http://keamder.com` bascule en https |
| 2 | Alléger les images et différer leur chargement (originaux conservés dans `_archives/`) | S | oui | Page d'accueil sous 2 Mo ; aucune différence visible à l'écran en 1280 et 390 px |
| 3 | Ranger les 8 images inutilisées dans `_archives/` | H | non | Aucune image cassée ; leurs adresses affichent « introuvable » |
| 4 | Boutons, liens, contact, clavier | S | oui | E-mail cliquable en pied de page ; chaque lien ouvre la bonne destination (liste cochée) ; au clavier on entre dans une fenêtre et on en revient |
| 5 | Refaire les captures Pointe de Rêve et Ultimate Frisbee, revue visuelle et lisibilité | S | oui | Les deux captures sont nettes et entières ; textes lisibles sur chaque couleur de fond |
| 6 | Référencement : titre, description, canonique, aperçu de partage, icône, `robots.txt`, plan du site, fiche d'identité, page 404 | S | oui | L'onglet a une icône ; un lien collé dans une messagerie montre titre et image ; `/robots.txt` et `/sitemap.xml` s'affichent |
| 7 | Mentions légales | H | oui | Lien « Mentions légales » en pied de page, avec les informations données par Kinder |
| 8 | Déclarer le site à Google (Search Console), avec Kinder, après mise en ligne | S | non | La console affiche le site validé et le plan du site accepté |
| 9 | Clôture | S | non | Vérification finale par une session neuve ; fiche et CHANGELOG à jour ; branche envoyée |

**Critère de fin de mission** (test de Kinder sur keamder.com) : la page s'affiche vite sur téléphone, chaque bouton mène au bon endroit, les documents de travail sont introuvables, et PageSpeed (mobile) donne au moins 90 en performance, accessibilité et référencement.

**Interventions de Kinder** : ce « je valide » ; les clics dans GitHub et Cloudflare (étape 1) ; ses informations légales (étape 7) ; la connexion à Google (étape 8) ; l'accord de fusion ; le test.

**Comptes** : Haiku 2, Sonnet 6, Opus 1.

## 3. Choix proposés
- Le dépôt reste public : le mettre en privé demanderait un abonnement GitHub. Les documents de travail restent donc lisibles sur GitHub, mais plus sur le site.
- Pas de passage du site derrière le relais Cloudflare : il ajouterait des en-têtes de sécurité, au prix d'un réglage de plus à entretenir, peu utile pour un site sans compte ni formulaire.
- Être trouvé sur son nom est réaliste ; être premier sur « création de site » ne l'est pas avec ce site seul. L'indexation prend de quelques jours à quelques semaines.

## 4. À répondre avant le chantier
1. Envoyez-vous des e-mails avec une adresse `@keamder.com` (y compris depuis L'Atelier Connecté) ? Cela décide du réglage anti-usurpation.
2. Sous quel statut proposez-vous les devis (micro-entreprise, autre, pas encore) ?
