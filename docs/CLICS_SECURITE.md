# Clics de sécurité pour keamder.com (étape 1 de la mission « Clôture propre »)

Rédigé le 2026-12-18. Ces réglages se font dans GitHub et dans Cloudflare : c'est toi qui cliques, rien n'a été changé.

## 1. Ce qui existe aujourd'hui (lu le 2026-12-18)

- **GitHub Pages** (dépôt `portofolio`) : le site est publié depuis `master`, sur `keamder.com`. Le certificat https est accordé pour `keamder.com` et `www.keamder.com` (valable jusqu'au 21/02/2027). **« Enforce HTTPS » est décoché** : `http://keamder.com` s'ouvre encore sans basculer en https.
- **Domaine vérifié chez GitHub** : non.
- **Cloudflare (DNS)** : `keamder.com` pointe vers GitHub (4 adresses), `www` vers `kinder2149.github.io`, `atelier-connecte` vers `atelier-connecte.github.io` (le site de L'Atelier Connecté, publié par **l'autre compte GitHub**, `atelier-connecte`).
- **Courrier** : aucun enregistrement MX. **Le domaine ne reçoit aucun e-mail** : une adresse `…@keamder.com` n'existe pas.
- **Anti-usurpation** : aucun enregistrement TXT, ni SPF ni DMARC. N'importe qui peut donc envoyer un faux e-mail « de » `@keamder.com`.
- **L'Atelier Connecté** : son formulaire de contact passe par EmailJS et son adresse affichée est une adresse Gmail. Rien ne part au nom de `@keamder.com`.

## 2. Forcer le https (à faire)

1. Ouvre https://github.com/Kinder2149/portofolio
2. Clique sur **Settings** (sous le nom du dépôt).
3. Dans la colonne de gauche, partie **Code, planning, and automation**, clique sur **Pages**.
4. Sous **GitHub Pages**, coche la case **Enforce HTTPS**.

Contrôle : ouvre `http://keamder.com` ; la barre d'adresse doit afficher `https://keamder.com`. Cela peut prendre quelques minutes.

## 3. Vérifier le domaine chez GitHub : à ne PAS faire pour l'instant

Le plan prévoyait de vérifier `keamder.com` sur ton compte `Kinder2149`. **Je te le déconseille** : d'après la documentation GitHub, une fois le domaine vérifié, seuls les dépôts de ce compte peuvent publier sur `keamder.com` **et ses sous-domaines directs**, et un site d'un autre compte qui l'utilise en est retiré immédiatement. Or `atelier-connecte.keamder.com` est publié par le compte `atelier-connecte` : ton site de L'Atelier Connecté (le bouton « Demander un devis ») tomberait aussitôt.

Ce qu'on garde à la place, une règle simple : **le jour où tu retires un site de GitHub Pages, supprime d'abord sa ligne dans Cloudflare** (DNS, Records). Le risque de reprise du domaine n'existe que si une ligne pointe vers GitHub sans site derrière. Aujourd'hui, chaque ligne a son site, et il n'y a pas de ligne « joker » (`*`).

Si un jour les deux sites sont sur le même compte GitHub, la vérification redevient possible :
1. Photo de profil (en haut à droite) > **Settings** > **Pages** (partie **Code, planning, and automation**) > **Add a domain**.
2. Écris `keamder.com` puis **Add domain**.
3. GitHub affiche un enregistrement TXT à créer : nom `_github-pages-challenge-<ton compte>` et une valeur. Crée-le dans Cloudflare comme au point 4 (Type `TXT`, Name et Content recopiés de GitHub).
4. Reviens dans GitHub, puis **Verify** (ou les trois points à droite du domaine > **Continue verifying** > **Verify**). Garde l'enregistrement TXT ensuite.

## 4. Empêcher l'usurpation d'e-mails

Dans Cloudflare, pour chaque ligne ci-dessous :
1. Ouvre https://dash.cloudflare.com et clique sur **keamder.com**.
2. Menu de gauche : **DNS** > **Records**.
3. Clique sur **Add record**.
4. **Type** : `TXT` ; **Name** et **Content** : ceux du tableau ; **TTL** : laisse `Auto`.
5. Clique sur **Save**.

### Cas A : tu n'envoies aucun e-mail en `@keamder.com` (cas constaté)

C'est ton cas aujourd'hui : le domaine ne reçoit pas de courrier et L'Atelier Connecté envoie depuis Gmail et EmailJS.

| Type | Name | Content |
|---|---|---|
| TXT | `@` | `v=spf1 -all` |
| TXT | `_dmarc` | `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s` |

Effet : tout e-mail qui prétend venir de `@keamder.com` (ou d'un sous-domaine, comme `atelier-connecte.keamder.com`) est rejeté par les messageries.

### Cas B : tu envoies (ou enverras) des e-mails en `@keamder.com`

Par exemple avec Google Workspace, Zoho, Brevo, ou un formulaire réglé pour écrire depuis une adresse `@keamder.com`. **N'utilise pas le cas A** : tes propres e-mails seraient rejetés.

1. Dans l'aide de ton service d'envoi, relève sa valeur SPF (pour Google Workspace : `include:_spf.google.com`) et ses enregistrements DKIM (le service te les donne, à recopier tels quels dans Cloudflare).
2. Crée :

| Type | Name | Content |
|---|---|---|
| TXT | `@` | `v=spf1 include:<valeur du service> ~all` |
| TXT | `_dmarc` | `v=DMARC1; p=none` |

3. Après quelques semaines sans problème d'envoi, remplace la ligne `_dmarc` par `v=DMARC1; p=quarantine`, puis par `v=DMARC1; p=reject`.
4. S'il existe déjà une ligne qui commence par `v=spf1`, modifie-la au lieu d'en créer une seconde : deux lignes SPF s'annulent.

Contrôle (les deux cas) : après quelques minutes, l'outil gratuit https://mxtoolbox.com/SuperTool.aspx (« SPF Record Lookup » puis « DMARC Lookup » sur `keamder.com`) doit afficher les lignes créées.

## Sources

- GitHub, « Securing your GitHub Pages site with HTTPS » et « Verifying your custom domain for GitHub Pages » (docs.github.com).
- Cloudflare, « Create DNS records » (developers.cloudflare.com).
- Gouvernement britannique, « Protect domains that don't send email » (gov.uk), pour les valeurs du cas A.
