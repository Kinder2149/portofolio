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
import subprocess
import sys
import threading
import time
from datetime import datetime
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parent.parent
SORTIE = Path(__file__).resolve().parent / "resultats"
CAPTURES = SORTIE / "captures"

LARGEURS = {1280: 800, 390: 844}  # largeur : hauteur

# Sélecteurs des fenêtres : à ajuster ici si une étape les renomme.
OUVRIR_PROJET = ".projet"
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
]

GENERIQUES = ["défilement horizontal", "image cassée", "erreur console", "erreur de page",
              "ressource locale", "ouverture et capture"]

CONTROLES = []  # (nom, écrans concernés, fonction)


def controle(nom, ecrans):
    def inscrire(fonction):
        CONTROLES.append((nom, ecrans, fonction))
        return fonction
    return inscrire


# --- Contrôles de mission (C1 à C8) : à inscrire ici par les étapes suivantes ---

PAGES_SITE = ["accueil", "accueil-entier", "fenetre-projet", "fiche-contact"]


@controle("fondations : couleurs et police", PAGES_SITE)
def fond_encre_police(page, largeur):
    return page.evaluate("""() => {
        const s = getComputedStyle(document.body), defauts = [];
        if (s.backgroundColor !== 'rgb(238, 241, 245)') defauts.push('fond ' + s.backgroundColor);
        if (s.color !== 'rgb(34, 36, 40)') defauts.push('texte ' + s.color);
        const liens = [...document.querySelectorAll('link[href*="fonts.googleapis.com/css"]')].map(l => l.href);
        if (liens.length !== 1 || !liens[0].includes('Bricolage+Grotesque') || liens[0].includes('Poppins'))
            defauts.push('police chargée : ' + liens.join(' '));
        if (![...document.fonts].some(f => f.family.includes('Bricolage') && f.status === 'loaded'))
            defauts.push('Bricolage Grotesque non chargée');
        for (const e of document.querySelectorAll('body, body *')) {
            const c = getComputedStyle(e);
            if (!c.fontFamily.includes('Bricolage')) defauts.push('autre police sur ' + e.tagName + ' ' + e.className);
            if (!['400', '600', '800'].includes(c.fontWeight)) defauts.push('graisse ' + c.fontWeight + ' sur ' + e.className);
        }
        return defauts;
    }""")


@controle("fondations : formes et effets", PAGES_SITE)
def formes_effets(page, largeur):
    return page.evaluate("""() => {
        const defauts = new Set();
        for (const e of document.querySelectorAll('body, body *')) {
            for (const pseudo of [null, '::before', '::after']) {
                const c = getComputedStyle(e, pseudo), qui = e.tagName + ' .' + e.className + (pseudo || '');
                if (pseudo && c.content === 'none') continue;
                if (c.backgroundImage.includes('gradient') || (c.maskImage || '').includes('gradient'))
                    defauts.add('dégradé sur ' + qui);
                if (c.backdropFilter !== 'none' || c.filter.includes('blur')) defauts.add('flou sur ' + qui);
                if (c.animationName !== 'none') defauts.add('animation sur ' + qui);
                if (c.boxShadow !== 'none' && e.id !== 'project-modal') defauts.add('ombre sur ' + qui);
                if (!['0px', '8px'].includes(c.borderTopLeftRadius)) defauts.add('coin ' + c.borderTopLeftRadius + ' sur ' + qui);
                if (c.borderTopStyle !== 'none' && !['0px', '1px'].includes(c.borderTopWidth))
                    defauts.add('filet ' + c.borderTopWidth + ' sur ' + qui);
            }
        }
        return [...defauts];
    }""")


