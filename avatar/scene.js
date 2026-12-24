// Tout ce fichier tourne à part de la page (« web worker ») : la page reste réactive pendant le chargement.
// Rendu anime de l'avatar : couleurs franches de la texture, ombre nette en deux tons, trait noir d'épaisseur régulière.
// Les tons et seuils reprennent ceux du rendu Blender (etape3_nettoyage/scripts/anime.py).
import * as THREE from './three.module.js';
import { GLTFLoader } from './GLTFLoader.js';

const ICI = new URL('.', import.meta.url);

// Cadrage : angle autour du personnage (degrés), hauteur visée et hauteur visible (mètres), décalage latéral.
// Au repos le sac se voit ; pour saluer, le personnage se tourne vers le visiteur (sinon la main cache le visage).
const CADRE = { angle: -42, salut: 18, centre: 1.47, centreSalut: 1.47, hauteur: 0.84, hauteurSalut: 0.84, x: -0.02, xSalut: -0.06 };
// Sur la route : caméra légèrement plongeante, personnage en pied (toile de 2,3 m, centrée à 1,08 m).
const ROUTE = { angle: 0, centre: 1.08, hauteur: 2.3, x: 0, plongee: 13 };
// Le regard : part de chaque os, et limites (degrés).
const OS = [['mixamorigSpine2', 0.15], ['mixamorigNeck', 0.3], ['mixamorigHead', 0.55]];
const LACET = 70, HAUT = 28, BAS = 15;
const TRAIT = 1.15;              // épaisseur du trait en points d'écran, pour une photo de 360 points de large
const LUMIERE = new THREE.Vector3(-0.45, 0.62, 0.64).normalize();      // fixe par rapport à la caméra
const ton = (r, v, b) => new THREE.Color().setRGB(r / 255, v / 255, b / 255, THREE.SRGBColorSpace);
const MATIERES = {
  corps: { ombre: ton(180, 180, 192), seuil: 0.10, force: 1.0 },
  sac: { ombre: ton(176, 176, 186), seuil: -0.05, force: 1.3 },
};

const SOMMET = /* glsl */`
  #include <common>
  #include <skinning_pars_vertex>
  varying vec2 vUv;
  varying vec3 vN;
  #ifdef TRAIT
    attribute float _trait;
    uniform vec2 taille;
    uniform float epaisseur;
  #endif
  void main() {
    vUv = uv;
    #include <beginnormal_vertex>
    #include <skinbase_vertex>
    #include <skinnormal_vertex>
    #include <begin_vertex>
    #include <skinning_vertex>
    #include <project_vertex>
    vN = normalMatrix * objectNormal;
    #ifdef TRAIT
      vec2 d = (projectionMatrix * vec4(vN, 0.0)).xy * taille;
      float l = length(d);
      if (l > 1e-4) gl_Position.xy += d / l * epaisseur * _trait * 2.0 / taille * gl_Position.w;
      gl_Position.z += 0.0025 * gl_Position.w;     // reste derrière les faces du sac, visibles des deux côtés
    #endif
  }`;

const COULEUR = /* glsl */`
  uniform sampler2D carte, masques;
  uniform vec3 ombre, ombrePeau, lumiere;
  uniform float seuil, force;
  varying vec2 vUv;
  varying vec3 vN;
  void main() {
    vec3 couleur = texture2D(carte, vUv).rgb;
    vec3 m = texture2D(masques, vUv).rgb;           // rouge : ombre déjà peinte ; vert : peau
    float d = dot(normalize(vN), lumiere);
    float bord = fwidth(d);                          // frontière d'ombre nette, sans escalier
    vec3 a = mix(ombre, vec3(1.0), smoothstep(seuil - bord, seuil + bord, d));
    vec3 p = mix(ombrePeau, vec3(1.0), smoothstep(-0.12 - bord, -0.12 + bord, d));
    vec3 f = mix(a, p, m.g);
    f = mix(f, vec3(1.0), m.r * 0.88);              // un pli déjà peint n'est pas foncé deux fois
    gl_FragColor = vec4(couleur * f * force, 1.0);
    #include <colorspace_fragment>
  }`;

const ENCRE = /* glsl */`
  uniform vec3 encre;
  void main() {
    gl_FragColor = vec4(encre, 1.0);
    #include <colorspace_fragment>
  }`;

