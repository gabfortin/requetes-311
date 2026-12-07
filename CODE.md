# Repères dans le code

Le code (pages et scripts) n'a pas de commentaires : tout ce qui est servi se
lit dans le code source, et le dépôt est public (règle du 5 décembre 2026, voir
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

- `let REF_MONTH, CATS, MONTHS_LIST, DATA;` : Tableau de bord par catégories (Propreté, Circulation, …). le fichier de données expose <prefix>_REF_MONTH, _CATS, _MONTHS et _DATA.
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
- `function aggregate(yearSet, natureIdx, actiSet) {` : yearSet : Set<string> — vide = toutes les années natureIdx: number — -1 = tous les types actiSet : Set<number> — vide = toutes les activités
- `const tlLabels = [], tlData = [];` : Insérer des null entre mois non-consécutifs (années non-contiguës)
- `const _now = new Date();` : Estimation du mois en cours
- `const currentActis  = new Set();` : vide = toutes les activités
- `syncYearButtons();` : Si toutes les années spécifiques sont désélectionnées → revenir à "Toutes"
- `const actiInput    = document.getElementById("acti-input");` : Activités (multi-sélection)
- `async function withRetry(fn, attempts = 2) {` : on retente une fois avant d'abandonner.
- `function animerLogo() {` : Logo de l'en-tête : après l'écran d'attente, des fiches tombent en rafale dans le casier pendant ~4 s (une toutes les 160 ms) ; chaque fiche qui arrive pousse la pile vers le bas et le casier à la fin, les trois dernières occupent exactement la place des fiches du dessin fixe.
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

- `.site-header h1 {` : Sobriété du style B (adoptée en novembre 2026, DESIGN-PAGES.md, B, « Sobriété ») : chargée après la feuille principale, elle retire ce qui fait « tableau de bord généré » : titre en dégradé, halos de couleur, barre flottante en pilule, pilules à dégradé brillant, gros chiffres verts et étiquettes en majuscules espacées, ombres et soulèvements. Même contenu dans compteur-velo (assets/sobriete.css) et requetes-311 (docs/sobriete.css), aux sélecteurs propres à chaque site près. 6. Titre en couleur unie (« 311 » reste en vert) au lieu du dégradé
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

# Scripts, tests et automatisation

Ancien texte d'en-tête de chaque fichier, puis les repères rattachés à une fonction
ou à une ligne de code.

## `.github/workflows/refresh.yml`

- `workflow_dispatch:` : déclenchement manuel possible
- `NEW_VERSION=$(bash scripts/bump_version.sh)` : Version et date affichées dans le pied de page (docs/version.js)

## `entrypoint.sh`

- `: "${GITHUB_TOKEN:?GITHUB_TOKEN is required}"` : Required env vars: GITHUB_TOKEN  — personal access token with repo write access GITHUB_REPO   — e.g. "gabfortin/requetes-311" Optional: GIT_USER_NAME  (default: "311 Bot") GIT_USER_EMAIL (default: "bot@users.noreply.github.com")
- `CSV_URL=$(echo "$CKAN_JSON" \` : Choisit la ressource dont le nom contient "2022" (CSV actif)

## `generate.py`

```text
Génère docs/data.js (+ rows.js, proprete_data.js, circulation_data.js) à partir de requetes311.csv (Le Plateau-Mont-Royal seulement).
Approche : lignes brutes compactes + tables de lookup → filtrage 100% client-side.
Usage: python3 generate.py
```

- `PROV_COLS = [` : Colonnes de provenance à inclure (on exclut les quasi-nulles)
- `WD_MAP = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 0: 6}` : dayofweek DuckDB : 0=Dim, 1=Lun … 6=Sam → remap 0=Lun … 6=Dim
- `query_raw()` : Lit les lignes brutes (1 par requête) pour un arrondissement donné.
- `build_lookups()` : Construit les tables de lookup (mois, natures, statuts, activités) à partir des lignes brutes.
- `acti_freq = Counter(r[2] for r in raw if r[2])` : Activités triées par fréquence (plus utile dans l'autocomplete)
- `encode_rows()` : Encode chaque ligne brute en [month_idx, nature_idx, acti_idx, status_idx, prov_mask, weekday, hour]. Valeur -1 = inconnu/vide.
- `query_category()` : Compte total/terminées par mois pour les activités d'une catégorie donnée.
- `build_category_data()` : Construit {month: {cat_id: {"t": total, "d": terminees}}} pour toutes les catégories.
- `write_category_js()` : Écrit un fichier <prefix>_data.js : mois de référence, catégories, mois, données.
- `os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)` : ROWS est volumineux (>2 Mo) : on l'écrit en JSON pur dans un fichier séparé, chargé via fetch()+JSON.parse() côté client (plus robuste et moins gourmand en mémoire qu'un énorme littéral JS évalué via <script>, ce qui plantait sur certains mobiles).
- `write_category_js(PROPRETE_OUT_PATH, "PROPRETE", "propreté",` : Données propreté / circulation

## `scripts/bump_version.sh`

- `set -euo pipefail` : Incrémente la version du site et inscrit la date de mise à jour des données dans docs/version.js (affichés dans le pied de chaque page). Appelé par le robot GitHub Actions (.github/workflows/refresh.yml) et par l'alternative Docker (entrypoint.sh), seulement quand les données ont changé. Un seul script pour les deux : avant novembre 2026, seul entrypoint.sh le faisait, et la date affichée est restée figée au 2026-10-27.
- `DATA_DATE=$(TZ=America/Montreal date +"%Y-%m-%d")` : Date de Montréal (le robot tourne en UTC)

## `tests/test_dashboard_aggregation.py`

```text
Réimplémente fidèlement (en Python) les algorithmes d'agrégation utilisés
côté client dans docs/index.html (filtre année/nature/activité) et
docs/annee.html (bilan année en cours vs année précédente), puis vérifie
qu'ils restent cohérents entre eux et avec les données brutes (ROWS).

Le but : si quelqu'un modifie la logique JS d'un dashboard sans rééquilibrer
l'autre, ou introduit une erreur de filtrage (ex: décalage de mois, mauvais
index), un de ces tests doit le détecter — puisque les deux pages dérivent
du même ROWS et doivent donner les mêmes totaux pour un même filtre.