@controle("C1 : premier écran", ["accueil"])
def premier_ecran(page, largeur):
    return page.evaluate("""largeur => {
        const defauts = [], h = innerHeight;
        const textes = {
            '.hero-title': 'Valentin Coutry',
            '.hero-quoi': 'Je conçois des applications et des agents IA, et je les livre.',
            '.hero-preuve': "En ligne aujourd'hui : un outil de club utilisé, un jeu sur le Play Store, des boutiques clientes.",
            '.bouton-devis': 'Demander un devis',
            '.lien-linkedin': 'LinkedIn',
        };
        for (const [s, texte] of Object.entries(textes)) {
            const e = document.querySelector(s);
            if (!e) { defauts.push('absent ' + s); continue; }
            if (e.innerText.trim() !== texte) defauts.push('texte de ' + s + ' : ' + e.innerText);
            const r = e.getBoundingClientRect();
            if (!r.height || r.top < 0 || r.bottom > h) defauts.push('hors écran : ' + s);
        }
        const devis = document.querySelector('.bouton-devis');
        if (devis && !devis.href.includes('atelier-connecte.github.io/Atelier-Connect-')) defauts.push('devis mène à ' + devis.href);
        const img = document.querySelector('.perso img');
        if (!img) return [...defauts, 'personnage absent'];
        if (img.alt !== 'Portrait illustré de Valentin, capuche et sac à dos') defauts.push('texte alternatif : ' + img.alt);
        const r = img.getBoundingClientRect(), limite = largeur < 768 ? h + 80 : h - 100;
        if (r.width < 200 || r.top > limite) defauts.push('personnage trop bas ou trop petit : ' + r.top + ' / ' + r.width);
        return defauts;
    }""", largeur)


@controle("C2 : bandeau, bande jaune, menu", ["accueil"])
def bandeau_menu(page, largeur):
    return page.evaluate("""largeur => {
        const defauts = [], style = e => getComputedStyle(e);
        const tete = document.querySelector('.tete');
        if (!tete) return ['bandeau absent'];
        const t = tete.getBoundingClientRect();
        if (style(tete).backgroundColor !== 'rgb(89, 114, 143)') defauts.push('bandeau ' + style(tete).backgroundColor);
        if (t.left !== 0 || t.top !== 0 || t.width < document.documentElement.clientWidth) defauts.push('bandeau pas en pleine largeur');
        if (style(tete).position !== 'static') defauts.push('menu qui ne défile pas avec la page');
        const bande = document.querySelector('.bande'), nom = document.querySelector('.hero-title');
        const ecart = bande.getBoundingClientRect().top - nom.getBoundingClientRect().bottom;
        if (style(bande).backgroundColor !== 'rgb(221, 189, 62)' || ecart < 0 || ecart > 32) defauts.push('bande jaune absente sous le nom');
        const liens = [...document.querySelectorAll('.category-nav a')];
        const noms = liens.map(a => a.innerText.trim()).join(' | ');
        if (noms !== 'Architecture IA | Apps et jeux | Missions clientes | Méthode | Mes débuts') defauts.push('menu : ' + noms);
        for (const a of liens) {
            const r = a.getBoundingClientRect(), s = style(a);
            if (r.left < 0 || r.right > largeur) defauts.push('entrée coupée : ' + a.innerText);
            if (r.height < 44) defauts.push('entrée de menu trop basse : ' + r.height);
            if (s.backgroundColor !== 'rgba(0, 0, 0, 0)' || s.borderTopStyle !== 'none') defauts.push('menu pas en texte simple');
        }
        const perso = document.querySelector('.perso');
        for (const e of [perso, perso.querySelector('img')]) {
            const s = style(e);
            if (s.position === 'fixed' || s.borderTopStyle !== 'none' || s.borderTopLeftRadius !== '0px'
                || s.boxShadow !== 'none' || s.backgroundColor !== 'rgba(0, 0, 0, 0)') defauts.push('cadre autour du personnage');
        }
        if (document.querySelector('.profile-pic-static')) defauts.push('ancienne photo ronde présente');
        return [...new Set(defauts)];
    }""", largeur)


