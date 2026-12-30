document.addEventListener('DOMContentLoaded', () => {

    // --- 1. Les projets : le détail montré au clic. La clé est la valeur de data-projet dans index.html. ---
    const projets = [
                {
                    title: 'Vault Watch',
                    pitch: "Suivi personnel de films et séries (en remplacement de TVShowTime) : progression épisode par épisode, listes personnalisées, notes et « Quoi regarder ce soir ? ». 100% embarqué sur le téléphone, catalogue TMDB, sauvegarde vers le Drive personnel.",
                    stack: ['React', 'Capacitor', 'SQLite embarqué', 'API TMDB'],
                    result: null,
                    role: null,
                    status: 'Sur le Play Store, septembre 2026',
                    enLigne: true,
                    image: 'projects/vault-watch.webp',
                    gallery: ['projects/vault-watch-1.webp', 'projects/vault-watch-2.webp', 'projects/vault-watch-3.webp'],
                    link: null
                },
                {
                    title: 'FlashCard Memory',
                    pitch: "Une application de flashcards avec import direct depuis Google Sheets (ou un fichier Excel local), génération de cartes par thème et statistiques de réussite par carte et par sens.",
                    stack: ['Flutter'],
                    result: null,
                    role: null,
                    status: 'Sur le Play Store, août 2026',
                    enLigne: true,
                    image: 'projects/flashcard-memory.webp',
                    link: null
                },
                {
                    title: 'Vault Read',
                    pitch: "Suivi personnel de lecture, second projet de la même famille que Vault Watch : bibliothèque, progression, cycles et tomes. La bibliothèque reste sur le téléphone ; seuls les titres cherchés partent vers des catalogues (Google Books, Open Library, BnF, plus mon service Vault Books).",
                    stack: ['React', 'Capacitor', 'SQLite embarqué', 'Google Books API', 'Open Library', 'BnF'],
                    result: null,
                    role: null,
                    status: 'En test fermé sur le Play Store depuis septembre 2026, en pause',
                    image: 'projects/vault-read.webp',
                    link: null
                },
                {
                    title: 'Ultimate Frisbee Manager',
                    pitch: "La gestion complète d'un club de sport : exercices, entraînements et matchs. Une dizaine de personnes l'utilisent.",
                    stack: ['Angular 17', 'Node.js / Express', 'PostgreSQL (Supabase) + Prisma', 'Cloudinary', 'Vercel'],
                    result: '~10 utilisateurs actifs réels, en production.',
                    role: 'Spécification fonctionnelle, arbitrages de stack, pilotage du développement piloté à 100% par IA, validation à chaque étape.',
                    status: 'En ligne',
                    image: 'projects/ultimate-frisbee-manager.webp',
                    link: { url: 'https://ultimate-frisbee-manager.vercel.app', label: 'Voir l’application' }
                },
                {
                    title: 'ClipFactory Empire',
                    pitch: "Un jeu de gestion : on part d'une machine et on bâtit un empire du trombone.",
                    stack: ['Flutter', 'Firebase'],
                    result: null,
                    role: null,
                    status: 'Sur le Play Store, avril 2025',
                    enLigne: true,
                    gallery: ['paper-clip-1.webp', 'paper-clip-2.webp', 'paper-clip-3.webp'],
                    link: { url: 'https://play.google.com/store/apps/details?id=com.kinder2149.paperclip2', label: 'Voir sur le Play Store' }
                },
                {
                    title: 'Escape room',
                    pitch: "Un jeu d’évasion en vue première personne : dans un manoir, remonter une chaîne d’objets jusqu’à la porte rouge, en évitant deux rôdeurs.",
                    stack: ['Godot 4'],
                    result: null,
                    role: null,
                    status: 'En pause',
                    image: 'projects/escape-room.webp',
                    link: null
                },
                {
                    title: 'Pixelium',
                    pitch: "Une application Android qui réunit des jeux classiques : solitaire, démineur, FreeCell, Spider, dame de pique. Elle fonctionne sans connexion.",
                    status: 'En test fermé sur le Play Store depuis décembre 2026',
                    image: 'projects/pixelium.webp'
                },
                {
                    title: 'Mello',
                    pitch: "Un jeu de lettres sur Android, dans un univers de bord de mer. Pas de publicité, juste le plaisir des mots.",
                    status: 'Arrive bientôt',
                    image: 'projects/mello.webp'
                },
                {
                    title: 'OPPI',
                    pitch: "Site e-commerce livré pour une entreprise cliente, via une mission encadrée par une agence intermédiaire.",
                    stack: ['Shopify'],
                    result: null,
                    role: null,
                    status: 'En ligne',
                    image: 'projects/oppi.webp',
                    link: { url: 'https://oppitoys.com', label: 'Voir la boutique' }
                },
                {
                    title: 'Subteal',
                    pitch: "Site e-commerce livré pour une entreprise cliente, via une mission encadrée par une agence intermédiaire.",
                    stack: ['Shopify'],
                    result: null,
                    role: null,
                    image: 'projects/subteal.webp',
                    link: { url: 'https://subteal.fr/', label: 'Voir la boutique' }
                },
                {
                    title: 'Pointe de Rêve',
                    pitch: "Site vitrine de démonstration avec espace de gestion protégé pour le gérant.",
                    stack: ['HTML / CSS / JS'],
                    result: null,
                    role: null,
                    image: 'projects/restaurant-pointe-de-reve.webp',
                    link: null
                },
                {
                    title: 'Le Tourbillon de la Vigne',
                    pitch: "Site vitrine de démonstration pour un restaurant, conçu comme outil de prospection commerciale.",
                    stack: ['HTML / CSS / JS'],
                    result: null,
                    role: null,
                    image: 'projects/tourbillon-de-la-vigne.webp',
                    link: { url: 'https://atelier-connecte.github.io/tourbillion_de_la_vigne/', label: 'Voir le site' }
                },
                {
                    title: 'Hermès',
                    pitch: "Mon équipe d'agents spécialistes, qui tourne sur mon propre serveur.",
                    stack: ['Hermes Agent', 'Telegram', 'Serveur personnel'],
                    result: null,
                    role: null,
                    image: 'projects/hermes.webp',
                    link: null
                },
                {
                    title: 'Vie en jeu',
                    image: 'projects/vie-en-jeu.webp',
                    pitch: 'La vie réelle transformée en jeu, avec de l’XP.',
                    status: 'En pause'
                },
                {
                    title: 'Le Comptoir',
                    image: 'projects/le-comptoir.webp',
                    pitch: 'Une caisse pour les buvettes d’association.',
                    status: 'En test fermé depuis octobre 2026, en pause'
                },
                {
                    title: 'Moneta',
                    pitch: "Une application Android de comptes personnels en saisie manuelle, qui fonctionne hors ligne. Aucune connexion à la banque.",
                    status: 'En pause',
                    image: 'projects/moneta.webp'
                },
                {
                    title: 'Nickel',
                    pitch: "Une application pour se répartir le ménage entre les habitants de la maison.",
                    status: 'En test fermé sur le Play Store depuis octobre 2026',
                    image: 'projects/nickel.webp'
                },
                {
                    title: 'Le personnage 3D',
                    pitch: "Mon personnage, en 3D : il salue, marche le long du sentier et suit la souris du regard.",
                    status: 'En ligne depuis décembre 2026',
                    image: 'avatar-repos.webp'
                },
                {
                    title: 'Jarvis',
                    pitch: "Une application sur mon PC en janvier 2026, un outil pour préparer mes missions en août, puis un chat accessible depuis mon téléphone, en août aussi. Aucune version n'est restée ; Hermès a pris la suite.",
                    status: 'Archivé'
                },
                {
                    title: 'Pilotage',
                    image: 'projects/pilotage.webp',
                    pitch: 'Un de mes outils de travail.'
                }
    ];
    const parNom = Object.fromEntries(projets.map(p => [p.title, p]));

    // --- 2. Chaque bloc marqué data-projet ouvre le détail ; son titre devient un bouton (clavier). ---
    document.querySelectorAll('[data-projet]').forEach(bloc => {
        const item = parNom[bloc.dataset.projet];
        const titre = bloc.querySelector('h3');
        if (titre) titre.innerHTML = `<button type="button" class="projet-ouvrir">${titre.textContent}</button>`;
        bloc.addEventListener('click', e => {
            if (e.target.closest('a')) return;
            // Au retour, le curseur revient au titre du projet dans la halte touchée (un projet peut être dans deux).
            openModal(item, bloc.closest('.etape').querySelector(`[data-projet="${item.title}"] .projet-ouvrir`));
        });
    });

    // --- Fenêtres au clavier : le curseur entre, reste, puis revient d'où il vient. ---
    const fond = document.querySelectorAll('.page, .arrivee');
    let fenetre = null, origine = null;
    function entrer(boite, depuis) {
        fenetre = boite;
        origine = depuis;
        fond.forEach(el => el.inert = true);
        boite.querySelector('.close-button').focus({ preventScroll: true });
    }
    function sortir() {
        if (!fenetre) return;
        fenetre = null;
        fond.forEach(el => el.inert = false);
        origine.focus({ preventScroll: true });
    }

    // --- 3. Modal de détail ---
    const modalOverlay = document.getElementById('project-modal-overlay');
    const modal = document.getElementById('project-modal');
    const modalContent = document.getElementById('modal-content');
    const closeModalButton = document.getElementById('close-modal');

    function openModal(item, depuis) {
        const stack = item.stack
            ? `<p class="modal-stack"><strong>Technologies :</strong> ${item.stack.join(', ')}</p>`
            : '';

        const metaLines = [];
        if (item.result) metaLines.push(`<p class="modal-meta-line"><strong>Résultat :</strong> ${item.result}</p>`);
        if (item.role) metaLines.push(`<p class="modal-meta-line"><strong>Mon rôle :</strong> ${item.role}</p>`);
        if (item.status) metaLines.push(`<p class="modal-meta-line"><strong>Statut :</strong> ${item.status}</p>`);

        const gallery = item.gallery
            ? `<div class="modal-gallery">${item.gallery.map(img => `<img src="assets/${img}" alt="${item.title}" loading="lazy">`).join('')}</div>`
            : (item.image ? `<div class="modal-gallery"><img src="assets/${item.image}" alt="${item.title}" loading="lazy"></div>` : '');

        const linkHtml = item.link
            ? `<a href="${item.link.url}" target="_blank" rel="noopener noreferrer" class="modal-link">${item.link.label}</a>`
            : '';

        modalContent.innerHTML = `
            <h2 class="modal-title" id="modal-title">${item.title}</h2>
            ${stack}
            <p class="modal-description">${item.pitch}</p>
            ${gallery}
            <div class="modal-meta">${metaLines.join('')}</div>
            ${linkHtml}
        `;

        modalOverlay.classList.add('visible');
        modal.classList.add('show');
        modal.scrollTop = 0;
        entrer(modal, depuis);
    }

    function closeModal() {
        modalOverlay.classList.remove('visible');
        modal.classList.remove('show');
        sortir();
    }

    closeModalButton.addEventListener('click', closeModal);
    modalOverlay.addEventListener('click', closeModal);

    // --- 4. Fiche de profil ---
    const profilePic = document.querySelector('.perso');
    const profileOverlay = document.getElementById('profile-overlay');
    const profileCard = document.getElementById('profile-card');
    const closeProfileButton = document.getElementById('close-profile-card');

    function openProfileCard() {
        profileOverlay.classList.add('visible');
        profileCard.classList.add('show');
        entrer(profileCard, profilePic);
    }

    function closeProfileCard() {
        profileOverlay.classList.remove('visible');
        profileCard.classList.remove('show');
        sortir();
    }

    profilePic.addEventListener('click', (e) => {
        e.preventDefault();
        openProfileCard();
    });

    closeProfileButton.addEventListener('click', closeProfileCard);
    profileOverlay.addEventListener('click', closeProfileCard);

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Tab' && fenetre) { // Tab tourne en rond dans la fenêtre
            const cibles = [...fenetre.querySelectorAll('button, a[href]')];
            const i = cibles.indexOf(document.activeElement), pas = e.shiftKey ? -1 : 1;
            e.preventDefault();
            cibles[i < 0 ? 0 : (i + pas + cibles.length) % cibles.length].focus();
        }
        if (e.key === 'Escape') {
            if (modal.classList.contains('show')) closeModal();
            if (profileOverlay.classList.contains('visible')) closeProfileCard();
        }
    });
});

