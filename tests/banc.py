"""Banc d'essai du portfolio.

Une seule commande, depuis la racine du projet :

    python tests/banc.py                 (niveau N1 par défaut ; --niveau N3 à la clôture)

Il sert le site en local, l'ouvre en 1280 px et 390 px, contrôle chaque écran
(défilement horizontal, images, erreurs), le capture, puis écrit le résumé dans
tests/resultats/resume.md. Code de sortie : 0 vert, 1 rouge.

Ajouter un écran : une ligne dans ECRANS.
Ajouter un contrôle de mission (C1 à C8) : une fonction décorée par @controle,
qui reçoit (page, largeur) et rend la liste des défauts (vide = vert).
"""
import argparse
import functools
import gzip
import re
import subprocess
import sys
import threading
import time
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from xml.etree import ElementTree

from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parent.parent
SORTIE = Path(__file__).resolve().parent / "resultats"
CAPTURES = SORTIE / "captures"

LARGEURS = {1280: 800, 390: 844}  # largeur : hauteur

# Sélecteurs des fenêtres : à ajuster ici si une étape les renomme.
OUVRIR_PROJET = "[data-projet]"
FENETRE_PROJET = "#project-modal.show"
OUVRIR_CONTACT = ".perso"
FICHE_CONTACT = "#profile-card.show"

# nom (= nom de la capture), page, (à toucher, à voir apparaître), capture de la page entière
ECRANS = [
    ("accueil", "index.html", None, False),
    ("accueil-entier", "index.html", None, True),
    ("fenetre-projet", "index.html", (OUVRIR_PROJET, FENETRE_PROJET), False),
    ("fiche-contact", "index.html", (OUVRIR_CONTACT, FICHE_CONTACT), False),
    ("confidentialite", "confidentialite.html", None, True),
    ("conditions", "conditions.html", None, True),
    ("introuvable", "404.html", None, True),
]

GENERIQUES = ["défilement horizontal", "image cassée", "erreur console", "erreur de page",
              "ressource locale", "ouverture et capture"]

CONTROLES = []  # (nom, écrans concernés, fonction)


def controle(nom, ecrans):
    def inscrire(fonction):
        CONTROLES.append((nom, ecrans, fonction))
        return fonction
    return inscrire


# --- Contrôles de mission : carnet de route (docs/PLAN_CARNET.md) ---

PAGES_SITE = ["accueil", "accueil-entier", "fenetre-projet", "fiche-contact"]
TOUTES = PAGES_SITE + ["confidentialite", "conditions"]
PROJETS = {"Vault Watch", "FlashCard Memory", "Vie en jeu", "Vault Read", "Ultimate Frisbee Manager",
           "Le Comptoir", "ClipFactory Empire", "Escape room", "OPPI", "Subteal",
           "Pointe de Rêve", "Le Tourbillon de la Vigne", "Hermès", "Pilotage",
           "Moneta", "Nickel", "Le personnage 3D", "Jarvis", "Pixelium", "Mello"}
DOUBLES = ["ClipFactory Empire"]  # montrés dans deux haltes, même fiche
# L'histoire (docs/PLAN_HISTOIRE.md, section 3) : titre de chaque halte et ses projets, dans l'ordre.
HISTOIRE = [
    ("Tout part d'un trombone", ["ClipFactory Empire"]),
    ("La 3D", ["Escape room", "Le personnage 3D"]),
    ("Jeux mobiles", ["ClipFactory Empire", "Pixelium", "Mello"]),
    ("Pour mon quotidien", ["Vault Watch", "Vault Read", "FlashCard Memory", "Moneta", "Nickel", "Vie en jeu"]),
    ("Pour mon entourage", ["Ultimate Frisbee Manager", "Le Comptoir"]),
    ("Pour des clients", ["OPPI", "Subteal", "Pointe de Rêve", "Le Tourbillon de la Vigne"]),
    ("Trouver ma méthode", []),
    ("À la recherche de Jarvis", ["Jarvis"]),
    ("Mon équipe", ["Hermès", "Pilotage"]),
    ("Et avant l'IA ?", []),
]
LIENS = {
    "https://atelier-connecte.keamder.com",
    "https://www.linkedin.com/in/valentin-coutry-ab1ba41a9/",
    "https://ultimate-frisbee-manager.vercel.app",
    "https://play.google.com/store/apps/details?id=com.kinder2149.paperclip2",
    "https://oppitoys.com", "https://subteal.fr/",
    "https://atelier-connecte.github.io/tourbillion_de_la_vigne/",
    "confidentialite.html", "conditions.html", "mailto:vcoutry@gmail.com",
}


@controle("polices contenues dans le site", TOUTES)
def polices(page, largeur):
    return page.evaluate("""async () => {
        await document.fonts.ready;
        const d = [];
        if (document.querySelector('link[href*="fonts.g"]')) d.push('appel à Google Fonts');
        for (const f of performance.getEntriesByType('resource'))
            if (!f.name.startsWith(location.origin) && !f.name.startsWith('data:')) d.push('ressource extérieure : ' + f.name);
        for (const famille of ['Permanent Marker', 'Patrick Hand'])
            if (![...document.fonts].some(f => f.family.includes(famille) && f.status === 'loaded'))
                d.push('police non chargée : ' + famille);
        return d;
    }""")