@controle("C4 : 13 projets visibles, un en grand par section", ["accueil-entier"])
def projets_visibles(page, largeur):
    return page.evaluate("""async largeur => {
        const defauts = [], projets = [...document.querySelectorAll('.projet')];
        if (projets.length !== 13) defauts.push(projets.length + ' projets');
        const grands = [...document.querySelectorAll('.category-section')]
            .flatMap(s => [...s.querySelectorAll('.projet.vedette h3')].map(h => h.innerText.trim())).join(' | ');
        if (grands !== 'LibreChat Jarvis | Ultimate Frisbee Manager | OPPI') defauts.push('en grand : ' + grands);
        if (document.querySelector('[class*="carousel"]')) defauts.push('carrousel présent');
        const code = await (await fetch('script.js')).text();
        if (code.includes('IntersectionObserver')) defauts.push('apparition au défilement');
        const formats = new Set(), enLigne = ['Publié sur le Play Store', 'En ligne'];
        for (const p of projets) {
            const nom = p.querySelector('h3').innerText, r = p.getBoundingClientRect();
            if (!r.height || r.left < 0 || r.right > largeur) defauts.push('pas visible : ' + nom);
            for (let e = p; e; e = e.parentElement) {
                const s = getComputedStyle(e);
                if (s.opacity !== '1' || s.visibility !== 'visible' || s.transform !== 'none') defauts.push('masqué ou animé : ' + nom);
            }
            const v = p.querySelector('.vignette').getBoundingClientRect(), img = p.querySelector('img');
            formats.add((v.width / v.height).toFixed(1));
            const i = img.getBoundingClientRect();
            if (getComputedStyle(img).objectFit !== 'contain' || i.height > v.height || i.width > v.width)
                defauts.push('capture rognée : ' + nom);
            const etat = p.querySelector('.etat');
            if (etat) {
                if (getComputedStyle(etat).textTransform !== 'none') defauts.push('statut en majuscules : ' + nom);
                const point = etat.querySelector('.point');
                if (!!point !== enLigne.includes(etat.innerText.trim())) defauts.push('point vert à tort ou absent : ' + nom);
                if (point && getComputedStyle(point).backgroundColor !== 'rgb(47, 125, 79)') defauts.push('point pas vert : ' + nom);
            }
        }
        if (formats.size !== 1) defauts.push('formats de vignettes : ' + [...formats].join(' '));
        for (const t of document.querySelectorAll('h2, h3'))
            if (/\\p{Extended_Pictographic}/u.test(t.innerText)) defauts.push('émoji dans un titre : ' + t.innerText);
        return [...new Set(defauts)];
    }""", largeur)


@controle("C5 : fenêtre de détail, trois fermetures", ["accueil-entier"])
def fenetre_fermetures(page, largeur):
    defauts = []
    projets = page.locator(OUVRIR_PROJET)
    fermetures = {
        "croix": lambda: page.locator("#close-modal").click(),
        "clic à côté": lambda: page.mouse.click(5, 5),
        "Échap": lambda: page.keyboard.press("Escape"),
    }
    for n in range(projets.count()):
        nom = projets.nth(n).locator("h3").inner_text()
        for mode, fermer in fermetures.items():
            # clic sur la vignette : toute la surface du projet doit ouvrir sa fenêtre
            projets.nth(n).locator(".vignette").click(force=True)
            page.locator(FENETRE_PROJET).wait_for(state="visible")
            titre = page.locator(".modal-title").inner_text()
            if titre != nom:
                defauts.append(f"fenêtre de {nom} : titre {titre}")
            fermer()
            try:
                page.locator("#project-modal").wait_for(state="hidden", timeout=3000)
            except Exception:
                return defauts + [f"ne se ferme pas ({mode}) : {nom}"]
    page.evaluate("() => { document.activeElement.blur(); scrollTo({top: 0, behavior: 'instant'}); }")
    return defauts


CIBLES = """(racine) => [...document.querySelectorAll(racine)]
    .filter(e => !e.matches('.projet-ouvrir') && e.getClientRects().length
                 && getComputedStyle(e).visibility === 'visible')
    .map(e => [e.innerText.trim() || e.id || e.className, e.getBoundingClientRect()])
    .filter(([, r]) => r.height < 44 || r.width < 44)
    .map(([nom, r]) => 'cible trop petite : ' + nom + ' ' + Math.round(r.width) + 'x' + Math.round(r.height))"""


