# Repères dans le code

Le code publié (HTML, CSS, JS, SVG) n'a pas de commentaires : tout ce qui est
servi se lit dans le code source (règle du 5 décembre 2026, voir
`~/Developer/CLAUDE.md`). Les explications qui étaient en commentaires sont
ici, par fichier ; chacune est rattachée à la ligne de code qu'elle précédait
(entre accents graves). Les fichiers communs sont expliqués dans
`outils/communs/CODE.md`.

## `docs/annee.html`

- `<div id="loading" class="ch ch-voile ch-fiches" role="status" aria-liv` : Écran d'attente : base commune chargement.css (outils/communs/), scène chargement-fiches.css
- `.mover-note { font-size: .73rem; color: var(--text-lt); margin-top: .7` : Mover lists (no chart, text rows)
- `function buildTimeline(curYear, lyYear, cur, lyFull) {` : Timeline: année en cours vs année précédente
- `const _now = new Date();` : Estimation du mois en cours (année courante seulement)
- `function moverRow(it) {` : Movers (hausses / baisses)

## `docs/categorie.css`

- `.alert-card {` : Alert card (per category)
- `@media (min-width: 1000px) {` : 6 catégories : grille 3 × 2 plutôt que 5 + 1

## `docs/categorie.js`

- `let REF_MONTH, CATS, MONTHS_LIST, DATA;` : Tableau de bord par catégories (Propreté, Circulation, …).
- `let REF_MONTH, CATS, MONTHS_LIST, DATA;` : le fichier de données expose <prefix>_REF_MONTH, _CATS, _MONTHS et _DATA.
- `function yearTotal(year, catId, uptoMM = 12) {` : Somme des requêtes d'une catégorie pour une année, jusqu'au mois uptoMM inclus (12 = année complète)
- `function yearBlock(ref, catId) {` : Totaux annuels : année du mois de référence (cumul) vs année précédente
- `const _now = new Date();` : Estimation du mois en cours
- `const opacity = 0.45 + pi * 0.14;` : darken the most recent bar
- `const allRates = datasets.flatMap(ds => ds.data).filter(v => v != null` : Plancher de l'axe : arrondi à la dizaine sous le plus bas taux observé
- `const COOLDOWN   = 23 * 60 * 60 * 1000;` : 23 h between repeat browser notifs
- `function checkAlerts(ref) {` : Check alerts on page load — shows banners and fires browser notifs
- `const lastMs = s.lastNotified ? new Date(s.lastNotified).getTime() : 0` : Browser notification (once per 23 h per category)
- `const permNote = typeof Notification === "undefined"` : Notification permission notice
- `body.querySelectorAll(".f-metric").forEach(sel => {` : Live preview: update "Actuel" when metric changes
- `body.querySelectorAll(".cat-toggle").forEach(chk => {` : Toggle enable/disable card body
- `pDefRef = REF_MONTH;` : Compute defaults from data
- `const saved = loadSavedPeriods();` : Load saved periods or fall back to defaults

## `docs/chargement-fiches.css`

- `.f-casier {` : Scène d’attente « requêtes 311 » (base : chargement.css, modèle outils/communs/) Le téléphone sonne, des fiches de requête tombent et s'empilent dans le casier, un tampon « 311 » frappe et envoie une onde.

## `docs/circulation.html`

- `<div id="loading" class="ch ch-voile ch-fiches" role="status" aria-liv` : Écran d'attente : base commune chargement.css (outils/communs/), scène chargement-fiches.css
- `<div class="alert-banners" id="alert-banners"></div>` : Alert banners (populated by JS when thresholds are crossed)
- `<div class="modal-overlay" id="notif-modal" onclick="if(event.target==` : Notification settings modal

## `docs/circulation_data.js`

- `var CIRCULATION_REF_MONTH="2026-12";` : Données circulation – Le Plateau-Mont-Royal (généré automatiquement)

## `docs/data.js`

- `var MONTHS=["2022-01","2022-02","2022-03","2022-04","2022-05","2022-06` : Données 311 – Le Plateau-Mont-Royal (généré automatiquement)

## `docs/glass.css`