@controle("couverture et personnage", ["accueil"])
def couverture(page, largeur):
    return page.evaluate("""() => {
        const d = [], h1 = document.querySelector('h1').innerText.replace(/\\s+/g, ' ');
        if (!h1.includes('jeux de piste') || !h1.includes("une équipe d'IA")) d.push('titre : ' + h1);
        const img = document.querySelector('.perso img').getBoundingClientRect();
        if (img.width < 150 || img.top > innerHeight) d.push('personnage absent du premier écran');
        const b = document.querySelector('.couverture .bouton').getBoundingClientRect();
        if (b.bottom > innerHeight || b.height < 44) d.push('bouton devis hors écran ou trop petit');
        return d;
    }""")


@controle("haltes, paysages et sentier (animations réduites : tracé entier)", ["accueil-entier"])
def paysages(page, largeur):
    return page.evaluate("""() => {
        const d = [], haltes = [...document.querySelectorAll('.couverture, .etape, .arrivee')];
        if (haltes.length !== 12) d.push(haltes.length + ' haltes');
        haltes.forEach((h, i) => { if (!h.querySelector(':scope > .fond svg')) d.push('sans paysage : halte ' + i); });
        const nuit = haltes.flatMap((h, i) => h.querySelector(':scope > .fond circle[fill="#fff6e8"]') ? [i] : []);
        if (nuit.join() !== '7,8') d.push('étoiles sur les haltes : ' + nuit.join());
        const r = document.getElementById('rev');
        if (!r || !r.getAttribute('d')) d.push('sentier non tracé');
        else if (parseFloat(r.style.strokeDashoffset) !== 0) d.push('sentier non tracé en entier');
        return d;
    }""")


@controle("histoire : les haltes dans l'ordre, avec leurs projets", ["accueil-entier"])
def histoire(page, largeur):
    vu = page.evaluate("""() => [...document.querySelectorAll('.etape')].map(e => [e.querySelector('h2').textContent,
        [...new Set([...e.querySelectorAll('[data-projet]')].map(b => b.dataset.projet))]])""")
    d = [f"halte {i} : {v}" for i, (v, attendu) in enumerate(zip(vu, HISTOIRE), 1) if (v[0], v[1]) != attendu]
    if len(vu) != len(HISTOIRE):
        d.append(f"{len(vu)} haltes")
    d += ["phrase de carte vide" for t in page.locator("[data-carte]").all_text_contents() if not t.strip()]
    return d


@controle("confort sur téléphone : quotidien court et compact, pointe d'accueil vers le personnage", ["accueil-entier"])
def confort_telephone(page, largeur):
    if largeur > 760:
        return []
    halte = page.locator(".etape").nth(3)
    hauteur = halte.bounding_box()["height"]
    print(f"quotidien {largeur} : {hauteur:.0f} px")
    d = [f"« Pour mon quotidien » mesure {hauteur:.0f} px"] if hauteur > 2300 else []
    halte.screenshot(path=CAPTURES / f"quotidien-{largeur}.png", animations="disabled")
    d += page.evaluate("""() => {
        const d = [], boite = s => s.getBoundingClientRect();
        for (const a of document.querySelectorAll('.petit')) {
            const i = boite(a.querySelector('.tel')), t = boite(a.querySelector('.tel + div'));
            if (i.width < 60 || i.width > 100 || i.right > t.left || t.width < 180 || t.right > innerWidth)
                d.push('pas en ligne compacte : ' + a.dataset.projet);
        }
        const grand = boite(document.querySelector('.eventail'));
        if (grand.width < 280 || grand.height < 200) d.push("Vault Watch n'est plus en grand");
        const b = document.querySelector('.couverture .bulle'), photo = boite(document.querySelector('.couverture .moi'));
        const nom = boite(document.querySelector('.nom')), r = boite(b);
        if (r.top < photo.bottom || r.bottom > nom.top || r.top - photo.bottom > 40)
            d.push("accueil : la pointe de la bulle ne vise pas le personnage");
        return d;
    }""")
    page.evaluate("scrollTo({top: 0, behavior: 'instant'})")
    return d


@controle("Pixelium : textes exacts de la carte et de la fiche", ["accueil-entier"])
def pixelium(page, largeur):
    etat = "En test fermé sur le Play Store depuis décembre 2026"
    carte = page.locator('[data-projet="Pixelium"]')
    vu = carte.locator("p").all_text_contents()
    d = [] if vu == ["Les jeux classiques de Windows, réunis sur mon téléphone.", etat] else [f"carte : {vu}"]
    carte.locator(".projet-ouvrir").click()
    detail = page.locator(".modal-description").text_content()
    if detail != ("Une application Android qui réunit des jeux classiques : solitaire, démineur, FreeCell, "
                  "Spider, dame de pique. Elle fonctionne sans connexion."):
        d.append(f"détail : {detail}")
    if etat not in page.locator(".modal-meta").text_content():
        d.append("état absent de la fiche")
    page.locator("#close-modal").click()
    page.locator("#project-modal").wait_for(state="hidden")
    page.evaluate("() => { document.activeElement.blur(); scrollTo({top: 0, behavior: 'instant'}); }")
    return d


