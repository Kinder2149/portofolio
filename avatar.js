// Le compagnon de route. Il salue dans la photo de l'en-tête, en sort au défilement, marche au bout des pointillés
// et suit la souris de la tête. L'image fixe reste, et le sentier reste comme avant, si : animations réduites,
// économie de données, navigateur trop ancien, pas de 3D matérielle, ou chargement raté.
// Ici : où il est. Comment il bouge : avatar/scene.js, à part de la page, pour ne pas la figer.
const bouton = document.querySelector('.perso');
const trace = document.getElementById('rev');
const calme = matchMedia('(prefers-reduced-motion: reduce)');
const telephone = matchMedia('(max-width: 760px)');

const TAILLE = { pc: 140, telephone: 84 };   // hauteur du personnage sur la route, en points d'écran
const CADRE_ROUTE = 2.3 / 1.8;               // côté de la toile / hauteur du personnage
const PIEDS = 0.975;                         // hauteur des pieds dans la toile (depuis le haut)
const ETROIT = 0.55;                         // largeur de la toile / hauteur, sur la route : elle ne dépasse pas la page
const VOYAGE = 800, COURSE = 2000;           // points par seconde : sortie de la photo, rattrapage

function possible() {
  if (!bouton || !trace || calme.matches || navigator.connection?.saveData) return false;
  return ['Worker', 'OffscreenCanvas', 'DecompressionStream', 'IntersectionObserver', 'ResizeObserver'].every(n => n in window)
    && 'transferControlToOffscreen' in HTMLCanvasElement.prototype;
}

// Sans compagnon, le sentier est tracé en entier : rien ne reste à découvrir.
function sentierEntier() {
  document.documentElement.dataset.sentier = 'entier';
  dispatchEvent(new Event('scroll'));
}

// La 3D ne part qu'une fois la page affichée et au calme.
function quandTranquille(f) {
  const lancer = () => 'requestIdleCallback' in window ? requestIdleCallback(f, { timeout: 2000 }) : setTimeout(f, 300);
  document.readyState === 'complete' ? lancer() : addEventListener('load', lancer, { once: true });
}

const borne = (v, a, b) => Math.min(b, Math.max(a, v));
const entre = (a, b, t) => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t });