@controle("C6 : rien ne dépasse, cibles de 44 px", PAGES_SITE)
def largeur_cibles(page, largeur):
    depasse = page.evaluate("""largeur => [...document.querySelectorAll('body *')]
        .filter(e => e.getClientRects().length && getComputedStyle(e).visibility === 'visible'
                     && (e.getBoundingClientRect().right > largeur + 1 || e.getBoundingClientRect().left < -1))
        .map(e => 'dépasse : ' + e.tagName + ' .' + e.className)""", largeur)
    return depasse + page.evaluate(CIBLES, "a, button")


@controle("C5 : contenu des 13 fenêtres", ["accueil-entier"])
def fenetres_contenu(page, largeur):
    defauts = []
    projets = page.locator(OUVRIR_PROJET)
    for n in range(projets.count()):
        projets.nth(n).locator(".vignette").click(force=True)
        page.locator(FENETRE_PROJET).wait_for(state="visible")
        page.wait_for_timeout(450)  # fin de la transition
        nom = page.locator(".modal-title").inner_text()
        defauts += [f"{nom} : {d}" for d in page.evaluate("""() => {
            const d = [], m = document.getElementById('project-modal');
            if (m.querySelector('.tag')) d.push('technologies en puces');
            if (!m.querySelector('.modal-stack')) d.push('technologies absentes');
            if (/lien à venir/i.test(m.innerText)) d.push('« Lien à venir »');
            if (getComputedStyle(m).boxShadow === 'none') d.push('fenêtre sans ombre');
            for (const e of [m, ...m.querySelectorAll('*')])
                if (e.clientWidth && e.scrollWidth > e.clientWidth + 1) d.push('défilement horizontal : .' + e.className);
            m.scrollTop = m.scrollHeight;
            const c = document.getElementById('close-modal').getBoundingClientRect(), r = m.getBoundingClientRect();
            if (c.top < r.top || c.bottom > r.bottom) d.push('croix hors de la fenêtre après défilement');
            return d;
        }""")]
        defauts += [f"{nom} : {d}" for d in page.evaluate(CIBLES, "#project-modal a, #project-modal button")]
        page.keyboard.press("Escape")
        page.locator("#project-modal").wait_for(state="hidden")
    page.evaluate("() => { document.activeElement.blur(); scrollTo({top: 0, behavior: 'instant'}); }")
    return defauts


@controle("C5 : fiche contact, Méthode et Débuts à la charte", ["fiche-contact"])
def fiche_textes(page, largeur):
    return page.evaluate("""() => {
        const d = [], croix = document.getElementById('close-profile-card').getBoundingClientRect();
        for (const e of document.querySelectorAll('.profile-card-content > *')) {
            const zone = document.createRange();
            zone.selectNodeContents(e);
            for (const r of zone.getClientRects())
                if (r.left < croix.right && r.right > croix.left && r.top < croix.bottom && r.bottom > croix.top)
                    d.push('la croix chevauche : ' + e.innerText);
        }
        if (getComputedStyle(document.getElementById('profile-card')).boxShadow !== 'none') d.push('ombre sur la fiche');
        for (const s of ['.method-text', '.debuts-text']) {
            const e = document.querySelector(s), titre = e.closest('section').querySelector('h2');
            if (Math.abs(e.getBoundingClientRect().left - titre.getBoundingClientRect().left) > 1
                || !['left', 'start'].includes(getComputedStyle(e).textAlign)) d.push('non aligné sur son titre : ' + s);
        }
        return d;
    }""")