@controle("liens et projets", ["accueil-entier"])
def liens_projets(page, largeur):
    hrefs = set(page.evaluate("[...document.querySelectorAll('a')].map(a => a.getAttribute('href'))"))
    noms = set(page.evaluate("[...document.querySelectorAll('[data-projet]')].map(e => e.dataset.projet)"))
    d = [f"lien inattendu : {h}" for h in hrefs - LIENS] + [f"lien absent : {h}" for h in LIENS - hrefs]
    d += [f"projet absent : {n}" for n in PROJETS - noms]
    texte = page.locator("body").inner_text()
    if re.search(r"capture\s+à\s+venir", texte, re.I):
        d.append("« capture à venir » encore présent")
    for nom in ("FlashCard Memory", "Vault Watch"):
        bloc = " ".join(page.locator(f'[data-projet="{nom}"] .tampon').first.text_content().split())
        if "Play Store" not in bloc:
            d.append(f"{nom} non annoncé sur le Play Store")
    return d


_ADRESSES_VUES = {}


@controle("adresses en ligne : chaque lien externe répond", ["accueil-entier"])
def adresses(page, largeur):
    import urllib.request
    d = []
    for url in sorted(h for h in LIENS if h.startswith("https://") and "linkedin.com" not in h):  # LinkedIn refuse les robots (999)
        if url not in _ADRESSES_VUES:
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (banc portfolio)"})
                _ADRESSES_VUES[url] = urllib.request.urlopen(req, timeout=20).status
            except Exception as e:
                _ADRESSES_VUES[url] = getattr(e, "code", str(e))
        if _ADRESSES_VUES[url] != 200:
            d.append(f"{url} répond {_ADRESSES_VUES[url]}")
    return d


@controle("fenêtres de détail : clic, clavier, trois fermetures", ["accueil-entier"])
def fenetres(page, largeur):
    d = []
    boutons = page.locator("[data-projet] .projet-ouvrir")
    if boutons.count() != len(PROJETS) + len(DOUBLES):
        d.append(f"{boutons.count()} titres atteignables au clavier")
    for n in range(boutons.count()):
        nom = boutons.nth(n).text_content().strip()
        for mode in ("croix", "clic à côté", "Échap"):
            if mode == "Échap":
                boutons.nth(n).focus()
                page.keyboard.press("Enter")
            else:
                boutons.nth(n).click()
            page.locator(FENETRE_PROJET).wait_for(state="visible")
            if page.locator(".modal-title").text_content().strip() != nom:
                d.append(f"mauvaise fenêtre pour {nom}")
            trop = page.evaluate("""() => { const m = document.getElementById('project-modal');
                return m.scrollWidth > m.clientWidth + 1; }""")
            if trop:
                d.append(f"fenêtre de {nom} : défilement horizontal")
            if mode == "croix":
                page.locator("#close-modal").click()
            elif mode == "clic à côté":
                page.mouse.click(3, 3)
            else:
                page.keyboard.press("Escape")
            page.locator("#project-modal").wait_for(state="hidden", timeout=3000)
    page.evaluate("() => { document.activeElement.blur(); scrollTo({top: 0, behavior: 'instant'}); }")
    return d


@controle("e-mail cliquable en pied de page", ["accueil-entier"])
def courriel(page, largeur):
    lien = page.locator('.arrivee a[href="mailto:vcoutry@gmail.com"]')
    return [] if lien.count() == 1 and lien.is_visible() else ["adresse absente du pied de page"]


@controle("clavier : le curseur entre dans la fenêtre, y reste, et revient", ["accueil-entier"])
def clavier(page, largeur):
    d = []
    dedans = "id => document.getElementById(id).contains(document.activeElement)"
    anneau = "() => getComputedStyle(document.activeElement).outlineStyle"
    departs = [(f'[data-projet="{nom}"] .projet-ouvrir', "project-modal", nom) for nom in sorted(PROJETS)]
    departs += [(f'[data-projet="{nom}"] .projet-ouvrir >> nth=1', "project-modal", nom + " (seconde halte)") for nom in DOUBLES]
    departs.append((".perso", "profile-card", "fiche de contact"))
    for selecteur, boite, nom in departs:
        depart = page.locator(selecteur if "nth=" in selecteur else selecteur + " >> nth=0")
        for fermeture in ("Échap", "Entrée sur la croix"):
            depart.focus()
            page.keyboard.press("Enter")
            if not page.evaluate(dedans, boite):
                d.append(f"{nom} : le curseur n'entre pas")
            if page.evaluate(anneau) == "none":
                d.append(f"{nom} : pas d'anneau de focus dans la fenêtre")
            for touche in ["Tab"] * 4 + ["Shift+Tab"] * 4:
                page.keyboard.press(touche)
                if not page.evaluate(dedans, boite):
                    d.append(f"{nom} : le curseur sort avec {touche}")
                    break
            if fermeture != "Échap":
                page.locator(f"#{boite} .close-button").focus()
            page.keyboard.press("Escape" if fermeture == "Échap" else "Enter")
            page.locator(f"#{boite}").wait_for(state="hidden", timeout=3000)
            if not depart.evaluate("e => e === document.activeElement"):
                d.append(f"{nom} : le curseur ne revient pas ({fermeture})")
    # Ouverture à la souris sur la photo : au retour, le titre du projet.
    page.locator('figure[data-projet="Ultimate Frisbee Manager"]').click()
    page.keyboard.press("Escape")
    if not page.locator('.fiche[data-projet="Ultimate Frisbee Manager"] .projet-ouvrir').evaluate("e => e === document.activeElement"):
        d.append("photo cliquée : le curseur ne revient pas au titre")
    page.evaluate("() => { document.activeElement.blur(); scrollTo({top: 0, behavior: 'instant'}); }")
    return d