Usage: python3 -m unittest tests.test_dashboard_aggregation -v
```

- `def index_aggregate(d, year_set, nature_idx, acti_set):` : Port Python de index.html: function aggregate(yearSet, natureIdx, actiSet)
- `def annee_aggregate(d, month_set):` : Port Python de annee.html: function aggregate(monthSet)
- `test_index_year_filter_matches_annee_current_year_aggregate()` : Vue d'ensemble filtrée sur une année == Bilan annuel pour cette même année.
- `unknown = whole["total"] - sum(whole["byNature"].values())` : +les lignes à nature inconnue (-1), non capturées par un filtre de nature précis
- `sample_idx = list(range(0, len(ACTIVITIES), max(1, len(ACTIVITIES) // ` : Échantillonne quelques activités (toutes si peu nombreuses) pour rester rapide
- `test_annee_ytd_subset_of_full_year()` : Les mois YTD de l'année en cours sont un sous-ensemble des mois de l'année.
- `full_year_via_index = index_aggregate(d, {cur_year}, -1, set())` : le total YTD ne peut pas dépasser le total "toutes années" pour cette année

## `tests/test_data_integrity.py`

```text
Vérifie l'intégrité des données déjà générées dans docs/ (data.js, rows.js,
proprete_data.js) : bornes d'index valides, cohérence interne, et surtout
cohérence CROISÉE entre les deux pipelines indépendants de generate.py
(ROWS d'un côté, PROPRETE_DATA de l'autre) qui dérivent tous les deux du même
CSV source mais sont calculés par des requêtes SQL séparées.

Usage: python3 -m unittest tests.test_data_integrity -v   (depuis la racine du repo)
```

- `def test_proprete_data_matches_rows_recount(self):` : Cohérence croisée ROWS <-> PROPRETE_DATA / CIRCULATION_DATA  generate.py calcule ROWS et les données par catégorie via des requêtes SQL séparées. Si la liste d'activités d'une catégorie est mal orthographiée ou désynchronisée de ACTIVITIES, ce test le détecte : on recompte les activités de chaque catégorie à partir de ROWS et on compare au fichier JS.
- `acti_to_cat = {}` : Le méta-fichier JS n'a pas la liste d'activités par catégorie ; on la reprend de generate.py, la source de vérité.
- `recount = {}` : {month: {cat_id: {"t":, "d":}}}
- `mismatches = []` : Comparer uniquement les mois présents dans le fichier JS (recount peut avoir des mois supplémentaires s'il a été régénéré séparément).
- `missing = []` : Si une activité listée dans generate.py (PROPRETE_CATS / CIRCULATION_CATS) est mal orthographiée, elle n'apparaîtra jamais dans ACTIVITIES et la catégorie sera silencieusement vide.

## `tests/test_generate.py`

```text
Teste la transformation CSV -> data.js/rows.json/proprete_data.js (generate.py)
sur un petit CSV synthétique dont chaque champ est connu, afin de vérifier que
l'encodage (mois, nature, activité, statut, provenance, jour/heure) est exact
et indépendant de l'état du vrai requetes311.csv.

Usage: python3 -m unittest tests.test_generate -v   (depuis la racine du repo)
```

- `ROWS_FIXTURE = [` : Lignes connues, conçues pour couvrir : plusieurs mois/natures/statuts/activités, le remap jour de la semaine (dimanche ET samedi, les deux cas limites de WD_MAP), les masques de provenance multi-bits, les valeurs vides (-1), et le filtrage par arrondissement.
- `make_row(` : 0: lundi 08h, téléphone seul -> prov mask = bit0 = 1
- `make_row(` : 1: samedi 23h, courriel+mobile -> prov mask = bit1 | bit4 = 18
- `make_row(` : 2: dimanche 00h30 -> cas limite WD_MAP[0]
- `make_row(` : 3: nature/activité/statut vides -> doivent s'encoder à -1
- `make_row(` : 4: même mois que la ligne 3, activité hors catégories propreté
- `make_row(` : 5: arrondissement différent -> doit être exclu par le WHERE
- `with open(path, "w", encoding="utf-8", newline="") as f:` : QUOTE_ALL pour matcher le style du vrai requetes311.csv (champs texte systématiquement entre guillemets) : sinon le sniffer de DuckDB détecte "pas de guillemet" sur ce petit échantillon et diverge du comportement réel.
- `self.assertEqual(len(self.raw), 5)` : 6 lignes dans le fixture, 1 dans un autre arrondissement -> 5 conservées
- `self.assertNotIn("", activities)` : la ligne à activité vide ne doit pas créer d'entrée fantôme
- `by_date = {tuple(r[:1]): r for r in encoded}` : juste pour debug si besoin
- `mon_rows = [r for r in encoded if r[0] == months.index("2024-03") and ` : lundi 2024-03-04 -> index 0 (Lundi)
- `sat_rows = [r for r in encoded if r[6] == 23]` : samedi 2024-03-09 23h -> index 5 (Samedi)
- `sun_rows = [r for r in encoded if r[6] == 0]` : dimanche 2024-03-10 00h30 -> index 6 (Dimanche), cas limite WD_MAP[0]
- `class TestMalformedCsvTolerance` : Reproduit le vrai problème rencontré sur requetes311.csv : une ligne avec un guillemet non terminé ne doit pas faire planter tout le chargement.
- `n_repeats = 7000  # 7000 * 3 = 21000 lignes valides > 20480` : Le sniffer CSV de DuckDB détecte le dialecte sur un échantillon des 20480 premières lignes. Sur le vrai fichier (470k lignes), la ligne corrompue tombe largement après cet échantillon, donc le sniffing réussit sur des données propres puis ignore_errors=true élimine la ligne corrompue pendant le parsing complet. On reproduit ça en dépassant ce seuil avec des lignes valides répétées.
- `n_repeats = 7000` : 7000 * 3 = 21000 lignes valides > 20480
- `raw = gen.query_raw(con, csv_path)` : Ne doit pas lever d'exception malgré la ligne corrompue
- `self.assertEqual(data["2024-03"]["depots"], {"t": 1, "d": 1})` : Ligne 0 : "Dépôt illégal - Déchets", 2024-03, statut Terminée
- `self.assertEqual(data["2024-03"]["nettoyage"], {"t": 1, "d": 0})` : Ligne 1 : "Nettoyage du domaine public", 2024-03, statut Refusée
- `self.assertEqual(data["2024-03"]["ordures"], {"t": 1, "d": 1})` : Ligne 2 : "Collecte de déchets", 2024-03, statut Terminée
- `self.assertNotIn("recyclage", data.get("2024-04", {}))` : "Bruit" (ligne 4) n'appartient à aucune catégorie propreté
- `total_depots = sum(m.get("depots", {}).get("t", 0) for m in data.value` : Ligne 5 (autre arrondissement, même activité que la ligne 0) ne doit pas faire gonfler le total "depots" de mars/avril au-delà de 1.