class TexteAffiche(HTMLParser):
    """Texte affiché d'une page : titre et corps, sans scripts ni styles."""

    def __init__(self):
        super().__init__()
        self.morceaux, self._pile = [], []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._pile.append(tag)

    def handle_endtag(self, tag):
        if self._pile and self._pile[-1] == tag:
            self._pile.pop()

    def handle_data(self, data):
        if not self._pile:
            self.morceaux.append(data)


def texte_de(html):
    analyseur = TexteAffiche()
    analyseur.feed(html)
    return " ".join(" ".join(analyseur.morceaux).split())


@controle("C7 : pages Confidentialité et Conditions à la charte, texte inchangé", ["confidentialite", "conditions"])
def pages_juridiques(page, largeur):
    defauts = page.evaluate("""() => {
        const d = [], s = getComputedStyle(document.body);
        if (s.backgroundColor !== 'rgb(238, 241, 245)') d.push('fond ' + s.backgroundColor);
        const liens = [...document.querySelectorAll('link[href*="fonts.googleapis.com/css"]')].map(l => l.href);
        if (liens.length !== 1 || !liens[0].includes('Bricolage+Grotesque') || liens[0].includes('Poppins'))
            d.push('police chargée : ' + liens.join(' '));
        if (![...document.fonts].some(f => f.family.includes('Bricolage') && f.status === 'loaded'))
            d.push('Bricolage Grotesque non chargée');
        for (const e of document.querySelectorAll('body, body *')) {
            const c = getComputedStyle(e);
            if (!c.fontFamily.includes('Bricolage')) d.push('autre police sur ' + e.tagName + ' ' + e.className);
            if (!['400', '600', '800'].includes(c.fontWeight)) d.push('graisse ' + c.fontWeight + ' sur ' + e.tagName + ' ' + e.className);
        }
        const luminance = c => {
            const [r, g, b] = c.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
            return 0.2126 * r + 0.7152 * g + 0.0722 * b;
        };
        const contraste = (a, b) => {
            const x = luminance(a), y = luminance(b);
            return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
        };
        const rgb = t => t.match(/\\d+(\\.\\d+)?/g).slice(0, 3).map(Number);
        const fonds = [[238, 241, 245], [255, 255, 255]];
        for (const a of document.querySelectorAll('body a')) {
            if (!a.getClientRects().length) continue;
            let opacite = 1;
            for (let e = a; e; e = e.parentElement) opacite *= parseFloat(getComputedStyle(e).opacity);
            const couleur = rgb(getComputedStyle(a).color);
            if (opacite < 1 || Math.min(...fonds.map(f => contraste(couleur, f))) < 4.5)
                d.push('lien illisible : ' + a.innerText.trim() + ' ' + getComputedStyle(a).color + ' opacité ' + opacite.toFixed(2));
        }
        return d;
    }""")
    # Texte : identique à la branche master (titre et corps, mot pour mot).
    fichier = page.url.rsplit("/", 1)[-1]
    reference = subprocess.run(["git", "-C", str(RACINE), "show", f"master:{fichier}"],
                               capture_output=True, text=True, encoding="utf-8")
    if reference.returncode != 0:
        return defauts + [f"master:{fichier} introuvable"]
    # Seule exception admise (décision de Kinder, 2026-12-13) : « Poppins » devient « Bricolage Grotesque ».
    attendu = texte_de(reference.stdout)
    if fichier == "confidentialite.html":
        if attendu.count("« Poppins »") != 1:
            return defauts + ["master : « Poppins » absent ou présent plusieurs fois, exception non applicable"]
        attendu = attendu.replace("« Poppins »", "« Bricolage Grotesque »")
    reel = texte_de(page.content())
    if reel != attendu:
        rang = next((k for k, (a, b) in enumerate(zip(reel, attendu)) if a != b), min(len(reel), len(attendu)))
        defauts.append(f"texte différent de master vers le caractère {rang} : « {reel[rang:rang + 40]} »")
    return defauts