@controle("pages Confidentialité et Conditions au même habit", ["confidentialite", "conditions"])
def pages_juridiques(page, largeur):
    return page.evaluate("""() => {
        const d = [], s = getComputedStyle(document.body);
        if (s.backgroundColor !== 'rgb(239, 230, 210)') d.push('fond ' + s.backgroundColor);
        if (!s.fontFamily.includes('Patrick Hand')) d.push('police ' + s.fontFamily);
        if (!document.querySelector('.legal-page')) d.push('feuille absente');
        if (document.body.innerText.includes('Google Fonts')) d.push('mention périmée de Google Fonts');
        return d;
    }""")


@controle("référencement : titre, aperçu, icône, fiche d'identité", ["accueil", "confidentialite", "conditions"])
def referencement(page, largeur):
    return page.evaluate("""async () => {
        const d = [], v = s => document.querySelector(s)?.getAttribute('content') || '';
        const local = u => new URL(u).pathname;
        const lit = async u => { const r = await new Promise(ok => { const i = new Image();
            i.onload = () => ok([i.naturalWidth, i.naturalHeight]); i.onerror = () => ok(null); i.src = u; }); return r; };
        const canon = document.querySelector('link[rel=canonical]')?.href || '';
        if (!canon.startsWith('https://keamder.com/')) d.push('adresse canonique : ' + canon);
        if (!v('meta[name=description]')) d.push('description absente');
        const icones = [...document.querySelectorAll('link[rel=icon], link[rel=apple-touch-icon]')];
        if (icones.length < 3) d.push('icônes déclarées : ' + icones.length);
        for (const i of icones) if (!await lit(i.href)) d.push('icône illisible : ' + i.getAttribute('href'));
        if (local(location.href) === '/index.html') {
            if (document.title.length > 60) d.push('titre trop long');
            if (v('meta[name=description]').length > 160) d.push('description trop longue');
            for (const p of ['title', 'description', 'url', 'image'])
                if (!v(`meta[property="og:${p}"]`)) d.push('aperçu sans ' + p);
            const t = await lit(local(v('meta[property="og:image"]') || location.href));
            if (!t || t[0] !== 1200 || t[1] !== 630) d.push('image de partage : ' + t);
            try { JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent); }
            catch (e) { d.push("fiche d'identité illisible"); }
        }
        return d;
    }""")


@controle("robots, plan du site et page introuvable", ["introuvable"])
def fichiers_moteurs(page, largeur):
    d = []
    racine = page.url.rsplit("/", 1)[0] + "/"
    robots = page.request.get(racine + "robots.txt")
    if not robots.ok or "Sitemap: https://keamder.com/sitemap.xml" not in robots.text():
        d.append("robots.txt absent ou sans plan du site")
    plan = page.request.get(racine + "sitemap.xml")
    if not plan.ok:
        d.append("sitemap.xml absent")
    else:
        for adresse in [e.text for e in ElementTree.fromstring(plan.body()).iter() if e.tag.endswith("loc")]:
            if not page.request.get(racine + adresse.removeprefix("https://keamder.com/")).ok:
                d.append(f"plan du site : {adresse} introuvable")
    relatifs = page.evaluate("""() => [...document.querySelectorAll('[href], [src]')]
        .map(e => e.getAttribute('href') || e.getAttribute('src')).filter(u => !u.startsWith('/'))""")
    d += [f"chemin relatif sur la page 404 : {u}" for u in relatifs]
    return d


BULLES = [  # docs/PLAN_HISTOIRE.md, section 3 : accueil, dix haltes, arrivée
    "Moi, c'est Valentin. Suivez-moi, je vous raconte.",
    "Une vidéo sur les risques de l'IA : on lui demande de fabriquer des trombones, et elle finit par y sacrifier le monde entier. J'ai voulu en faire un jeu, sans savoir coder : c'est l'IA qui écrivait le code. Elle n'était pas encore dans mon ordinateur, alors je faisais les allers-retours à la main, en cherchant à comprendre.",
    "Je ne suis pas doué de mes mains, ni pour dessiner, ni pour bricoler. Avec l'IA, mes idées prennent forme quand même. Même moi, en 3D.",
    "Les jeux, j'y reviens toujours. Je les imagine, l'IA les code, et ils tiennent dans la poche.",
    "Alors j'ai imaginé ce qui me manquait, et l'IA l'a codé : suivre mes séries et mes lectures, réviser, tenir mes comptes, partager le ménage.",
    "Puis pour les autres : un club, une buvette.",
    "On m'a aussi confié des boutiques en ligne.",
    "J'ai voulu mieux travailler avec l'IA, alors j'ai écrit ma méthode. Elle est montée à 28 fichiers. Je l'ai ramenée à 5.",
    "Je voulais mon Jarvis. J'en ai fait construire trois versions par l'IA. Aucune n'est restée, mais j'ai continué.",
    "Aujourd'hui, j'ai Hermès : une équipe d'agents, sur mon propre serveur. Et Pilotage me montre où en sont mes projets, jusque sur mon téléphone.",
    "Je trifouillais déjà : des petits sites sur Wix, pour les jeux de piste et les séjours que j'organisais.",
    "À vous : on fait la suite ensemble ?",
]
# Ce qu'on lit : texte, visibilité, dans la largeur, avant le titre.
LIRE_BULLES = """() => [...document.querySelectorAll('.bulle')].map(b => { const s = getComputedStyle(b),
    r = b.getBoundingClientRect(), titre = b.parentElement.querySelector('h1, h2');
    return { texte: b.textContent.replace(/\\s+/g, ' ').trim(), visible: s.opacity === '1' && s.visibility === 'visible' && r.height > 0,
        large: r.left >= 0 && r.right <= document.documentElement.clientWidth,
        avant: !!titre && r.bottom <= titre.getBoundingClientRect().top }; })"""