function demarrer() {
  const toile = document.createElement('canvas');
  toile.setAttribute('aria-hidden', 'true');
  const ouvrier = new Worker(new URL('./avatar/scene.js', import.meta.url), { type: 'module' });
  const attentes = new Map();
  let numero = 0, arrete = false;     // arrete : la 3D a lâché, l'image fixe a repris la place pour de bon

  const abandon = raison => {
    arrete = true;
    ouvrier.terminate();
    bouton.classList.remove('vivant');
    toile.remove();
    if (raison) console.warn('Avatar 3D indisponible, image fixe conservée.', raison);
    sentierEntier();
  };
  const demander = message => new Promise(ok => { attentes.set(++numero, ok); ouvrier.postMessage({ ...message, id: numero }); });

  // --- la route : un premier trajet de la photo jusqu'au sentier, puis le sentier lui-même ---
  let route = null;       // { photo, cote, points (le trajet hors sentier), premier, avant, s0 }
  let u = 0, but = 0;     // distance parcourue sur la route : où il est, où il doit être
  let chemin = 0, cap = 0, sens = 1;   // chemin : tout ce qu'il a marché (rythme de la marche)
  const haut = () => TAILLE[telephone.matches ? 'telephone' : 'pc'];
  const dessine = () => trace.getTotalLength() - (parseFloat(trace.style.strokeDashoffset) || 0);
  const point = s => trace.getPointAtLength(s);
  const longueurA = y => {
    let a = 0, b = trace.getTotalLength();
    for (let i = 0; i < 20; i++) { const m = (a + b) / 2; point(m).y < y ? a = m : b = m; }
    return a;
  };

  function mesurer() {
    if (!trace.getAttribute('d')) return;
    const r = bouton.getBoundingClientRect(), cote = bouton.clientWidth;
    const photo = { x: r.left + r.width / 2 + scrollX, y: r.top + r.height / 2 + scrollY };
    const ancien = route;
    let s0 = 0, points;
    if (telephone.matches) {
      // par la marge de gauche : d'abord de côté, à hauteur de la photo, puis droit vers le début du sentier
      points = [photo, { x: point(0).x, y: photo.y + haut() / 2 }, point(0)];
    } else {
      // il sort par la gauche de la photo, entre le texte et elle, puis descend rejoindre le sentier
      const carte = bouton.closest('figure').getBoundingClientRect();
      s0 = longueurA(carte.bottom + scrollY + 1.1 * haut());
      const x = carte.left + scrollX - 0.25 * haut();
      points = [photo, { x, y: photo.y + haut() / 2 }, { x, y: carte.bottom + scrollY + 0.6 * haut() }, point(s0)];
    }
    const longueurs = points.slice(1).map((p, i) => Math.hypot(p.x - points[i].x, p.y - points[i].y));
    route = { photo, cote, points, longueurs, premier: longueurs[0], avant: longueurs.reduce((a, b) => a + b), s0 };
    if (ancien && u > ancien.avant) u = u - ancien.avant + ancien.s0 - s0 + route.avant;
  }

  // Où sont ses pieds, à la distance v de la photo (sur la page).
  function pieds(v) {
    const { points, longueurs, avant, s0 } = route;
    if (v >= avant) return point(s0 + v - avant);
    let i = 0;
    while (i < longueurs.length - 1 && v > longueurs[i]) v -= longueurs[i++];
    return entre(points[i], points[i + 1], longueurs[i] ? v / longueurs[i] : 1);
  }

  function viser() {
    if (!route) return;
    but = scrollY < 8 ? 0 : route.avant + borne(dessine() - route.s0, 0, trace.getTotalLength() - route.s0);
  }

  // --- la toile : dans la photo, ou posée sur la page ---
  let dehors = false, cadre = { x: 0, y: 0, cote: 0 }, coteEnvoye = 0, finesseEnvoyee = 0;
  function dimension(cote, large, finesse) {
    if (cote === coteEnvoye && finesse === finesseEnvoyee) return;
    coteEnvoye = cote; finesseEnvoyee = finesse;
    ouvrier.postMessage({ type: 'taille', cote, large, finesse });
  }
  function poser() {
    const q = borne(u / (route.premier || 1), 0, 1);
    const sorti = u > 0.5;
    if (sorti !== dehors) {
      dehors = sorti;
      toile.classList.toggle('compagnon', sorti);
      toile.removeAttribute('style');
      (sorti ? document.body : bouton).append(toile);
      if (sorti) guetteur.observe(toile); else guetteur.unobserve(toile);
      if (!sorti) ecran = true;
    }
    if (!sorti) {
      cadre = { x: route.photo.x, y: route.photo.y, cote: route.cote };
      dimension(route.cote, route.cote, Math.min(devicePixelRatio || 1, 2));
      return 0;
    }
    const cote = Math.round(haut() * CADRE_ROUTE);
    const centre = p => ({ x: p.x, y: p.y - cote * (PIEDS - 0.5) });
    const c = q < 1 ? entre(route.photo, centre(route.points[1]), q) : centre(pieds(u));
    const s = Math.round((route.cote + (cote - route.cote) * q) / 2) * 2;
    cadre = { x: c.x, y: c.y, cote: s };
    const large = Math.round(s * (1 - (1 - ETROIT) * q));
    // au bord droit, la marge vide de la toile est rognée (style.css) : la page ne s'élargit pas, lui ne bouge pas
    toile.style.width = Math.min(large, document.documentElement.clientWidth - (c.x - large / 2)) + 'px';
    toile.style.height = s + 'px';
    toile.style.transform = `translate(${c.x - large / 2}px,${c.y - s / 2}px)`;
    toile.classList.toggle('sort', q < 1);
    dimension(s, large, 2);          // calculé deux fois plus fin : sinon le visage grise en petit
    return q;
  }

  // Direction de marche : 0 face au visiteur, positif vers la droite ; de trois quarts, tourné vers le contenu.
  function direction(v) {
    const a = pieds(Math.max(0, v - 14)), b = pieds(v + 14);
    const dx = (b.x - a.x) * sens, dy = (b.y - a.y) * sens;
    const cote = b.x < document.documentElement.clientWidth / 2 ? 1 : -1;
    return Math.atan2(dx + cote * 0.6 * Math.abs(dy), dy);
  }

  // --- le regard : la souris, ou l'endroit touché ---
  let regard = null, oubli = 0;
  function regarder(x, y, duree) {
    regard = { x, y };
    clearTimeout(oubli);
    oubli = setTimeout(() => { regard = null; envoyer(); }, duree);
    reveiller();
    envoyer();
  }
  addEventListener('pointermove', e => { if (e.pointerType !== 'touch') regarder(e.clientX, e.clientY, 5000); }, { passive: true });
  addEventListener('pointerdown', e => regarder(e.clientX, e.clientY, e.pointerType === 'touch' ? 2500 : 5000), { passive: true });
  document.documentElement.addEventListener('pointerleave', e => { if (e.pointerType !== 'touch') { regard = null; envoyer(); } });

  let q = 0, pret3d = false, fin = false, fetes = 0;
  function envoyer() {
    if (!pret3d || !route) return;
    const tete = { x: cadre.x - scrollX, y: cadre.y - scrollY - cadre.cote * (0.18 + 0.07 * q) };
    ouvrier.postMessage({
      type: 'vie', q, cap: dehors ? cap * q : 0, chemin, cycle: 0.99 * haut(), fetes,
      regard: regard && { dx: regard.x - tete.x, dy: regard.y - tete.y, prof: dehors ? Math.max(160, 1.5 * haut()) : 320 },
    });
  }

  // --- le mouvement : il rejoint sa place ; au défilement ordinaire il est exactement au bout des pointillés ---
  let boucle = 0, avantMs = 0;
  function pas(ms) {
    boucle = 0;
    if (!route || arrete || calme.matches) return;
    const dt = Math.min(0.05, avantMs ? (ms - avantMs) / 1000 : 1 / 60);
    avantMs = ms;
    let ecart = but - u;
    // le trajet de la photo au sentier ne compte pas : il se fait toujours à pied
    const loin = pieds(Math.max(but, route.avant)).y - pieds(Math.max(u, route.avant)).y;
    if (Math.abs(loin) > 1.2 * innerHeight) {
      // saut (lien, touche Fin, défilement très rapide) : il réapparaît un peu avant et finit à pied
      u = Math.max(route.avant, Math.max(but, route.avant) - Math.sign(loin) * 0.25 * innerHeight);
      ecart = but - u;
      toile.animate?.([{ opacity: 0 }, { opacity: 1 }], 250);
    }
    const max = (u < route.avant - 1 || but === 0 ? VOYAGE : Math.abs(ecart) > 40 ? COURSE : Infinity) * dt;
    const d = borne(ecart, -max, max);
    u += d;
    chemin += Math.abs(d);
    if (Math.abs(u - but) < 0.5) u = but;
    if (Math.abs(d) > 0.6) sens = Math.sign(d);
    q = poser();
    if (dehors) cap = direction(u);
    // geste de victoire, une fois par arrivée
    const L = trace.getTotalLength();
    if (!fin && u === but && but >= route.avant + L - route.s0 - 8) { fin = true; fetes++; }
    else if (fin && but < route.avant + L - route.s0 - 150) fin = false;
    envoyer();
    voir();
    if (u !== but) boucle = requestAnimationFrame(pas); else avantMs = 0;
  }
  const bouger = () => { if (!boucle && !arrete && !calme.matches) boucle = requestAnimationFrame(pas); };

  // --- on ne dessine que ce qui se voit ---
  let ecran = true, photoVue = true, enVeille = false, sommeil = 0, etatMarche = '';
  function voir() {
    const oui = (dehors ? ecran : photoVue) && !document.hidden && !calme.matches && !enVeille;
    const cle = oui + ' ' + telephone.matches;
    if (cle !== etatMarche) { etatMarche = cle; ouvrier.postMessage({ type: 'marche', oui, telephone: telephone.matches }); }
  }
  // Sans aucun geste depuis 20 secondes, il se fige : rien n'est recalculé pour rien.
  function reveiller() {
    clearTimeout(sommeil);
    enVeille = false;
    sommeil = setTimeout(() => { enVeille = true; voir(); }, 20000);
    if (pret3d) voir();
  }
  const guetteur = new IntersectionObserver(e => { ecran = e[e.length - 1].isIntersecting; voir(); });

  function replacer() { mesurer(); viser(); if (route) bouger(); }

  function pret() {
    if (arrete) return;
    // Onglet ouvert en arrière-plan : la 3D peut être prête avant que le sentier soit tracé.
    if (!trace.getAttribute('d')) return addEventListener('sentier', pret, { once: true });
    pret3d = true;
    mesurer();
    viser();
    q = poser();
    bouton.classList.add('vivant');
    addEventListener('sentier', () => { if (!route) mesurer(); viser(); reveiller(); bouger(); });
    addEventListener('resize', () => requestAnimationFrame(() => requestAnimationFrame(replacer)));
    new ResizeObserver(() => requestAnimationFrame(() => requestAnimationFrame(replacer))).observe(document.querySelector('.page'));
    new IntersectionObserver(e => { photoVue = e[e.length - 1].isIntersecting; voir(); }).observe(bouton);
    document.addEventListener('visibilitychange', voir);
    calme.addEventListener('change', () => {
      if (arrete) return;
      if (calme.matches) { u = but = 0; if (route) q = poser(); }
      bouton.classList.toggle('vivant', !calme.matches);
      voir();
      if (!calme.matches) replacer();
    });
    telephone.addEventListener('change', () => { coteEnvoye = 0; requestAnimationFrame(replacer); });
    reveiller();
    voir();
    bouger();
    // Prise pour les essais.
    toile.avatar = {
      figer: (instant, essai, cote, f) => { coteEnvoye = 0; return demander({ type: 'figer', instant, essai, cote, finesse: f }); },
      enMarche: () => demander({ type: 'compte' }),
      etat: async () => ({
        ...await demander({ type: 'etat' }), dehors, u, but, q, avant: route.avant,
        cadre: { ...cadre }, pieds: dehors ? { x: cadre.x, y: cadre.y + cadre.cote * (PIEDS - 0.5) } : null,
        bout: (p => ({ x: p.x, y: p.y }))(point(dessine())), haut: haut(),
      }),
    };
  }

  ouvrier.onmessage = ({ data: m }) => {
    // Deux images d'attente : la première image 3D est à l'écran avant que l'image fixe ne s'efface.
    if (m.type === 'pret') requestAnimationFrame(() => requestAnimationFrame(pret));
    else if (m.type === 'abandon') { abandon(m.raison); }
    else if (m.type === 'reponse') { attentes.get(m.id)?.(m.valeur); attentes.delete(m.id); }
  };
  ouvrier.onerror = e => abandon(e.message || 'programme 3D illisible');

  bouton.append(toile);
  const ailleurs = toile.transferControlToOffscreen();
  coteEnvoye = bouton.clientWidth; finesseEnvoyee = Math.min(devicePixelRatio || 1, 2);
  ouvrier.postMessage({ type: 'depart', toile: ailleurs, cote: coteEnvoye, finesse: finesseEnvoyee }, [ailleurs]);
}

if (possible()) quandTranquille(demarrer);
else if (bouton && trace) sentierEntier();
