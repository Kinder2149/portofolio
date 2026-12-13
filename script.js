document.addEventListener('DOMContentLoaded', () => {

    // --- 1. Base de données des projets, groupée par catégorie ---
    // Pour ajouter un projet : copier un bloc { ... } et le coller dans le bon tableau `items`.
    // Le premier projet de chaque tableau est affiché en grand, les autres en liste.
    const categories = {
        ia: {
            items: [
                {
                    title: 'Librechat_Jarvis',
                    pitch: "Une équipe de 5 agents IA orchestrés (Brain, Planificateur, Rédacteur, Testeur, Vérificateur), conçue et pilotée pour transformer une demande floue en mission exécutable — avec un modèle, un rôle et des outils adaptés à chaque agent.",
                    stack: ['LibreChat (Node.js)', 'OpenRouter', 'MongoDB', 'MCP (filesystem + Notion)', 'Docker'],
                    result: '-63% de coût sur une mission comparable, -62% sur l’élagage de contexte (mesuré en production).',
                    role: 'Architecture de l’équipe d’agents, arbitrages de sécurité et de coût, pilotage de l’optimisation.',
                    image: 'projects/librechat-jarvis.png',
                    link: { url: 'https://github.com/Kinder2149/librechat-jarvis', label: 'Voir le repo' }
                },
                {
                    title: 'Big Bertha',
                    pitch: "Un orchestrateur à deux phases (routing puis synthèse) avec base de connaissance vectorielle (RAG), conçu comme produit réutilisable pour des entreprises.",
                    stack: ['FastAPI (Python)', 'ChromaDB', 'OpenRouter'],
                    result: 'Testé en charge sur 14 jours simulés : 0 échec de job, 0 fallback de routing.',
                    role: 'Conception de l’orchestrateur, des prompts système, du routing par coût/performance.',
                    image: 'projects/big-bertha.png',
                    link: null
                },
                {
                    title: 'Brain',
                    pitch: "Un orchestrateur de cadrage à 4 agents qui transforme une idée floue en prompt exécutable pour Claude Code — utilisé quotidiennement dans mon propre travail.",
                    stack: ['Python', 'SQLite'],
                    result: '32 missions réelles traitées en v1.',
                    role: 'Définition de la méthode, choix d’architecture.',
                    image: 'projects/brain.png',
                    link: { url: 'https://github.com/Kinder2149/Brain', label: 'Voir le repo' }
                }
            ]
        },
        apps: {
            items: [
                {
                    title: 'Ultimate-frisbee-manager',
                    pitch: "Une application de gestion complète pour un club de sport, en production réelle avec des utilisateurs actifs — la preuve que la méthode « cadrage + exécution pilotée par IA » tient à l’échelle et dans la durée.",
                    stack: ['Angular 17', 'Node.js / Express', 'PostgreSQL (Supabase) + Prisma', 'Cloudinary', 'Vercel'],
                    result: '~10 utilisateurs actifs réels, en production.',
                    role: 'Spécification fonctionnelle, arbitrages de stack, pilotage du développement piloté à 100% par IA, validation à chaque étape.',
                    image: 'projects/ultimate-frisbee-manager.png',
                    link: { url: 'https://ultimate-frisbee-manager.vercel.app', label: 'Voir l’application' }
                },
                {
                    title: 'ClipFactory Empire',
                    pitch: "Devenez le magnat du trombone ! Commencez avec une simple machine et développez votre empire en produisant, vendant et améliorant vos trombones. Gérez vos ressources et dominez le marché.",
                    stack: ['Flutter', 'Firebase'],
                    result: null,
                    role: null,
                    status: 'Publié sur le Play Store',
                    enLigne: true,
                    image: 'projects/clipfactory-empire.png',
                    gallery: ['paper-clip-1.jpg', 'paper-clip-2.jpg', 'paper-clip-3.png'],
                    link: { url: 'https://play.google.com/store/apps/details?id=com.kinder2149.paperclip2', label: 'Voir sur le Play Store' }
                },
                {
                    title: 'escape-room',
                    pitch: "Un jeu d’évasion en vue FPS avec IA ennemie et une chaîne d’objectifs scriptée.",
                    stack: ['Godot 4'],
                    result: null,
                    role: null,
                    status: 'Le plus abouti de mes projets Godot',
                    image: 'projects/escape-room.png',
                    link: null
                },
                {
                    title: 'FlashCard_Memory',
                    pitch: "Une application de flashcards avec import direct depuis Google Sheets (ou un fichier Excel local), génération de cartes par thème et statistiques de réussite par carte et par sens.",
                    stack: ['Flutter'],
                    result: null,
                    role: null,
                    status: 'En ligne',
                    enLigne: true,
                    image: 'projects/flashcard-memory.png',
                    link: null
                },
                {
                    title: 'Vault Watch',
                    pitch: "Suivi personnel de films et séries (en remplacement de TVShowTime) : progression épisode par épisode, listes personnalisées, notes et « Quoi regarder ce soir ? ». 100% embarqué sur le téléphone, catalogue TMDB, sauvegarde vers le Drive personnel.",
                    stack: ['React', 'Capacitor', 'SQLite embarqué', 'API TMDB'],
                    result: null,
                    role: null,
                    status: 'Publication sur le Play Store dans quelques jours',
                    image: 'projects/vault-watch.png',
                    gallery: ['projects/vault-watch-1.png', 'projects/vault-watch-2.png', 'projects/vault-watch-3.png'],
                    link: null
                },
                {
                    title: 'Vault Read',
                    pitch: "Suivi personnel de lecture, second projet de la même famille que Vault Watch : bibliothèque, progression, cycles/tomes, catalogue croisé Google Books / Open Library. 100% local et hors-serveur, empaqueté en application Android.",
                    stack: ['React', 'Capacitor', 'SQLite embarqué', 'Google Books API', 'Open Library'],
                    result: null,
                    role: null,
                    status: 'En phase de test',
                    image: 'projects/vault-read.png',
                    link: null
                }
            ]
        },
        missions: {
            items: [
                {
                    title: 'OPPI',
                    pitch: "Site e-commerce livré pour une entreprise cliente, via une mission encadrée par une agence intermédiaire.",
                    stack: ['Shopify'],
                    result: null,
                    role: null,
                    image: 'projects/oppi.png',
                    link: { url: 'https://oppitoys.com', label: 'Voir la boutique' }
                },
                {
                    title: 'Le Tourbillon de la Vigne',
                    pitch: "Site vitrine de démonstration pour un restaurant, conçu comme outil de prospection commerciale.",
                    stack: ['HTML / CSS / JS'],
                    result: null,
                    role: null,
                    image: 'projects/tourbillon-de-la-vigne.png',
                    link: { url: 'https://atelier-connecte.github.io/tourbillion_de_la_vigne/', label: 'Voir le site' }
                },
                {
                    title: 'Restaurant Pointe de Rêve',
                    pitch: "Site vitrine de démonstration avec espace de gestion protégé pour le gérant.",
                    stack: ['HTML / CSS / JS'],
                    result: null,
                    role: null,
                    image: 'projects/restaurant-pointe-de-reve.png',
                    link: null
                },
                {
                    title: 'Subteal',
                    pitch: "Site e-commerce livré pour une entreprise cliente, via une mission encadrée par une agence intermédiaire.",
                    stack: ['Shopify'],
                    result: null,
                    role: null,
                    image: 'projects/subteal.png',
                    link: { url: 'https://subteal.fr/', label: 'Voir la boutique' }
                }
            ]
        }
    };

    // --- 2. Affichage des projets : le premier en grand, les autres en liste ---
    function createProject(item, vedette) {
        const projet = document.createElement('article');
        projet.className = 'projet ' + (vedette ? 'vedette' : 'ligne');
        const etat = item.status
            ? `<p class="etat">${item.enLigne ? '<span class="point" aria-hidden="true"></span>' : ''}${item.status}</p>`
            : '';

        projet.innerHTML = `
            <div class="vignette"><img src="assets/${item.image}" alt="${item.title}" loading="lazy"></div>
            <div>
                <h3><button type="button" class="projet-ouvrir">${item.title}</button></h3>
                <p class="projet-pitch">${item.pitch}</p>
                ${etat}
            </div>
        `;

        projet.querySelector('button').addEventListener('click', () => openModal(item));
        return projet;
    }

    Object.entries(categories).forEach(([key, category]) => {
        const liste = document.querySelector(`.projets[data-category="${key}"]`);
        category.items.forEach((item, i) => liste.appendChild(createProject(item, i === 0)));
    });

    // --- 3. Modal de détail ---
    const modalOverlay = document.getElementById('project-modal-overlay');
    const modal = document.getElementById('project-modal');
    const modalContent = document.getElementById('modal-content');
    const closeModalButton = document.getElementById('close-modal');

    function openModal(item) {
        const stackTags = (item.stack || []).map(s => `<span class="tag">${s}</span>`).join('');

        const metaLines = [];
        if (item.result) metaLines.push(`<p class="modal-meta-line"><strong>Résultat :</strong> ${item.result}</p>`);
        if (item.role) metaLines.push(`<p class="modal-meta-line"><strong>Mon rôle :</strong> ${item.role}</p>`);
        if (item.status) metaLines.push(`<p class="modal-meta-line"><strong>Statut :</strong> ${item.status}</p>`);

        const gallery = item.gallery
            ? `<div class="modal-gallery">${item.gallery.map(img => `<img src="assets/${img}" alt="${item.title}" loading="lazy">`).join('')}</div>`
            : (item.image ? `<div class="modal-gallery"><img src="assets/${item.image}" alt="${item.title}" loading="lazy"></div>` : '');

        const linkHtml = item.link
            ? `<a href="${item.link.url}" target="_blank" rel="noopener noreferrer" class="modal-link">${item.link.label}</a>`
            : `<span class="modal-link-disabled">Lien à venir</span>`;

        modalContent.innerHTML = `
            <h2 class="modal-title">${item.title}</h2>
            <div class="modal-tags">${stackTags}</div>
            <p class="modal-description">${item.pitch}</p>
            ${gallery}
            <div class="modal-meta">${metaLines.join('')}</div>
            ${linkHtml}
        `;

        modalOverlay.classList.add('visible');
        modal.classList.add('show');
    }

    function closeModal() {
        modalOverlay.classList.remove('visible');
        modal.classList.remove('show');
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
    }

    function closeProfileCard() {
        profileOverlay.classList.remove('visible');
        profileCard.classList.remove('show');
    }

    profilePic.addEventListener('click', (e) => {
        e.preventDefault();
        openProfileCard();
    });

    closeProfileButton.addEventListener('click', closeProfileCard);
    profileOverlay.addEventListener('click', closeProfileCard);

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            if (modal.classList.contains('show')) closeModal();
            if (profileOverlay.classList.contains('visible')) closeProfileCard();
        }
    });
});