def defauts_bulles(page, cas):
    vu = page.evaluate(LIRE_BULLES)
    d = [] if [v["texte"] for v in vu] == [f"« {t} »" for t in BULLES] else [f"{cas} : textes des bulles"]
    d += [f"{cas} : bulle {i} {quoi}" for i, v in enumerate(vu)
          for cle, quoi in (("visible", "illisible"), ("large", "hors de la largeur"), ("avant", "pas avant le titre"))
          if not v[cle]]
    return d


@controle("bulles : texte et lisibilité (animations réduites, sans JavaScript, sans 3D)", ["accueil-entier"])
def bulles(page, largeur):
    d = defauts_bulles(page, "animations réduites")
    reglages = dict(viewport={"width": largeur, "height": LARGEURS[largeur]}, locale="fr-FR")
    for cas in ("sans JavaScript", "sans 3D"):
        c = page.context.browser.new_context(**reglages, reduced_motion="no-preference",
                                             java_script_enabled=cas != "sans JavaScript")
        if cas == "sans 3D":  # économie de données : le compagnon ne part pas
            c.add_init_script("Object.defineProperty(navigator, 'connection', {value: {saveData: true}})")
        p = c.new_page()
        p.goto(page.url, wait_until="load")
        p.wait_for_timeout(900)
        d += defauts_bulles(p, cas)
        d += [f"{cas} : phrase de carte vide" for t in p.locator("[data-carte]").all_text_contents() if not t.strip()]
        c.close()
    return d


@controle("bulles : ouverture à l'arrivée, restent ouvertes, rien ne bouge", ["accueil"])
def ouverture_bulles(page, largeur):
    c = page.context.browser.new_context(viewport={"width": largeur, "height": LARGEURS[largeur]},
                                         locale="fr-FR", reduced_motion="no-preference")
    p = c.new_page()
    p.route("**/avatar.js", lambda route: route.abort())  # le sentier seul : ses pieds sont au bout des pointillés
    p.goto(page.url, wait_until="load")
    p.wait_for_timeout(900)
    ouvertes = lambda: [v["visible"] for v in p.evaluate(LIRE_BULLES)]
    places = "() => [...document.querySelectorAll('h1, h2')].map(h => h.getBoundingClientRect().top + scrollY)"
    d = [] if ouvertes() == [True] + [False] * 11 else [f"en haut de page : {ouvertes()}"]
    avant = p.evaluate(places)
    for i in range(1, 12):
        p.evaluate(f"""() => document.querySelectorAll('.bulle')[{i}].scrollIntoView({{block: 'center', behavior: 'instant'}})""")
        p.wait_for_timeout(500)
        if not ouvertes()[i]:
            d.append(f"la bulle {i} ne s'ouvre pas à sa halte")
    p.evaluate("scrollTo({top: 0, behavior: 'instant'})")
    p.wait_for_timeout(500)
    if not all(ouvertes()):
        d.append("une bulle se referme en remontant")
    if any(abs(a - b) > 1 for a, b in zip(avant, p.evaluate(places))):
        d.append("la page bouge à l'ouverture des bulles")
    c.close()
    return d