// ===== Le carnet : paysages et sentier =====
// Paysages : un par halte (couleur, relief dessiné à la jonction, couleur du sentier).
const D='#1f2638', L='#fff6e8';
const HALTES=[
 //  fond      relief lointain  texte  titre     sentier
 ['#f8d5ac','#f8d5ac',D,'#8a2a14','#8a2a14','plat'],     // petit matin
 ['#a8321f','#e0714a',L,'#ffd978','#ffd978','crete'],    // braise du Graoully
 ['#8fcde3','#c4e6ef',D,'#0b4560','#0b4560','eau'],      // lac
 ['#f2a7b8','#f8cdd6',D,'#5c1030','#5c1030','blocs'],    // salle de jeux
 ['#b3d36b','#d6e8a4',D,'#24501a','#24501a','collines'], // prairie
 ['#46286a','#ee8434',L,'#ffb35c','#ffb35c','camp'],     // veillée
 ['#e2906a','#f0b794','#2a1208','#4f1705','#4f1705','mesa'], // terre cuite
 ['#1b2440','#3d4d78',L,'#ffd978','#cfd9f5','sapins'],   // nuit
 ['#33446b','#1b2440',L,'#ffd978','#cfd9f5','collines'], // fin de nuit
 ['#cbb6e6','#f5c9c0',D,'#3a2168','#3a2168','eau'],      // aube
 ['#f3d288','#f9e5b4',D,'#7a3a0c','#7a3a0c','collines'], // sable des débuts
 ['#f69a4a','#ffc46b','#2a1710','#2a1710','#2a1710','soleil'] // lever de soleil
];
function relief(type,W,H,c,loin){
  const n=Math.max(4,Math.round(W/170)), p=W/n;
  const vague=(y,a,dec)=>{let d=`M0 ${H}V${y}`;for(let i=-1;i<=n;i++){const x=i*p+dec;d+=`Q${x+p/4} ${y-a} ${x+p/2} ${y}T${x+p} ${y}`}return d+`V${H}Z`};
  const sapin=(x,h,col)=>`<path fill="${col}" d="M${x} ${H-h}l${h*.2} ${h*.34}h${-h*.08}l${h*.22} ${h*.34}h${-h*.1}l${h*.24} ${h*.32}h${-h*.96}l${h*.24} ${-h*.32}h${-h*.1}l${h*.22} ${-h*.34}h${-h*.08}z"/>`;
  const path=(d,col)=>`<path fill="${col}" d="${d}"/>`;
  let s='';
  if(type==='crete'){ // échine de dragon
    const dents=(y,h,dec,col)=>{let d=`M0 ${H}V${y}`;for(let i=-1;i<=n*2;i++){const x=i*p/2+dec;d+=`L${x+p*.1} ${y}Q${x+p*.35} ${y-h*.3} ${x+p*.45} ${y-h}Q${x+p*.42} ${y-h*.2} ${x+p*.5} ${y}`}return path(d+`L${W+p} ${y}V${H}Z`,col)};
    s=dents(H*.66,H*.5,p/4,loin)+dents(H*.82,H*.34,0,c);
  } else if(type==='eau'){ s=path(vague(H*.42,16,p/3),loin)+path(vague(H*.66,14,0),'#ffffff66')+path(vague(H*.78,12,p/2),c);
  } else if(type==='collines'){ s=path(vague(H*.55,H*.5,p/2),loin)+path(vague(H*.8,H*.34,0),c);
    for(let i=0;i<n;i+=2) s+=sapin(i*p+p*.3,H*.42,c);
  } else if(type==='camp'){ s=path(vague(H*.66,H*.4,p/3),loin)+path(vague(H*.86,H*.18,0),c);
    for(let i=0;i<n;i++){const x=i*p+p*.45;
      s+= i%2? sapin(x,H*.62,c) : `<path fill="${c}" d="M${x-46} ${H*.9}L${x} ${H*.26}L${x+46} ${H*.9}Z"/><path fill="#ffd978" d="M${x-13} ${H*.9}L${x} ${H*.52}L${x+13} ${H*.9}Z"/>`}
  } else if(type==='mesa'){ let d=`M0 ${H}V${H*.7}`;for(let i=0;i<n;i++){const x=i*p,y=H*(i%2?.2:.42);d+=`L${x+p*.15} ${H*.7}L${x+p*.3} ${y}H${x+p*.68}L${x+p*.85} ${H*.7}`}
    s=path(d+`H${W}V${H}Z`,loin)+path(vague(H*.82,H*.22,0),c);
  } else if(type==='sapins'){ for(let x=10,i=0;x<W;x+=44,i++) s+=sapin(x+12,H*(.5+.3*((i*7)%5)/5),loin);
    for(let x=-10,i=0;x<W;x+=58,i++) s+=sapin(x,H*(.38+.34*((i*3)%4)/4),c);
    s+=path(`M0 ${H}V${H*.86}H${W}V${H}Z`,c);
  } else if(type==='blocs'){ // gros pixels empilés
    const q=Math.round(H*.18), marches=(haut,dec,col)=>{let d=`M0 ${H}`;for(let x=0,i=dec;x<W;x+=q*2,i++) d+=`V${H-q*haut[i%haut.length]}H${x+q*2}`;return path(d+`V${H}Z`,col)};
    s=marches([3,4,5,4,2,3],0,loin)+marches([1,2,1,3,2,1,1],2,c);
  } else if(type==='soleil'){ const x=W*.72;
    s=`<circle cx="${x}" cy="${H*.72}" r="${H*.62}" fill="#ffd45c"/>`+path(`M0 ${H}V${H*.8}L${W*.18} ${H*.3}L${W*.34} ${H*.72}L${W*.5} ${H*.45}L${W*.68} ${H*.82}L${W*.86} ${H*.5}L${W} ${H*.76}V${H}Z`,'#d9642f')+path(vague(H*.88,H*.16,0),c);
  }
  return s;
}
function etoiles(W,h,haut){let s='';for(let i=0;i<Math.round(W*h/14000);i++){const x=(i*397)%W,y=haut+(i*211)%h,r=1+(i%3)*.7;s+=`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff6e8" opacity="${.35+(i%4)*.15}"/>`}return s}
function courbes(W,y0,h,col){let s='';for(let k=0,y=y0+170;y<y0+h-80;y+=330,k++){const x=k%2?W*.9:W*.08;for(let r=1;r<5;r++)s+=`<ellipse cx="${x}" cy="${y}" rx="${r*62}" ry="${r*38}" transform="rotate(${k%2?18:-22} ${x} ${y})" fill="none" stroke="${col}" stroke-opacity=".13" stroke-width="2"/>`}return s}
let zones=[];
function paysage(){
  document.querySelectorAll('.fond').forEach(f=>f.remove());
  const W=document.documentElement.clientWidth, H=W<=760?80:140;
  zones=[...document.querySelectorAll('.couverture,.etape,.arrivee')].map((el,i)=>{
    const [c,loin,txt,titre,sentier,type]=HALTES[i];
    el.style.setProperty('--encre',txt); el.style.setProperty('--titre',titre);
    el.style.setProperty('--stylo',titre); el.style.setProperty('--crayon',txt);
    el.style.position='relative';
    const r=el.getBoundingClientRect(), haut=i?H:0, h=Math.ceil(r.height)+haut+1;
    const f=document.createElement('div'); f.className='fond';
    f.style.cssText=`left:${-r.left}px;top:${-haut}px;width:${W}px;height:${h}px`;
    f.innerHTML=`<svg width="${W}" height="${h}">${i?relief(type,W,H,c,loin):''}<rect y="${haut?H-1:0}" width="${W}" height="${h}" fill="${c}"/>${courbes(W,haut,h-haut,txt)}${type==='sapins'||i===8?etoiles(W,h-H-60,H+20):''}</svg>`;
    el.prepend(f);
    return {haut:r.top+scrollY-haut/2,col:sentier};
  });
}
// Le tracé : descend dans la marge de chaque étape, puis traverse entre deux étapes.
function tracer(){
  paysage();
  const svg=document.getElementById('trace'), tel=innerWidth<=760;
  svg.setAttribute('width',document.documentElement.clientWidth);
  svg.setAttribute('height',0);
  const pts=[...document.querySelectorAll('.balise')].map(b=>{const r=b.getBoundingClientRect();
    return {x:r.left+r.width/2,y:r.top+scrollY+r.height/2,fin:b.parentElement.getBoundingClientRect().bottom+scrollY-70}});
  const moi=document.querySelector('.ici').getBoundingClientRect();
  let d=tel?`M${pts[0].x} ${pts[0].y}`:`M${moi.left} ${moi.bottom+scrollY}`;
  if(!tel) d+=`C${moi.left} ${pts[0].y-20},${pts[0].x} ${pts[0].y-200},${pts[0].x} ${pts[0].y}`;
  pts.forEach((p,i)=>{
    const s=tel?7:22, fin=Math.max(p.fin,p.y+80), h=(fin-p.y)/3;
    d+=`C${p.x-s} ${p.y+h},${p.x+s} ${p.y+2*h},${p.x} ${fin}`;
    const n=pts[i+1];
    if(n) d+=`C${p.x} ${fin+130},${n.x} ${n.y-130},${n.x} ${n.y}`;
  });
  const bas=document.querySelector('.arrivee').offsetTop;
  // Où ses pieds s'arrêtent à chaque halte : sous la balise, pour qu'elle ne cache pas sa tête.
  arrets=[...document.querySelectorAll('.balise')].map(b=>b.getBoundingClientRect().bottom+scrollY+(tel?84:140)+8);
  terme=pts[pts.length-1].fin;
  svg.setAttribute('height',bas);
  svg.querySelector('#sentier').setAttribute('d',d);
  const g=svg.querySelector('#teintes'); g.setAttribute('y2',bas);
  g.innerHTML=zones.map((z,i)=>{const a=Math.max(0,z.haut)/bas,b=(zones[i+1]?zones[i+1].haut:bas)/bas;
    return `<stop offset="${a}" stop-color="${z.col}"/><stop offset="${Math.min(1,b)}" stop-color="${z.col}"/>`}).join('');
  svg.querySelector('#rev').setAttribute('d',d);
  avancer();
}
const calme=matchMedia('(prefers-reduced-motion: reduce)');
// Le palier : à chaque halte le bout du sentier attend pendant qu'on défile (on lit la bulle), puis il rattrape.
// Une seule courbe sans trou, lue dans les deux sens. La durée se resserre si la halte suivante est proche.
let arrets=[], terme=0;
function retenu(cible){
  for(let i=arrets.length-1;i>=0;i--){
    const a=arrets[i]; if(cible<=a) continue;
    const place=Math.min(.8*innerHeight,(arrets[i+1]??terme)-a), pause=place*.45/.8;
    if(cible>=a+place) return cible;
    return cible<=a+pause ? a : a+(cible-a-pause)*place/(place-pause);
  }
  return cible;
}
function avancer(){
  const r=document.getElementById('rev');
  if(!r.getAttribute('d')) return; // défilement avant le premier tracé
  const L=r.getTotalLength(), cible=scrollY+innerHeight*.8;
  let a=0,b=L;
  const bout=retenu(cible);
  for(let i=0;i<20;i++){const m=(a+b)/2; r.getPointAtLength(m).y<bout?a=m:b=m}
  r.style.strokeDasharray=L;
  r.style.strokeDashoffset=calme.matches||document.documentElement.dataset.sentier?0:L-a;
  raconter(cible);
  dispatchEvent(new Event('sentier'));
}
// Les bulles : chacune s'ouvre quand le bout du sentier (ses pieds) arrive à sa halte, et reste ouverte.
// Sans compagnon (sentier entier), toutes sont ouvertes. Celle de l'accueil n'est jamais masquée.
function raconter(cible){
  const haut=innerWidth<=760?84:140, tout=document.documentElement.dataset.sentier;
  document.querySelectorAll('.etape .bulle,.arrivee .bulle').forEach(b=>{
    const halte=b.closest('.etape');
    const y=halte ? halte.querySelector('.balise').getBoundingClientRect().bottom+haut
                  : b.closest('.arrivee').getBoundingClientRect().top-70; // le bout du sentier, avant l'arrivée
    if(tout||cible>=y+scrollY) b.classList.add('ouverte');
  });
  document.documentElement.classList.add('anime'); // après : une bulle déjà atteinte ne clignote pas
}
// Retracé dès que la page change de taille (polices, images, fenêtre).
let prevu=0;
const retracer=()=>{cancelAnimationFrame(prevu);prevu=requestAnimationFrame(tracer)};
new ResizeObserver(retracer).observe(document.querySelector('.page'));
addEventListener('resize',retracer);
calme.addEventListener('change',avancer);
addEventListener('scroll',avancer,{passive:true});