TITRES_SECTIONS = ["Architecture IA", "Apps et jeux", "Missions clientes", "Méthode", "Mes débuts"]
TITRES_PROJETS = ["LibreChat Jarvis", "Escape room", "FlashCard Memory", "Ultimate Frisbee Manager", "ClipFactory Empire"]
PITCHS_PROJETS = {
    "Ultimate Frisbee Manager": "La gestion complète d'un club de sport : exercices, entraînements et matchs. Une dizaine de personnes l'utilisent.",
    "ClipFactory Empire": "Un jeu de gestion : on part d'une machine et on bâtit un empire du trombone.",
}
TEXTE_METHODE = ("Je ne code pas au hasard avec une IA : je suis une méthode écrite et versionnée, la même sur chaque projet. "
                 "Chaque projet a sa fiche, ses règles et ses critères, fixés avant de commencer. "
                 "J'utilise aussi graphify, un outil qui dessine la carte d'un projet à partir de son code, "
                 "pour garder une vue claire quand il grossit.")
TEXTE_DEBUTS = ("Avant les agents IA, j'ai monté des dizaines de petits sites pour les événements que j'organisais "
                "comme référent jeunesse (jeux de piste, séjours, nouvelles aux familles), "
                "puis mes premières missions indépendantes sur Shopify.")


@controle("C8 : textes de la partie Textes (page et fenêtres)", ["accueil-entier"])
def textes_charte(page, largeur):
    attendu = {"sections": TITRES_SECTIONS, "projets": TITRES_PROJETS, "pitchs": PITCHS_PROJETS,
               "methode": TEXTE_METHODE, "debuts": TEXTE_DEBUTS}
    defauts = page.evaluate("""a => {
        const d = [], norm = t => t.replace(/\\s+/g, ' ').trim();
        const titres = [...document.querySelectorAll('main h2')].map(h => norm(h.textContent));
        if (JSON.stringify(titres) !== JSON.stringify(a.sections)) d.push('titres de section : ' + titres.join(' | '));
        const noms = [...document.querySelectorAll('.projet h3')].map(h => norm(h.textContent));
        for (const t of a.projets) if (!noms.includes(t)) d.push('titre de projet absent : ' + t);
        const pitchs = [...document.querySelectorAll('.projet-pitch')].map(p => norm(p.textContent));
        for (const [nom, texte] of Object.entries(a.pitchs)) if (!pitchs.includes(texte)) d.push('phrase absente de ' + nom);
        if (norm(document.querySelector('.method-text').textContent) !== a.methode) d.push('Méthode : texte différent');
        if (norm(document.querySelector('.debuts-text').textContent) !== a.debuts) d.push('Mes débuts : texte différent');
        const corps = document.body.cloneNode(true);
        corps.querySelectorAll('script').forEach(s => s.remove());
        const tout = norm(corps.textContent);
        for (const interdit of ['Ce que ça démontre', 'développé graphify']) if (tout.includes(interdit)) d.push('formule interdite : ' + interdit);
        return d;
    }""", attendu)
    projets = page.locator(OUVRIR_PROJET)
    for n in range(projets.count()):
        titre = projets.nth(n).locator("h3").inner_text().strip()
        if titre not in TITRES_PROJETS:
            continue
        projets.nth(n).locator(".vignette").click(force=True)
        page.locator(FENETRE_PROJET).wait_for(state="visible")
        page.wait_for_timeout(450)  # fin de la transition
        lu = page.locator("#project-modal .modal-title").text_content().strip()
        if lu != titre:
            defauts.append(f"fenêtre de {titre} : titre {lu}")
        if titre in PITCHS_PROJETS:
            pitch = " ".join(page.locator("#project-modal .modal-description").text_content().split())
            if pitch != PITCHS_PROJETS[titre]:
                defauts.append(f"fenêtre de {titre} : phrase différente")
        page.keyboard.press("Escape")
        page.locator("#project-modal").wait_for(state="hidden")
    page.evaluate("() => { document.activeElement.blur(); scrollTo({top: 0, behavior: 'instant'}); }")
    return defauts


class Serveur(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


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
                                      is_mobile=mobile, has_touch=mobile, locale="fr-FR")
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