@controle("haltes : le bout du sentier attend, puis rattrape sans saut, à l'aller et au retour", ["accueil"])
def arrets(page, largeur):
    c = page.context.browser.new_context(viewport={"width": largeur, "height": LARGEURS[largeur]},
                                         locale="fr-FR", reduced_motion="no-preference")
    p = c.new_page()
    p.route("**/avatar.js", lambda route: route.abort())  # le sentier seul : ses pieds sont au bout des pointillés
    p.goto(page.url, wait_until="load")
    p.wait_for_timeout(900)
    d = p.evaluate("""() => {
        const d = [], r = document.getElementById('rev'), H = innerHeight, haut = innerWidth <= 760 ? 84 : 140;
        const bout = y => { scrollTo({top: y, behavior: 'instant'}); dispatchEvent(new Event('scroll'));
            return r.getPointAtLength(r.getTotalLength() - parseFloat(r.style.strokeDashoffset)).y; };
        const fin = document.documentElement.scrollHeight - H, balises = [...document.querySelectorAll('.balise')];
        balises.forEach((b, i) => {
            const bas = b.getBoundingClientRect().bottom + scrollY, a = bas + haut + 8;
            const debut = bout(a - .8 * H + 2), apres = bout(a - .8 * H + 60);
            if (Math.abs(debut - a) > 3 || Math.abs(apres - a) > 3)
                d.push(`halte ${i + 1} : pas d'arrêt (${Math.round(debut - a)}, ${Math.round(apres - a)})`);
        });
        const aller = [], pas = 20;
        for (let y = 0; y < fin; y += pas) aller.push(bout(y));
        aller.push(bout(fin));
        if (aller.some((v, i) => i && (v < aller[i - 1] - 1 || v - aller[i - 1] > 3 * pas))) d.push('saut ou recul du bout du sentier');
        for (let i = aller.length - 2; i >= 0; i--)
            if (Math.abs(bout(i * pas) - aller[i]) > 1) { d.push('retour différent'); break; }
        if (r.getTotalLength() - (bout(fin), r.getTotalLength() - parseFloat(r.style.strokeDashoffset)) > 1)
            d.push("il n'atteint pas l'arrivée");
        // à l'arrivée, la bulle est à côté de lui (à sa gauche à l'ordinateur, à sa droite au téléphone), à sa hauteur
        const pied = r.getPointAtLength(r.getTotalLength()), b = document.querySelector('.arrivee .bulle');
        const x = b.offsetLeft, y = b.getBoundingClientRect().top + scrollY;
        const ecart = innerWidth <= 760 ? x - pied.x : pied.x - (x + b.offsetWidth);
        if (ecart < 25 || ecart > 100 || y > pied.y - haut / 2 || y + b.offsetHeight < pied.y - haut)
            d.push(`arrivée : bulle pas à côté de lui (${Math.round(ecart)}, ${Math.round(y - pied.y)})`);
        // elle ne recouvre rien de la dernière halte
        if ([...document.querySelectorAll('.souvenir *:not(.fond, .fond *)')].some(e => {
                const q = e.getBoundingClientRect(); return q.height && q.bottom + scrollY > y; }))
            d.push('arrivée : la bulle recouvre la dernière halte');
        return d;
    }""")
    c.close()
    return d


# --- Contrôles de mission : le compagnon de route (avatar 3D) ---

POIDS_MAXI = 2_000_000  # octets du premier chargement de l'accueil, texte compressé comme en ligne


