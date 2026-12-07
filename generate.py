import duckdb
import json
import os
from collections import Counter

CSV_PATH = os.path.join(os.path.dirname(__file__), "requetes311.csv")
OUT_PATH = os.path.join(os.path.dirname(__file__), "docs", "data.js")
ROWS_PATH = os.path.join(os.path.dirname(__file__), "docs", "rows.js")
PROPRETE_OUT_PATH = os.path.join(os.path.dirname(__file__), "docs", "proprete_data.js")
CIRCULATION_OUT_PATH = os.path.join(os.path.dirname(__file__), "docs", "circulation_data.js")
ARROND = "Le Plateau-Mont-Royal"

PROV_COLS = [
    ("Téléphone",      "PROVENANCE_TELEPHONE"),
    ("Courriel",       "PROVENANCE_COURRIEL"),
    ("En personne",    "PROVENANCE_PERSONNE"),
    ("Courrier",       "PROVENANCE_COURRIER"),
    ("Mobile",         "PROVENANCE_MOBILE"),
    ("Médias sociaux", "PROVENANCE_MEDIASOCIAUX"),
    ("Site internet",  "PROVENANCE_SITEINTERNET"),
]
PROV_LABELS = [label for label, _ in PROV_COLS]
N_PROV = len(PROV_COLS)

WD_MAP = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 0: 6}

PROPRETE_CATS = [
    {"id": "depots",     "label": "Dépôts illégaux",     "icon": "🗑️",  "color": "#b4483f",
     "activities": ["Dépôt illégal - Déchets", "Dépôt Illégal - Neige"]},
    {"id": "nettoyage",  "label": "Nettoyage",            "icon": "🧹",  "color": "#2f8f7a",
     "activities": ["Nettoyage du domaine public"]},
    {"id": "ordures",    "label": "Collecte ordures",     "icon": "🚛",  "color": "#3f6fb0",
     "activities": ["Collecte de déchets", "Encombrants non ramassés",
                    "Collecte des encombrants", "Bac roulant", "Bac montréalais (67 litres)"]},
    {"id": "recyclage",  "label": "Collecte recyclage",   "icon": "♻️",  "color": "#7d58a8",
     "activities": ["Collecte des matières recyclables", "Bac roulant - Matières recyclables"]},
    {"id": "organiques", "label": "Collecte organiques",  "icon": "🌱",  "color": "#c97a35",
     "activities": ["Collecte de résidus alimentaires", "Bac roulant - Résidus alimentaires",
                    "Collecte de résidus verts", "Collecte des matières organiques"]},
]
CIRCULATION_CATS = [
    {"id": "etudes",        "label": "Études de circulation", "icon": "🔍", "color": "#5a63c0",
     "activities": ["Signalisation - Circulation - Études"]},
    {"id": "feux",          "label": "Feux de circulation",   "icon": "🚦", "color": "#bf3f55",
     "activities": ["Feux de circulation - Entretien", "Feux de circulation - Nouvelle installation"]},
    {"id": "signalisation", "label": "Signalisation",         "icon": "🪧", "color": "#c08030",
     "activities": ["Signalisation écrite -  Entretien", "Panneau de signalisation entretien prioritaire",
                    "Signalisation cachée par des végétaux", "Signalisation non autorisée - Analyse",
                    "Signalisation non autorisée - Ramassage"]},
    {"id": "marquage",      "label": "Marquage au sol",       "icon": "🛣️", "color": "#2f87a3",
     "activities": ["Marquage de la chaussée - Existant", "Marquage de la chaussée - Nouveau"]},
    {"id": "velo",          "label": "Vélo",                  "icon": "🚲", "color": "#3a8a62",
     "activities": ["Voie cyclable - Études", "Voie cyclable - Planification - Service central",
                    "Voie cyclable - Marquage et signalisation écrite", "Support à vélo"]},
    {"id": "chaussee",      "label": "Chaussée et trottoirs", "icon": "🚧", "color": "#7d52b0",
     "activities": ["Nid-de-poule", "Pavage - Réparation", "Trottoir ou bordure - Réparation",
                    "Entretien - Dos d'âne de ruelle"]},
]
TERM_STATUS = "Terminée"


def query_raw(con, csv_path, arrond=ARROND):
    prov_select = ", ".join(
        f"COALESCE(TRY_CAST({col} AS INTEGER), 0)"
        for _, col in PROV_COLS
    )
    return con.execute(f"""
        SELECT
            strftime(DDS_DATE_CREATION::TIMESTAMP, '%Y-%m') AS month,
            COALESCE(NATURE, '')          AS nature,
            COALESCE(ACTI_NOM, '')        AS acti,
            COALESCE(DERNIER_STATUT, '')  AS status,
            {prov_select},
            dayofweek(DDS_DATE_CREATION::TIMESTAMP) AS wd,
            HOUR(DDS_DATE_CREATION::TIMESTAMP)      AS h
        FROM read_csv_auto('{csv_path}', ignore_errors=true)
        WHERE ARRONDISSEMENT = '{arrond}'
          AND DDS_DATE_CREATION IS NOT NULL
        ORDER BY month
    """).fetchall()


