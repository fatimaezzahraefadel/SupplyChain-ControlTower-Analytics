# Supply Chain Analytics Dashboard - Plan de Projet Global

## 📝 Description du Projet

Extraction et nettoyage d'un dataset supply chain public (Kaggle), analyse approfondie des délais fournisseurs et taux de rupture de stock via Python/pandas, puis création d'un tableau de bord Power BI interactif avec alertes KPI — simulation d'un outil de pilotage type ERP personnalisé.

---

## 🛠️ Outils et Technologies
- **Langage/Environnement** : Python 3.11+ avec `uv`
- **Data manipulation** : pandas, numpy
- **Visualisation Python** : matplotlib, seaborn, plotly
- **Tableau de bord** : Power BI Desktop
- **Tests** : pytest

---

## 📋 Tâches Accomplies

### Phase 1 — Initialisation & Setup ✅
- [x] Créer la structure de dossiers complète
- [x] Initialiser le projet Python avec `uv init`
- [x] Ajouter les dépendances : `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `openpyxl`, `jupyter`, `pytest`
- [x] Créer le fichier `.gitignore`

### Phase 2 — Acquisition et Exploration des Données ✅
- [x] Téléchargement du dataset (Manuel)
- [x] Exploration initiale (`notebooks/01_exploration.ipynb`)
- [x] Cartographier les valeurs manquantes et doublons

### Phase 3 — Nettoyage et Transformation ✅
- [x] Pipeline de nettoyage (`src/cleaning.py`)
- [x] Standardiser les noms de colonnes en snake_case
- [x] Convertir les colonnes de dates
- [x] Créer les colonnes dérivées (`delai_livraison_jours`, `en_retard`)
- [x] Exporter vers `data/processed/supply_chain_clean.csv`

### Phase 4 — Analyse des Délais Fournisseurs ✅
- [x] Notebook analyse (`notebooks/03_analyse_delais.ipynb`)
- [x] Délai moyen par fournisseur/catégorie
- [x] Visualisations (Bar charts, distributions)
- [x] Exporter vers `data/exports/kpi_fournisseurs.xlsx`

### Phase 5 — Analyse des Ruptures de Stock ✅
- [x] Notebook analyse (`notebooks/04_ruptures_stock.ipynb`)
- [x] Analyse ABC : classification des produits (80/20)
- [x] Calcul du stock de sécurité recommandé
- [x] Exporter vers `data/exports/ruptures_stock.xlsx`

### Phase 6 — Calcul des KPIs et Alertes ✅
- [x] Module KPI (`src/kpi_calculator.py`)
- [x] Implémenter OTIF, Taux de service, Délai moyen
- [x] Définir les seuils d'alerte par KPI
- [x] Générer `data/exports/alertes_kpi.xlsx`

### Phase 7 — Tableau de Bord Power BI ✅
- [x] **Construction du dashboard** (`powerbi/dashboard.pbix`)
    - [x] Importer les 3 fichiers Excel depuis `data/exports/`
    - [x] Créer les relations entre tables (modèle en étoile)
    - [x] **Page 1 — Executive Summary**
    - [x] **Page 2 — Analyse Fournisseurs**
    - [x] **Page 3 — Ruptures de Stock**
    - [x] **Page 4 — Alertes KPI**
    - [x] Rédiger `powerbi/README_powerbi.md`

### Phase 8 — Tests et Validation ✅
- [x] Tests unitaires (`tests/test_kpi_calculator.py`)
- [x] Lancer `uv run pytest tests/ -v` — Tous les tests passent

### Phase 9 — Documentation GitHub ✅
- [x] README.md principal (Showcase)
- [x] Rapport narratif (`reports/analyse_complete.md`)

---
*Projet terminé avec succès.*