- `.site-header {` : Thème « verre » commun à toutes les pages — calqué sur compteurvelo.com (même jetons, même fond, mêmes surfaces), pour que les tableaux de bord de Gabriel Fortin aient une seule identité visuelle.Chargé APRÈS les styles propres à chaque page : il redéfinit les variables et la surface des composants (cartes, onglets, boutons, modales) sans toucher à leur mise en page.Mode clair / sombre : suit l tnum ensemble), grand titre, sous-titre, ligne de mise à jour ; le nom de la barre apparaît quand le titre sort
- `.logo-anime .fiche:not(.fiche-anim) { visibility: hidden; }` : Logo animé ~4 s après l attente : animerLogo() (index.html) ajoute .logo-anime, cache les fiches du dessin et fait tomber des copies (.fiche-anim) ; le téléphone sonne sans arrêt.
- `.period-banner .notif-btn { margin-left: 8px; font-size: .75rem; paddi` : « Alertes » (Propreté, Circulation) : action de la page, à côté de « Modifier les périodes » (la barre du haut ne garde que le menu, le « i » et la photo, comme compteur-velo)
- `@media (max-width: 767px) { .tab { padding: 7px 9px; font-size: 12.5px` : Téléphone : onglets plus serrés pour que les quatre tiennent à côté du « i » et de la photo
- `main { max-width: calc(1200px + 3rem) !important; padding-top: .25rem;` : Même largeur que la barre (1 200 px de contenu) : main a 1,5 rem de marge de chaque côté
- `.filters + main { padding-top: 1rem; }` : vue d empilement : on garde la barre de filtres (et sa liste d attente (#loading) : base commune chargement.css ; ici le fond de la page
- `.topbar-profile-name {` : Voile léger : la page d écran
- `.freshness {` : Fraîcheur des données : sous la barre du haut, point vert, centrée (même format que compteurvelo.com). La phrase est dans un seul <span> : sinon chaque morceau (texte, date) devient une colonne flex.
- `.ico .i-couvercle { transform-box: view-box; transform-origin: 10px 17` : Icônes des catégories (icones.js) : dessin dans le style de l appui (en unités du dessin 48 × 48)
- `:root {` : Couleurs du bouton « i » et de la modale « À propos » (bloc commun ci-dessous)

## `docs/icones.js`

- `(function () {` : Icônes des catégories (Propreté, Circulation) et des indicateurs du Bilan annuel. Dessinées à la main dans le style de l'icône du site : traits arrondis de la couleur de la catégorie (currentColor), formes blanches (.f), aplats teintés (.t). Chaque partie animable porte une classe « i-… » ; les animations jouent au survol de la carte (glass.css, « Icônes des catégories »). Clés : id des catégories de generate.py (depots, nettoyage…) et des indicateurs d'annee.html (total, completion…). L'emoji « icon » des données reste utilisé pour le texte des notifications du navigateur.
- `depots: svg("depots",` : Dépôts illégaux : poubelle ; au survol, le couvercle s'ouvre et un sac tombe dedans
- `nettoyage: svg("nettoyage",` : Nettoyage : balai ; au survol, il balaie et soulève un peu de poussière
- `ordures: svg("ordures",` : Collecte ordures : camion à benne ; au survol, il roule (roues et route)
- `recyclage: svg("recyclage",` : Collecte recyclage : trois flèches qui se suivent ; au survol, elles tournent
- `organiques: svg("organiques",` : Collecte organiques : pousse dans la terre ; au survol, elle grandit en se balançant
- `etudes: svg("etudes",` : Études de circulation : loupe sur un petit graphique ; au survol, elle balaie
- `feux: svg("feux",` : Feux de circulation : au survol, le feu passe du vert au jaune, puis au rouge
- `signalisation: svg("signalisation",` : Signalisation : panneau losange sur son poteau ; au survol, il oscille
- `marquage: svg("marquage",` : Marquage au sol : route en perspective ; au survol, la ligne pointillée défile
- `velo: svg("velo",` : Vélo : au survol, les roues tournent et le vélo avance un peu
- `chaussee: svg("chaussee",` : Chaussée et trottoirs : cône de chantier ; au survol, il sautille
- `total: svg("total",` : Total requêtes : barres ; au survol, elles remontent une à une
- `completion: svg("completion",` : Taux de complétion : crochet dans un cercle ; au survol, le crochet se redessine
- `urgentes: svg("urgentes",` : Requêtes urgentes : gyrophare ; au survol, il clignote
- `plaintes: svg("plaintes",` : Plaintes : bulle avec un point d'exclamation ; au survol, elle s'agite
- `canal: svg("canal",` : Canal principal : combiné de téléphone (comme le logo) ; au survol, il sonne
- `activite: svg("activite",` : Activité la plus fréquente : trophée ; au survol, il saute et brille

## `docs/index.html`

- `<div id="loading" class="ch ch-voile ch-fiches" role="status" aria-liv` : Écran d'attente : base commune chargement.css (outils/communs/), scène chargement-fiches.css
- `<svg class="logo-accueil" id="logo-accueil" xmlns="http://www.w3.org/2` : Logo écrit dans la page (même dessin que img/logo.svg, outils/icones/icones_sites.py) pour animer la chute des fiches dans le casier pendant 8 s après l'écran d'attente (classe .logo-anime)
- `<div class="filter-group filter-group--acti">` : Activité (multi-sélection avec chips)
- `function aggregate(yearSet, natureIdx, actiSet) {` : yearSet : Set<string> — vide = toutes les années
- `function aggregate(yearSet, natureIdx, actiSet) {` : natureIdx: number — -1 = tous les types
- `function aggregate(yearSet, natureIdx, actiSet) {` : actiSet : Set<number> — vide = toutes les activités
- `const tlLabels = [], tlData = [];` : Insérer des null entre mois non-consécutifs (années non-contiguës)
- `const _now = new Date();` : Estimation du mois en cours
- `const currentActis  = new Set();` : vide = toutes les activités
- `syncYearButtons();` : Si toutes les années spécifiques sont désélectionnées → revenir à "Toutes"
- `const actiInput    = document.getElementById("acti-input");` : Activités (multi-sélection)
- `async function withRetry(fn, attempts = 2) {` : on retente une fois avant d'abandonner.
- `function animerLogo() {` : Logo de l'en-tête : après l'écran d'attente, des fiches tombent en rafale dans le
- `function animerLogo() {` : casier pendant ~4 s (une toutes les 160 ms) ; chaque fiche qui arrive pousse la pile vers le bas et le casier
- `function animerLogo() {` : à la fin, les trois dernières occupent exactement la place des fiches du dessin fixe.
- `const PLACES = [place(0, 0), place(-62, -6), place(-124, 5)];` : bas, milieu, haut (comme le dessin)
- `const HAUT = place(-470, -8), SORTIE = place(56, 0);` : hors de la tuile ; avalée par le fond
- `const j = k - 3;` : j < 0 : fiches déjà dans le casier au départ
- `const im = [];` : [temps, transform, opacité, easing du segment suivant]
- `if (j === N - 1) {` : la dernière rebondit avant de s'arrêter

## `docs/proprete.html`

- `<div id="loading" class="ch ch-voile ch-fiches" role="status" aria-liv` : Écran d'attente : base commune chargement.css (outils/communs/), scène chargement-fiches.css
- `<div class="alert-banners" id="alert-banners"></div>` : Alert banners (populated by JS when thresholds are crossed)
- `<div class="modal-overlay" id="notif-modal" onclick="if(event.target==` : Notification settings modal

## `docs/proprete_data.js`

- `var PROPRETE_REF_MONTH="2026-12";` : Données propreté – Le Plateau-Mont-Royal (généré automatiquement)

## `docs/sobriete.css`

- `.site-header h1 {` : Sobriété du style B (adoptée en novembre 2026, DESIGN-PAGES.md, B, « Sobriété ») : chargée après la feuille principale, elle retire ce qui fait « tableau de bord généré » : titre en dégradé, halos de couleur, barre flottante en pilule, pilules à dégradé brillant, gros chiffres verts et étiquettes en majuscules espacées, ombres et soulèvements. Même contenu dans compteur-velo (assets/sobriete.css) et requetes-311 (docs/sobriete.css), aux sélecteurs propres à chaque site près.
- `.site-header h1 {` : 6. Titre en couleur unie (« 311 » reste en vert) au lieu du dégradé
- `html { background: #f1f5f2; }` : 7. Icônes des catégories sans carré teinté : l en-tête (au lieu des quatre halos), qui défile avec la page
- `.card, .chart-card, .kpi, .kpi:hover, .kpi-card, .filters, .period-ban` : Cartes, tuiles, filtres et bandeaux : fond uni, sans ombre ni soulèvement
- `.kpi-card { background: var(--glass-strong); }` : Tuiles par catégorie : plus de halo de couleur dans le coin (la barre du haut reste)
- `.kpi .kpi-value, .kpi.green .kpi-value, .kpi.orange .kpi-value { color` : Chiffres en couleur du texte ; étiquettes en minuscules normales
- `.kpi-cat-label, .alert-cat-label { text-transform: none; letter-spacin` : Noms de catégorie (tuiles et alertes) : minuscules normales, toujours à la couleur de la catégorie
- `.filter-btn, .toggle-btn, .period-edit-btn, .pb-reset-btn, .btn-ghost,` : Boutons de filtre : rectangles sobres ; actif en vert pâle au lieu du dégradé vert brillant (les natures gardent leur couleur, mais à plat)

## `docs/version.js`

- `var APP_VERSION = "1.4.13";` : Version de l'application (incrémentée automatiquement à chaque mise à jour des données)

## Repris tels quels

Commentaires qui décrivent une structure de données, schémas en texte et code mis en commentaire : retirés des fichiers publiés, repris ici mot pour mot.

`docs/categorie.js`, avant `let REF_MONTH, CATS, MONTHS_LIST, DATA;` :

```
La page définit window.DASH = { dataFile, prefix, notifKey } avant d'inclure ce script ;
```

`docs/chart-theme.js`, avant `function applyChartTheme() {` :

```
Couleurs des graphiques, lues depuis les jetons CSS de glass.css
(--chart-*), pour que Chart.js suive le mode clair / sombre.
À appeler une fois, au début du script de la page (après le chargement
des feuilles de style) :  const CT = applyChartTheme();
Les couleurs sont lues au chargement : si le thème de l'appareil change
pendant la visite, la page est rechargée pour redessiner les graphiques.
```

`docs/index.html`, avant `async function withRetry(fn, attempts = 2) {` :

```
Les réseaux mobiles coupent parfois un téléchargement en plein milieu ;
```

`docs/index.html`, avant `function animerLogo() {` :

```
avale celle du fond. Les fiches animées sont des copies de la fiche du bas (.fiche-1) ;
```

`docs/sobriete.css`, avant `.topbar {` :

```
Barre du haut : pleine largeur, collée en haut, sans pilule flottante ;
   onglets soulignés au lieu de pastilles
```