def build_lookups(raw):
    months   = sorted(set(r[0] for r in raw if r[0]))
    natures  = sorted(set(r[1] for r in raw if r[1]))
    statuses = sorted(set(r[3] for r in raw if r[3]))

    acti_freq = Counter(r[2] for r in raw if r[2])
    activities = sorted(acti_freq, key=lambda a: -acti_freq[a])

    return months, natures, activities, statuses


def encode_rows(raw, months, natures, activities, statuses):
    month_idx  = {m: i for i, m in enumerate(months)}
    nature_idx = {n: i for i, n in enumerate(natures)}
    acti_idx   = {a: i for i, a in enumerate(activities)}
    status_idx = {s: i for i, s in enumerate(statuses)}

    encoded = []
    for r in raw:
        mi = month_idx.get(r[0], -1)
        ni = nature_idx.get(r[1], -1) if r[1] else -1
        ai = acti_idx.get(r[2], -1)   if r[2] else -1
        si = status_idx.get(r[3], -1) if r[3] else -1

        prov = 0
        for b in range(N_PROV):
            if r[4 + b]:
                prov |= (1 << b)

        wd = WD_MAP.get(r[4 + N_PROV], 0)
        h  = r[5 + N_PROV] or 0

        encoded.append([mi, ni, ai, si, prov, wd, h])

    return encoded


def query_category(con, csv_path, cat, arrond=ARROND):
    cat_set = set(cat["activities"])
    acti_list = ",".join("'" + a.replace("'", "''") + "'" for a in cat_set)
    return con.execute(f"""
        SELECT
            strftime(DDS_DATE_CREATION::TIMESTAMP, '%Y-%m') AS month,
            COUNT(*) AS total,
            SUM(CASE WHEN DERNIER_STATUT = '{TERM_STATUS}' THEN 1 ELSE 0 END) AS terminees
        FROM read_csv_auto('{csv_path}', ignore_errors=true)
        WHERE ARRONDISSEMENT = '{arrond}'
          AND ACTI_NOM IN ({acti_list})
          AND DDS_DATE_CREATION IS NOT NULL
        GROUP BY month ORDER BY month
    """).fetchall()


def build_category_data(con, csv_path, cats, arrond=ARROND):
    data = {}
    for cat in cats:
        for month, total, terminees in query_category(con, csv_path, cat, arrond):
            data.setdefault(month, {})[cat["id"]] = {"t": total, "d": int(terminees or 0)}
    return data


def build_proprete_data(con, csv_path, cats=PROPRETE_CATS, arrond=ARROND):
    return build_category_data(con, csv_path, cats, arrond)


def build_circulation_data(con, csv_path, cats=CIRCULATION_CATS, arrond=ARROND):
    return build_category_data(con, csv_path, cats, arrond)


def write_category_js(path, prefix, title, cats, data):
    months_sorted = sorted(data.keys())
    cats_meta = [{"id": c["id"], "label": c["label"], "icon": c["icon"], "color": c["color"]}
                 for c in cats]
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"var {prefix}_REF_MONTH={json.dumps(months_sorted[-1])};\n")
        f.write(f"var {prefix}_CATS={json.dumps(cats_meta, ensure_ascii=False, separators=(',',':'))};\n")
        f.write(f"var {prefix}_MONTHS={json.dumps(months_sorted, separators=(',',':'))};\n")
        f.write(f"var {prefix}_DATA={json.dumps(data, ensure_ascii=False, separators=(',',':'))};\n")
    print(f"Écrit : {path} ({os.path.getsize(path):,} octets)")


def main():
    con = duckdb.connect()
    print(f"Chargement de {CSV_PATH}...")

    raw = query_raw(con, CSV_PATH)
    print(f"  {len(raw):,} lignes chargées")

    months, natures, activities, statuses = build_lookups(raw)
    encoded = encode_rows(raw, months, natures, activities, statuses)
    print(f"  {len(encoded):,} lignes encodées")

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(f"var MONTHS={json.dumps(months, ensure_ascii=False, separators=(',',':'))};\n")
        f.write(f"var NATURES={json.dumps(natures, ensure_ascii=False, separators=(',',':'))};\n")
        f.write(f"var ACTIVITIES={json.dumps(activities, ensure_ascii=False, separators=(',',':'))};\n")
        f.write(f"var STATUSES={json.dumps(statuses, ensure_ascii=False, separators=(',',':'))};\n")
        f.write(f"var WEEKDAYS={json.dumps(['Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi','Dimanche'])};\n")
        f.write(f"var PROV_LABELS={json.dumps(PROV_LABELS, ensure_ascii=False, separators=(',',':'))};\n")

    with open(ROWS_PATH, "w", encoding="utf-8") as f:
        f.write("var ROWS=")
        f.write(json.dumps(encoded, separators=(',', ':')))
        f.write(";\n")

    print(f"Écrit : {OUT_PATH} ({os.path.getsize(OUT_PATH):,} octets)")
    print(f"Écrit : {ROWS_PATH} ({os.path.getsize(ROWS_PATH):,} octets)")

    write_category_js(PROPRETE_OUT_PATH, "PROPRETE", "propreté",
                      PROPRETE_CATS, build_proprete_data(con, CSV_PATH))
    write_category_js(CIRCULATION_OUT_PATH, "CIRCULATION", "circulation",
                      CIRCULATION_CATS, build_circulation_data(con, CSV_PATH))

if __name__ == "__main__":
    main()