async function fichier(nom) {
  const reponse = await fetch(new URL(nom, ICI));
  if (!reponse.ok) throw new Error(nom + ' introuvable : ' + reponse.status);
  return reponse;
}

async function texture(nom, couleur) {
  const image = await createImageBitmap(await (await fichier(nom)).blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' });
  const t = new THREE.Texture(image);
  t.flipY = false;
  if (couleur) t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  t.needsUpdate = true;
  return t;
}

// Défait le rangement sans perte fait par outils/preparer.py (le fichier se compresse bien mieux ainsi).
function decoder(glb) {
  const longueur = new DataView(glb).getUint32(12, true);
  const { extras } = JSON.parse(new TextDecoder().decode(new Uint8Array(glb, 20, longueur)));
  for (const [debut, taille, sorte, k] of extras.codage) {
    const octets = new Uint8Array(glb, 28 + longueur + debut, taille);
    if (sorte === 1) {
      for (let i = k; i < taille; i++) octets[i] += octets[i - k];
      continue;
    }
    const n = taille / 2, lu = octets.slice(), v = new Uint16Array(glb, 28 + longueur + debut, n);
    for (let i = 0, neuf = 0; i < n; i++) {
      const c = lu[i] | lu[n + i] << 8;
      if (sorte === 0) { v[i] = neuf - c; if (c === 0) neuf++; }
      else v[i] = (i < k ? 0 : v[i - k]) + ((c >>> 1) ^ -(c & 1));
    }
  }
  return glb;
}

async function modele() {
  let octets = await (await fichier('avatar.glb.gz')).arrayBuffer();
  const tete = new Uint8Array(octets, 0, 2);
  if (tete[0] === 0x1f && tete[1] === 0x8b) {     // certains hébergeurs le décompressent déjà en route
    octets = await new Response(new Response(octets).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  }
  return new GLTFLoader().parseAsync(decoder(octets), '');
}

async function monter({ toile, cote: coteDepart, finesse: finesseDepart }) {
  // Sans carte graphique (rendu logiciel, très lent), on s'arrête avant de télécharger le modèle.
  const gl = toile.getContext('webgl2', { antialias: true, alpha: true, failIfMajorPerformanceCaveat: true });
  if (!gl) return null;
  const info = gl.getExtension('WEBGL_debug_renderer_info');
  if (info && /swiftshader|llvmpipe|software/i.test(gl.getParameter(info.UNMASKED_RENDERER_WEBGL))) return null;
  const rendu = new THREE.WebGLRenderer({ canvas: toile, context: gl });
  const [gltf, ...t] = await Promise.all([modele(), texture('corps.webp', true), texture('sac.webp', true),
    texture('masques_corps.webp'), texture('masques_sac.webp')]);
  const images = { corps: [t[0], t[2]], sac: [t[1], t[3]] };

  const scene = new THREE.Scene();
  scene.add(gltf.scene);
  const taille = { value: new THREE.Vector2() };
  const epaisseur = { value: 1 };
  const maillages = [];
  gltf.scene.traverse(o => { if (o.isSkinnedMesh) maillages.push(o); });
  for (const o of maillages) {
    const nom = o.material.name.startsWith('sac') ? 'sac' : 'corps';
    const r = MATIERES[nom];
    o.material = new THREE.ShaderMaterial({
      vertexShader: SOMMET, fragmentShader: COULEUR, side: THREE.DoubleSide,
      uniforms: {
        carte: { value: images[nom][0] }, masques: { value: images[nom][1] }, lumiere: { value: LUMIERE },
        ombre: { value: r.ombre }, ombrePeau: { value: ton(214, 186, 178) }, seuil: { value: r.seuil }, force: { value: r.force },
      },
    });
    const trait = new THREE.SkinnedMesh(o.geometry, new THREE.ShaderMaterial({
      vertexShader: SOMMET, fragmentShader: ENCRE, side: THREE.BackSide, defines: { TRAIT: '' },
      uniforms: { taille, epaisseur, encre: { value: ton(13, 13, 15) } },
    }));
    trait.bind(o.skeleton, o.bindMatrix);
    trait.frustumCulled = o.frustumCulled = false;
    o.parent.add(trait);
  }

  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 9);
  let cadre = CADRE, tour = 0;                       // tour : 0 au repos, 1 face au salut
  let q = 0;                                         // 0 dans la photo, 1 sur la route
  let rapport = 1;                                   // largeur de la toile / hauteur
  const viser = () => {
    const c = cadre, s = THREE.MathUtils.smoothstep(tour, 0, 1), entre = THREE.MathUtils.lerp;
    const k = THREE.MathUtils.smoothstep(q, 0, 1);
    const a = THREE.MathUtils.degToRad(entre(entre(c.angle, c.salut, s), ROUTE.angle, k));
    const p = THREE.MathUtils.degToRad(ROUTE.plongee * k);
    const droite = new THREE.Vector3(Math.cos(a), 0, -Math.sin(a));
    const cible = new THREE.Vector3(0, entre(entre(c.centre, c.centreSalut, s), ROUTE.centre, k), 0)
      .addScaledVector(droite, entre(entre(c.x, c.xSalut, s), ROUTE.x, k));
    camera.position.set(Math.sin(a) * Math.cos(p), Math.sin(p), Math.cos(a) * Math.cos(p)).multiplyScalar(5).add(cible);
    camera.lookAt(cible);
    const h = entre(entre(c.hauteur, c.hauteurSalut, s), ROUTE.hauteur, k);
    camera.bottom = -h / 2;
    camera.top = h / 2;
    camera.right = h / 2 * rapport;
    camera.left = -camera.right;
    camera.updateProjectionMatrix();
    return a;
  };
  viser();

  let largeur = coteDepart, finesseCourante = finesseDepart;
  const dessiner = () => {
    // Trait selon la taille du personnage à l'écran (1 = dans la photo de 360) ; en pied et petit, il s'affine vite,
    // sinon il noircit la silhouette.
    const k = Math.sqrt(largeur / (camera.top - camera.bottom) / (360 / 0.84));
    epaisseur.value = TRAIT * finesseCourante * (k >= 0.75 ? k : k * k / 0.75);
    rendu.render(scene, camera);
  };
  const dimensionner = (cote = largeur, finesse = finesseCourante, large = cote) => {
    if (!cote) return;
    largeur = cote;
    finesseCourante = finesse;
    rendu.setPixelRatio(finesse);
    rapport = large / cote;
    rendu.setSize(large, cote, false);
    rendu.getDrawingBufferSize(taille.value);
    viser();
    dessiner();
  };

  // Tous les mouvements tournent en même temps : on dose leur poids et on choisit leur instant.
  const melangeur = new THREE.AnimationMixer(gltf.scene);
  const clips = {};
  for (const nom of ['repos', 'salut', 'marche', 'victoire']) {
    const c = THREE.AnimationClip.findByName(gltf.animations, nom);
    const action = melangeur.clipAction(c);
    action.timeScale = 0;
    action.play();
    clips[nom] = { action, duree: c.duration };
  }
  const poser = (nom, poids, instant) => {
    clips[nom].action.setEffectiveWeight(poids);
    clips[nom].action.time = instant % clips[nom].duree;
  };

  // Le regard s'ajoute par-dessus le mouvement : on rend d'abord aux os leur position d'avant.
  const os = OS.map(([nom, part]) => ({ o: gltf.scene.getObjectByName(nom), part, avant: new THREE.Quaternion() }));
  const tete = os[2].o;
  gltf.scene.updateMatrixWorld(true);
  const devant = new THREE.Vector3(0, 0, 1).applyQuaternion(tete.getWorldQuaternion(new THREE.Quaternion()).invert());
  const Y = new THREE.Vector3(0, 1, 0), axe = new THREE.Vector3();
  const parent = new THREE.Quaternion(), tourne = new THREE.Quaternion(), leve = new THREE.Quaternion();
  let regardLacet = 0, regardHaut = 0, applique = false;
  const rendre = () => { if (applique) for (const b of os) b.o.quaternion.copy(b.avant); applique = false; };
  function orienter(corps) {
    let deja = corps;                                  // direction atteinte par les os d'en dessous
    for (const b of os) {
      b.avant.copy(b.o.quaternion);
      b.o.parent.updateWorldMatrix(true, false);
      b.o.parent.getWorldQuaternion(parent);
      const lacet = regardLacet * b.part;
      axe.set(Math.cos(deja), 0, -Math.sin(deja));
      deja += lacet;
      tourne.setFromAxisAngle(axe, -regardHaut * b.part).premultiply(leve.setFromAxisAngle(Y, lacet));
      b.o.quaternion.premultiply(parent).premultiply(tourne).premultiply(parent.invert());
    }
    applique = true;
  }

  // Ce que la page demande.
  const vie = { cap: 0, chemin: 0, cycle: 100, fetes: 0, regard: null };
  const rad = THREE.MathUtils.degToRad, deg = THREE.MathUtils.radToDeg;
  const ecartAngle = (a, b) => Math.atan2(Math.sin(a - b), Math.cos(a - b));
  const vers = (v, but, pas) => v + THREE.MathUtils.clamp(but - v, -pas, pas);

  // Salut à l'arrivée : repos, le bras monte, salut, le bras redescend, repos.
  const DEPART = 0.5, MONTEE = 0.75, TENUE = 1.55, DESCENTE = 0.9;
  let temps = 0, phase = 0, marche = 0, immobile = 1, cheminVu = 0, corps = 0, face = null, derriere = 0;
  let fete = -1, fetes = 0, feteFaite = 0, attendue = false, saluFini = false, mouvement = 'repos';
  function avancer(dt) {
    temps += dt;
    // marche : liée à la distance parcourue (deux pas par cycle), sans jamais s'emballer
    const d = vie.chemin - cheminVu;
    cheminVu = vie.chemin;
    immobile = d > 0.05 ? 0 : immobile + dt;
    const enRoute = immobile < 0.16;
    phase += Math.min(d / vie.cycle, 1.7 * dt / clips.marche.duree);
    marche = vers(marche, enRoute ? 1 : 0, dt / 0.18);

    if (q > 0.02 || enRoute) saluFini = true;
    const t = temps - DEPART;
    let salut = saluFini ? 0 : THREE.MathUtils.clamp(Math.min(t / MONTEE, (MONTEE + TENUE + DESCENTE - t) / DESCENTE), 0, 1);

    if (vie.fetes !== feteFaite) { feteFaite = vie.fetes; attendue = true; }
    if (attendue && !enRoute) { attendue = false; fete = 0; fetes++; }   // une fois les pieds posés
    let victoire = 0;
    if (fete >= 0) {
      fete += dt;
      const duree = clips.victoire.duree;
      if (enRoute || fete >= duree) fete = -1;
      else victoire = THREE.MathUtils.clamp(Math.min(fete / 0.25, (duree - fete) / 0.3), 0, 1);
    }
    const m = marche * (1 - salut - victoire);
    poser('repos', Math.max(0, 1 - m - salut - victoire), temps);
    poser('salut', salut, Math.max(0, t));
    poser('marche', m, phase * clips.marche.duree);
    poser('victoire', victoire, Math.max(0, fete));
    mouvement = victoire > 0.5 ? 'victoire' : salut > 0.5 ? 'salut' : m > 0.5 ? 'marche' : 'repos';
    tour = salut;
    const camAngle = viser();

    // corps : il suit la route ; à l'arrêt, si la souris passe derrière lui, il se retourne (avec une marge)
    const r = vie.regard;
    const visee = r ? camAngle + Math.atan2(r.dx, r.prof) : null;
    if (enRoute || q < 1) { face = null; derriere = 0; }
    else if (r) {
      derriere = Math.abs(ecartAngle(visee, face ?? vie.cap)) > rad(100) ? derriere + dt : 0;
      if (derriere > 0.3) { face = THREE.MathUtils.clamp(visee, -rad(65), rad(65)); derriere = 0; }
    }
    corps += ecartAngle(fete >= 0 ? 0 : face ?? vie.cap, corps) * (1 - Math.exp(-dt / 0.13));
    gltf.scene.rotation.y = corps;

    // tête : vers la souris, en douceur ; sinon le regard naturel du mouvement
    const libre = (1 - salut) * (1 - victoire);
    const lacet = r ? THREE.MathUtils.clamp(ecartAngle(visee, corps), -rad(LACET), rad(LACET)) * libre : 0;
    const haut = r ? THREE.MathUtils.clamp(Math.atan2(-r.dy, Math.hypot(r.dx, r.prof)), -rad(BAS), rad(HAUT)) * libre : 0;
    const doux = 1 - Math.exp(-dt / 0.2);
    regardLacet += (lacet - regardLacet) * doux;
    regardHaut += (haut - regardHaut) * doux;

    rendre();
    melangeur.update(dt);
    orienter(corps);
  }

  function etat() {
    gltf.scene.updateMatrixWorld(true);
    const v = devant.clone().applyQuaternion(tete.getWorldQuaternion(new THREE.Quaternion()));
    return {
      mouvement, marche, fetes, images: rendu.info.render.frame, phase,
      tours: corps / (2 * Math.PI),
      corps: deg(Math.atan2(Math.sin(corps), Math.cos(corps))), cap: deg(vie.cap), teteLacet: deg(ecartAngle(Math.atan2(v.x, v.z), corps)),
      teteHaut: deg(Math.asin(v.y / v.length())), regardLacet: deg(regardLacet), regardHaut: deg(regardHaut),
    };
  }

  const horloge = new THREE.Timer();
  let demande = 0, reste = 0, telephone = false;
  function image(ms) {
    demande = requestAnimationFrame(image);
    horloge.update(ms);
    reste += Math.min(horloge.getDelta(), 0.1);
    if (telephone && reste < 1 / 32) return;          // 30 images par seconde sur téléphone
    avancer(reste);
    reste = 0;
    dessiner();
  }
  const arreter = () => { cancelAnimationFrame(demande); demande = 0; };
  toile.addEventListener('webglcontextlost', () => { arreter(); postMessage({ type: 'abandon', raison: 'carte graphique perdue' }); });
  poser('repos', 1, 0); poser('salut', 0, 0); poser('marche', 0, 0); poser('victoire', 0, 0);
  melangeur.update(0);

  // Matières et images préparées à l'avance, avant le premier affichage.
  for (const image of t) rendu.initTexture(image);
  await rendu.compileAsync(scene, camera);
  dimensionner();

  return {
    taille: m => { if (m.cote !== largeur || m.finesse !== finesseCourante) dimensionner(m.cote, m.finesse, m.large); },
    vie(m) {
      q = m.q;
      vie.cap = m.cap; vie.chemin = m.chemin; vie.cycle = m.cycle; vie.fetes = m.fetes; vie.regard = m.regard;
    },
    etat,
    marche(m) {
      telephone = m.telephone;
      if (!m.oui) return arreter();
      if (demande) return;
      horloge.reset();
      demande = requestAnimationFrame(image);
    },
    compte: () => rendu.info.render.frame,
    // Pour les essais : figer un instant donné (et en donner l'image), ou refaire l'image fixe.
    async figer({ instant, essai, cote, finesse }) {
      arreter();
      rendre();
      temps = 0; phase = 0; marche = 0; corps = 0; tour = 0; q = 0; saluFini = false; fete = -1; attendue = false;
      regardLacet = regardHaut = 0; face = null; vie.regard = null; vie.cap = 0;
      gltf.scene.rotation.y = 0;
      cadre = { ...CADRE, ...essai };
      if (cadre.mvt) {                               // un mouvement donné, à un instant donné
        for (const nom in clips) poser(nom, nom === cadre.mvt ? 1 : 0, instant);
        melangeur.update(0);
      } else {                                       // le déroulé de l'arrivée
        for (const nom in clips) poser(nom, nom === 'repos' ? 1 : 0, 0);
        for (let t = 0; t < instant - 1e-9; t += 1 / 60) avancer(Math.min(1 / 60, instant - t));
        melangeur.update(0);
      }
      viser();
      dimensionner(cote || largeur, finesse || finesseCourante);
      const blob = await toile.convertToBlob({ type: 'image/webp', quality: 0.86 });
      return new FileReaderSync().readAsDataURL(blob);
    },
  };
}

let avatar = null;
onmessage = async ({ data: m }) => {
  try {
    if (m.type === 'depart') {
      avatar = await monter(m);
      postMessage({ type: avatar ? 'pret' : 'abandon' });
    } else if (avatar) {
      const valeur = await avatar[m.type](m);
      if (m.id) postMessage({ type: 'reponse', id: m.id, valeur });
    }
  } catch (erreur) {
    postMessage({ type: 'abandon', raison: String(erreur?.message || erreur) });
  }
};