@controle("compagnon de route : sortie, sentier, retour, fiche, image fixe, poids", ["accueil"])
def compagnon(page, largeur):
    # Les autres écrans sont en animations réduites et sans 3D matérielle : il faut un navigateur à part.
    materiel = ["--enable-gpu", "--ignore-gpu-blocklist"] + (["--use-angle=d3d11"] if sys.platform == "win32" else [])
    try:
        navigateur = page.context.browser.browser_type.launch(channel="chrome", args=materiel)
    except Exception as e:
        return ["NON CONTRÔLÉ : Google Chrome ne se lance pas (" + str(e).splitlines()[0] + ")"]
    d = []
    mobile = largeur < 768
    reglages = dict(viewport={"width": largeur, "height": LARGEURS[largeur]}, is_mobile=mobile,
                    has_touch=mobile, locale="fr-FR")
    etat = "document.querySelector('canvas').avatar.etat()"
    image_fixe = """(() => { const i = document.querySelector('.perso img');
        return i.complete && i.naturalWidth > 0 && getComputedStyle(i).opacity === '1'; })()"""
    try:
        p = navigateur.new_context(**reglages, reduced_motion="no-preference").new_page()
        p.on("pageerror", lambda e: d.append(f"erreur de page : {e}"))
        p.on("console", lambda m: m.type in ("error", "warning") and "GPU stall" not in m.text
             and d.append("console : " + m.text))
        Serveur.demandes.clear()
        p.goto(page.url, wait_until="load")
        for _ in range(200):  # pas de wait_for_function : la politique de contenu du site l'interdit
            if p.evaluate("!!document.querySelector('canvas')?.avatar"):
                break
            p.wait_for_timeout(200)
        else:
            materielle = p.evaluate("""() => { const g = document.createElement('canvas')
                .getContext('webgl2', { failIfMajorPerformanceCaveat: true });
                if (!g) return false; const i = g.getExtension('WEBGL_debug_renderer_info');
                return !(i && /swiftshader|llvmpipe|software/i.test(g.getParameter(i.UNMASKED_RENDERER_WEBGL))); }""")
            return d + ["le personnage 3D n'apparaît pas" if materielle else
                        "NON CONTRÔLÉ : ce navigateur n'a pas de 3D matérielle, le compagnon n'a pas été essayé"]
        p.wait_for_timeout(1500)
        poids = 0
        for fichier in Serveur.demandes:
            octets = fichier.read_bytes()
            texte = fichier.suffix in (".html", ".js", ".css", ".svg", ".ttf")
            poids += len(gzip.compress(octets, 6)) if texte else len(octets)
        print(f"accueil {largeur} : {poids / 1e6:.2f} Mo au premier chargement")
        if poids >= POIDS_MAXI:
            d.append(f"accueil trop lourd : {poids / 1e6:.2f} Mo")

        def aller(y):
            p.evaluate(f"scrollTo({{top: {y}, behavior: 'instant'}})")
            p.wait_for_timeout(600)
            for _ in range(60):
                e = p.evaluate(etat)
                if e["u"] == e["but"]:
                    break
                p.wait_for_timeout(100)
            return e

        fin = p.evaluate("document.documentElement.scrollHeight - innerHeight")
        for y in (900, fin // 2, fin):
            e = aller(y)
            if not p.evaluate("!!document.querySelector('canvas.compagnon')"):
                d.append(f"il ne sort pas de la photo (défilement {y})")
                continue
            ecart = ((e["pieds"]["x"] - e["bout"]["x"]) ** 2 + (e["pieds"]["y"] - e["bout"]["y"]) ** 2) ** 0.5
            if ecart > 3:
                d.append(f"pieds à {ecart:.0f} points du bout du sentier (défilement {y})")
        aller(0)
        p.wait_for_timeout(1500)
        if not p.evaluate("!!document.querySelector('.perso canvas')"):
            d.append("il ne revient pas dans la photo en haut de page")
        p.locator(OUVRIR_CONTACT).click()
        try:
            p.locator(FICHE_CONTACT).wait_for(state="visible", timeout=3000)
        except Exception:
            d.append("la fiche de contact ne s'ouvre pas depuis la photo")

        r = navigateur.new_context(**reglages, reduced_motion="reduce").new_page()
        r.goto(page.url, wait_until="load")
        r.wait_for_timeout(3000)
        if r.evaluate("!!document.querySelector('canvas')") or not r.evaluate(image_fixe):
            d.append("animations réduites : l'image fixe n'est pas seule dans la photo")

        # Il est déjà sorti quand les animations sont coupées, ou quand la 3D lâche : il ne doit plus réapparaître.
        for cas in ("animations coupées en route", "3D perdue en route"):
            q = navigateur.new_context(**reglages, reduced_motion="no-preference").new_page()
            q.on("pageerror", lambda e: d.append(f"{cas} : erreur de page : {e}"))
            q.add_init_script("const W = Worker; window.Worker = class extends W { constructor(...a) { super(...a); window.ouvrier3d = this; } }")
            q.goto(page.url, wait_until="load")
            for _ in range(200):
                if q.evaluate("!!document.querySelector('canvas')?.avatar"):
                    break
                q.wait_for_timeout(200)
            q.evaluate("scrollTo({top: 900, behavior: 'instant'})")
            q.wait_for_timeout(2500)
            if not q.evaluate("!!document.querySelector('canvas.compagnon')"):
                d.append(f"{cas} : il n'était pas sorti, cas non essayé")
                continue
            if cas.startswith("animations"):
                q.emulate_media(reduced_motion="reduce")
            else:
                q.evaluate("window.ouvrier3d.onmessage({data: {type: 'abandon', raison: ''}})")
            for y in (1500, 0, 1200):
                q.evaluate(f"scrollTo({{top: {y}, behavior: 'instant'}})")
                q.wait_for_timeout(900)
                if q.evaluate("!!document.querySelector('canvas.compagnon')") or not q.evaluate(image_fixe):
                    d.append(f"{cas} : l'image fixe n'est pas seule (défilement {y})")
            if cas.startswith("animations"):
                q.emulate_media(reduced_motion="no-preference")
                q.wait_for_timeout(2500)
                if not q.evaluate("!!document.querySelector('canvas.compagnon')"):
                    d.append("animations rétablies : il ne repart pas sur le sentier")
            q.context.close()
    finally:
        navigateur.close()
    return d


class Serveur(SimpleHTTPRequestHandler):
    demandes = []  # fichiers servis, pour mesurer le poids d'un chargement

    def log_message(self, *args):
        pass

    def send_head(self):
        chemin = Path(self.translate_path(self.path))
        chemin = chemin / "index.html" if chemin.is_dir() else chemin
        if chemin.is_file():
            self.demandes.append(chemin)
        return super().send_head()


def version_du_code(racine):
    def git(*args):
        return subprocess.run(["git", "-C", str(racine), *args], capture_output=True,
                              text=True, encoding="utf-8").stdout.strip()
    empreinte = git("rev-parse", "--short", "HEAD") or "inconnue"
    return empreinte + (" + modifications non enregistrées" if git("status", "--porcelain") else "")


def charger_tout(page):
    """Fait défiler la page (apparitions, images différées) puis attend les images."""
    page.evaluate("""async () => {
        const pause = ms => new Promise(r => setTimeout(r, ms));
        for (let y = 0; y < document.body.scrollHeight; y += innerHeight / 2) {
            scrollTo({top: y, behavior: 'instant'}); await pause(60);
        }
        const images = [...document.images];
        images.forEach(i => i.loading = 'eager');
        await Promise.race([
            Promise.all(images.map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))),
            pause(8000)
        ]);
        await document.fonts.ready;
        scrollTo({top: 0, behavior: 'instant'});
    }""")
    page.wait_for_timeout(900)  # fin des transitions


def verifier_ecran(navigateur, base, largeur, ecran):
    nom, fichier, ouverture, entiere = ecran
    defauts = []  # (contrôle, cause)
    mobile = largeur < 768
    contexte = navigateur.new_context(viewport={"width": largeur, "height": LARGEURS[largeur]},
                                      is_mobile=mobile, has_touch=mobile, locale="fr-FR", reduced_motion="reduce")
    page = contexte.new_page()
    page.set_default_timeout(8000)

    def console(message):
        url = message.location.get("url", "")
        # Les échecs de chargement extérieurs (polices en ligne...) ne sont pas des erreurs du site.
        externe = message.text.startswith("Failed to load resource") and not url.startswith(base)
        if message.type == "error" and not externe:
            defauts.append(("erreur console", message.text))

    def reponse(r):
        if r.url.startswith(base) and r.status >= 400:
            defauts.append(("ressource locale", f"{r.status} {r.url[len(base):]}"))

    def echec(requete):
        if requete.url.startswith(base) and "ERR_ABORTED" not in (requete.failure or ""):
            defauts.append(("ressource locale", f"{requete.failure} {requete.url[len(base):]}"))

    page.on("console", console)
    page.on("pageerror", lambda e: defauts.append(("erreur de page", str(e))))
    page.on("response", reponse)
    page.on("requestfailed", echec)

    try:
        statut = page.goto(base + fichier, wait_until="load", timeout=20000)
        if not statut or not statut.ok:
            defauts.append(("ressource locale", f"page introuvable : {fichier}"))
        charger_tout(page)
        if ouverture:
            declencheur, attendu = ouverture
            page.locator(declencheur).first.click()
            page.locator(attendu).first.wait_for(state="visible")
            page.wait_for_timeout(700)
            charger_images = "Promise.all([...document.images].map(i => i.decode().catch(() => 0)))"
            page.evaluate(charger_images)

        trop = page.evaluate("""largeur => {
            const total = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
            return total > largeur + 1 ? total : 0;
        }""", largeur)
        if trop:
            defauts.append(("défilement horizontal", f"page large de {trop} px pour {largeur} px"))
        cassees = page.evaluate("""() => [...document.images]
            .filter(i => i.complete && i.naturalWidth === 0)
            .map(i => i.getAttribute('src'))""")
        defauts += [("image cassée", source) for source in cassees]

        for nom_controle, ecrans, fonction in CONTROLES:
            if nom in ecrans:
                defauts += [(nom_controle, cause) for cause in fonction(page, largeur)]

        page.screenshot(path=CAPTURES / f"{nom}-{largeur}.png", full_page=entiere,
                        animations="disabled")
    except Exception as erreur:  # un écran en panne ne doit pas arrêter les autres
        defauts.append(("ouverture et capture", str(erreur).splitlines()[0]))
    finally:
        contexte.close()
    return list(dict.fromkeys(defauts))


def main():
    analyse = argparse.ArgumentParser(description="Banc d'essai du portfolio")
    analyse.add_argument("--niveau", default="N1", choices=["N1", "N2", "N3"])
    analyse.add_argument("--racine", type=Path, default=RACINE, help="dossier du site à servir")
    options = analyse.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    debut = time.monotonic()
    CAPTURES.mkdir(parents=True, exist_ok=True)
    for ancienne in CAPTURES.glob("*.png"):
        ancienne.unlink()

    serveur = ThreadingHTTPServer(("127.0.0.1", 0),
                                  functools.partial(Serveur, directory=str(options.racine)))
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()
    base = f"http://127.0.0.1:{serveur.server_address[1]}/"

    resultats = []  # (écran, largeur, défauts, durée)
    try:
        with sync_playwright() as p:
            navigateur = p.chromium.launch()
            for ecran in ECRANS:
                for largeur in LARGEURS:
                    depart = time.monotonic()
                    defauts = verifier_ecran(navigateur, base, largeur, ecran)
                    resultats.append((ecran[0], largeur, defauts, time.monotonic() - depart))
            navigateur.close()
    finally:
        serveur.shutdown()
        serveur.server_close()

    noms = GENERIQUES + [nom for nom, _, _ in CONTROLES]
    tous = [(c, cause, e, l) for e, l, defauts, _ in resultats for c, cause in defauts]
    lignes = [
        f"# Banc du portfolio : {'ROUGE' if tous else 'VERT'}",
        "",
        f"Date : {datetime.now():%Y-%m-%d %H:%M} · Code : {version_du_code(options.racine)} · "
        f"Niveau : {options.niveau} · Durée : {time.monotonic() - debut:.1f} s",
        "",
        "## Contrôles",
    ]
    lignes += [f"- {nom} : {'ROUGE' if any(t[0] == nom for t in tous) else 'vert'}" for nom in noms]
    lignes += ["", "## Écrans (capture : captures/<écran>-<largeur>.png)"]
    lignes += [f"- {e} {l} : {'ROUGE' if d else 'vert'} ({duree:.1f} s)" for e, l, d, duree in resultats]
    if tous:
        causes = {}
        for c, cause, e, l in tous:
            causes.setdefault((c, cause), []).append(f"{e} {l}")
        lignes += ["", "## Causes"]
        lignes += [f"- {c} : {cause} ({', '.join(ou)})" for (c, cause), ou in causes.items()]

    resume = "\n".join(lignes) + "\n"
    (SORTIE / "resume.md").write_text(resume, encoding="utf-8")
    print(resume)
    return 1 if tous else 0


if __name__ == "__main__":
    sys.exit(main())
