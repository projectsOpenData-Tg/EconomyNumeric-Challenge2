"""Thème du tableau de bord : polices, couleurs et styles des composants partagés.

Palette reprise des figures du projet (rampe bleue pour les classes de priorité, ocre pour les communes où le mobile
money est seul, palette de statuts pour les étiquettes). Les couleurs de base sont dans .streamlit/config.toml.
"""
import streamlit as st

ENCRE, ENCRE2, DISCRET, FILET, FOND, CARTE = "#141413", "#3a3935", "#55534e", "#e2dfd6", "#f4f2ec", "#ffffff"
PRIORITE = {"haute": "#0d366b", "moyenne": "#3987e5", "faible": "#cde2fb", "non classée": "#b9b6ad"}
OCRE = "#eda100"
HORS_SELECTION = "#ebe8e0"
BLEUS = ["#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"]  # rampe séquentielle validée (analyse/cartes_06.py)
CATEGORIELLE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]  # palette catégorielle validée
# Les 8 teintes de la même palette, dans son ordre validé (écart CVD entre voisines ≥ 9,2) : une par pays de l’UEMOA.
CATEGORIELLE_8 = CATEGORIELLE + ["#008300", "#4a3aa7", "#e34948"]
# Même teinte, assez foncée pour du texte sur fond blanc (contraste ≥ 4,5:1) : #2a78d6 → #256abf (rampe bleue, pas 500) ;
# #e87ba4 → #bb537d (même teinte OKLab, clarté abaissée).
TEXTE_CATEGORIELLE = {"#2a78d6": "#256abf", "#e87ba4": "#bb537d", "#eb6834": "#cb4b0c", "#eda100": "#ab6300", "#e34948": "#d53b3c"}
# Une couleur par région, pour écrire son nom (tableaux, constats) : teintes de la palette catégorielle, en pas lisibles sur
# fond blanc (contraste ≥ 4,5:1). La couleur suit la région, jamais son rang (demande du 28/09/2026).
COULEUR_REGION = {"Grand Lomé": "#256abf", "Maritime hors Grand Lomé": "#008300", "Plateaux": "#ab6300",
                  "Centrale": "#4a3aa7", "Kara": "#cb4b0c", "Savanes": "#bb537d"}
DIMENSION = {"acces": "#eb6834", "maillage": "#1baf7a", "couverture": "#4a3aa7"}  # figures_08.py, D1/D2/D3
STATUT_O4_05 = {"desserte diversifiée": "#2a78d6", "desserte faible": "#eda100",
                "mobile money dominant": "#4a3aa7", "mobile money uniquement": "#e34948"}  # figures_07.py

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=IBM+Plex+Sans:wght@400;500;600&display=swap');
html, body, [class*="css"], .stMarkdown, .stText, button, input, label { font-family: 'IBM Plex Sans', system-ui, sans-serif; }
h1, h2, h3 { font-family: 'Fraunces', Georgia, serif !important; font-weight: 600 !important; letter-spacing: 0 !important; }
/* Espace entre la barre latérale et le contenu, et largeur du contenu : même configuration que le défi 1
   (theme.py, .block-container). Une largeur maximale fixe (1280px) laissait un vide symétrique des deux côtés
   sur un écran large, puisque le bloc restait centré dans l'espace libre à côté de la barre latérale : la
   largeur doit rester fluide (100 %), comme au défi 1, avec seulement un espacement latéral fixe. */
[data-testid="stMainBlockContainer"] { padding-top: 0.6rem; padding-bottom: 2rem; padding-left: 1.5rem !important;
  padding-right: 1.5rem !important; max-width: 100% !important; }
/* En-tête de Streamlit : transparent, superposé à notre barre du haut (même solution que le tableau de bord
   AdministrationTerritorialMobilite-defi2). Opaque, il masquait le haut de la barre dès que Streamlit Cloud y place ses
   boutons (Fork, GitHub, Share). Seuls ses boutons captent les clics, pas sa surface vide. */
[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stHeader"], [data-testid="stHeader"] * { pointer-events: none !important; }
[data-testid="stHeader"] :is(button, a), [data-testid="stHeader"] :is(button, a) * { pointer-events: auto !important; }
/* Boutons de la plateforme présents : la barre descend sous l'en-tête, à toutes les largeurs. Leur réserver une marge à
   droite de la barre, comme dans l'autre projet, écraserait FR, EN et le logo. */
body:has([data-testid="stHeader"] [data-testid="stToolbarActions"] button) [data-testid="stMainBlockContainer"] { padding-top: 3.75rem; }
/* Barre latérale repliée : le logo et le bouton qui la rouvre occupent le coin haut gauche ; la barre du haut descend */
body:has([data-testid="stExpandSidebarButton"]) [data-testid="stMainBlockContainer"] { padding-top: 3.75rem; }
[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] span { font-size: 0.93rem; }
[data-testid="stSidebarHeader"] img { height: 2.6rem !important; max-width: 100% !important; }
[data-testid="stSidebar"] [data-testid="stNavSectionHeader"] { text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.72rem; color: #9fb2c6; }
.marque { display: flex; gap: 12px; align-items: center; padding: 4px 0 12px; }
.marque-titre { font-family: 'Fraunces', Georgia, serif; font-size: 1.12rem; font-weight: 600; color: #ffffff; }
.marque-sous-titre { font-size: 0.78rem; color: #c9d4e0; }
.ariane { font-size: 0.85rem; color: #55534e; margin-bottom: 0.4rem; }
.ariane b { color: #141413; }
.surtitre { font-size: 0.78rem; letter-spacing: 0.08em; text-transform: uppercase; color: #0d366b; font-weight: 600; }
.question { font-family: 'Fraunces', Georgia, serif; font-size: 2.6rem; font-weight: 600; line-height: 1.1; margin: 0.2rem 0 0.5rem; color: #141413; }
.reponse { font-size: 1.05rem; line-height: 1.5; color: #3a3935; max-width: 880px; margin-bottom: 0.6rem; }
.filtres-actifs { font-size: 0.85rem; color: #3a3935; background: #ffffff; border: 1px solid #e2dfd6; border-radius: 10px; padding: 8px 12px; margin-bottom: 0.6rem; }
.groupe { font-size: 0.82rem; font-weight: 600; color: #55534e; margin: 0.6rem 0 0.4rem; }
.kpi-grille { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 12px; margin-bottom: 6px; }
.kpi { background: #ffffff; border: 1px solid #e2dfd6; border-radius: 14px; padding: 16px 18px; display: flex; flex-direction: column; gap: 6px; box-sizing: border-box;
       position: relative; overflow: hidden; transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease; }
/* Survol des cartes de synthèse : la carte se soulève, s'entoure d'un halo jaune clair et un reflet la traverse */
.kpi::after { content: ""; position: absolute; top: 0; left: -80%; width: 50%; height: 100%; pointer-events: none;
              background: linear-gradient(115deg, transparent, rgba(252, 229, 136, 0.45), transparent); transform: skewX(-20deg); }
.kpi:hover { transform: translateY(-3px); border-color: #fce588; box-shadow: 0 0 0 3px rgba(252, 229, 136, 0.35), 0 10px 24px rgba(13, 54, 107, 0.12); }
.kpi:hover::after { left: 130%; transition: left 0.8s ease; }
@media (prefers-reduced-motion: reduce) { .kpi, .kpi:hover { transform: none; transition: none; } .kpi::after { display: none; } }
.kpi-tete { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; min-height: 2.5rem; }
.kpi-libelle { font-size: 0.76rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.02em; line-height: 1.35; color: #0d366b; }
.kpi-valeur { font-family: 'Fraunces', Georgia, serif; font-size: 2.2rem; font-weight: 600; line-height: 1.1; color: #141413; }
.kpi-unite { font-family: 'IBM Plex Sans', system-ui, sans-serif; font-size: 1.05rem; font-weight: 600; margin-left: 6px; }
.kpi-phrase { font-size: 0.95rem; font-weight: 600; line-height: 1.4; color: #141413; }
.kpi-contexte { font-size: 0.84rem; line-height: 1.45; color: #3a3935; }
.kpi-reserve { font-size: 0.78rem; line-height: 1.4; color: #55534e; border-top: 1px solid #efece4; padding-top: 7px; margin-top: auto; }
.etiquette { font-size: 0.74rem; font-weight: 600; padding: 3px 8px; border-radius: 999px; white-space: nowrap; }
.etiquette.alerte { background: #fdf0d2; color: #6b4700; }
.etiquette.ok { background: #e3eefb; color: #0d366b; }
.etiquette.critique { background: #fbe3e2; color: #8a1c1b; }
.etiquette.neutre { background: #efece4; color: #3a3935; }
.etiquette.national { background: #efece4; color: #55534e; font-weight: 500; }
/* Page Recommandations : cartes sur fond blanc, coins arrondis, ombre légère ; une couleur par type d'étiquette */
div[class*="st-key-carte_reco_"] { background: #ffffff; border: 1px solid #e2dfd6 !important; border-radius: 18px !important; padding: 18px 20px !important;
  box-shadow: 0 1px 6px rgba(13, 54, 107, 0.06); transition: transform 0.25s ease, box-shadow 0.25s ease; }
div[class*="st-key-carte_reco_"]:hover { transform: translateY(-4px); box-shadow: 0 12px 28px rgba(13, 54, 107, 0.14); }
@media (prefers-reduced-motion: reduce) { div[class*="st-key-carte_reco_"], div[class*="st-key-carte_reco_"]:hover { transform: none; transition: none; } }
.reco-meta { margin-top: 10px; padding-bottom: 8px; }
.reco-theme { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; }
.reco-pastille { width: 34px; height: 34px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; font-size: 1.1rem; flex-shrink: 0; }
.reco-theme-lib { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; }
.theme-formels .reco-pastille { background: #e3eefb; } .theme-formels .reco-theme-lib { color: #1c5cab; }
.theme-mm .reco-pastille { background: #fde8dd; } .theme-mm .reco-theme-lib { color: #b4451a; }
.theme-couverture .reco-pastille { background: #e2f4ec; } .theme-couverture .reco-theme-lib { color: #11613f; }
.theme-fibre .reco-pastille { background: #ece9fb; } .theme-fibre .reco-theme-lib { color: #4a3aa7; }
.theme-prix .reco-pastille { background: #fbe4f0; } .theme-prix .reco-theme-lib { color: #a3246b; }
.theme-competences .reco-pastille { background: #fdf0d2; } .theme-competences .reco-theme-lib { color: #6b4700; }
.theme-investissement .reco-pastille { background: #dff3f6; } .theme-investissement .reco-theme-lib { color: #0e6475; }
.etiquette.reco-priorite { background: #fdf0d2; color: #6b4700; }
.etiquette.reco-nature { background: #ece9fb; color: #4a3aa7; }
.etiquette.reco-horizon { background: #e2f4ec; color: #11613f; }
.bloc-titre { font-family: 'Fraunces', Georgia, serif; font-size: 1.3rem; font-weight: 600; color: #141413; margin-bottom: 0.2rem; }
.bloc-sous-titre { font-size: 0.86rem; color: #55534e; line-height: 1.45; margin-bottom: 0.4rem; }
.constat { background: #e8f0fb; border: 1px solid #c7d8f0; border-radius: 14px; padding: 16px 18px; margin-bottom: 14px; }
.constat-titre, .limite-titre, .synthese-titre { font-size: 0.78rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; }
.constat-titre { color: #0d366b; }
.constat-texte { font-size: 0.95rem; line-height: 1.5; color: #141413; margin-top: 4px; }
.ecarts { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 12px; }
.ecarts li { display: flex; gap: 12px; font-size: 0.92rem; line-height: 1.5; }
.ecarts .num { font-family: 'Fraunces', Georgia, serif; font-size: 1.1rem; font-weight: 600; color: #0d366b; width: 16px; flex-shrink: 0; }
.action { padding: 10px 0; border-bottom: 1px solid #efece4; }
.action:last-child { border-bottom: 0; }
.action-titre { font-size: 0.92rem; font-weight: 600; line-height: 1.45; margin-bottom: 6px; }
.action-meta { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; font-size: 0.82rem; color: #55534e; }
.synthese { background: #ffffff; border: 1px solid #e2dfd6; border-radius: 14px; padding: 20px 24px; display: grid; grid-template-columns: 280px 1fr; gap: 26px; align-items: center; margin-top: 8px; }
.synthese-titre { color: #55534e; }
.synthese-chiffre { font-family: 'Fraunces', Georgia, serif; font-size: 2.6rem; font-weight: 600; color: #0d366b; line-height: 1.05; margin: 4px 0; }
.synthese-legende { font-size: 0.88rem; line-height: 1.45; }
.synthese ul { margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 8px; font-size: 0.92rem; line-height: 1.5; }
.limite { background: #fdf3d7; border: 1px solid #ecd28f; border-radius: 14px; padding: 14px 18px; margin-top: 14px; }
.limite-titre { color: #6b4700; }
.limite-texte { font-size: 0.9rem; line-height: 1.5; color: #3a2a00; margin-top: 4px; }
.limite.discret { background: transparent; border: 0; border-top: 1px solid #e2dfd6; border-radius: 0; padding: 12px 0 0; margin-top: 18px; }
.limite.discret .limite-titre { color: #55534e; }
.limite.discret .limite-texte { font-size: 0.86rem; color: #55534e; }
.pied { font-size: 0.8rem; color: #55534e; margin-top: 18px; }
.legende { display: flex; flex-direction: column; gap: 10px; font-size: 0.86rem; line-height: 1.4; }
.legende .ligne { display: flex; gap: 10px; align-items: flex-start; }
.legende .pastille { width: 15px; height: 15px; border-radius: 4px; flex-shrink: 0; margin-top: 2px; box-sizing: border-box; }

/* Barre du haut (section 3.3) : armoiries + ministère · nom du projet · langue + logo Togo AI Lab */
.topbar-ligne { display: flex; align-items: center; gap: 10px; }
.armoiries { height: 38px; width: auto; flex-shrink: 0; }
.armoiries-repli { font-size: 1.4rem; flex-shrink: 0; }
.topbar-ministere { font-size: 0.76rem; color: #3a3935; line-height: 1.3; }
.topbar-centre { text-align: center; }
.topbar-titre { font-family: 'Fraunces', Georgia, serif; font-size: 1.2rem; font-weight: 600; color: #0d366b; }
.topbar-sous-titre { font-size: 0.76rem; color: #55534e; font-style: italic; margin-top: 1px; }
/* Carte du logo Togo AI Lab : même configuration que le défi 1 (bordure or, fond blanc, ombre légère) —
   repris de EconomyNumeric-Challenge-1/dashboard/theme.py (.ai-lab-logo-card). */
.ai-lab-logo-carte { display: inline-flex; align-items: center; justify-content: center; background: #ffffff;
  border: 2px solid #ffce00; border-radius: 12px; padding: 7px 12px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08); height: 56px; }
.ai-lab-logo-carte img { height: 40px; width: auto; max-width: 140px; object-fit: contain; }
.ai-lab-logo-repli { font-size: 0.55rem; font-weight: 700; color: #dc2626; line-height: 1.2; text-align: center; }
/* Pied de page : même configuration que le défi 1 (carte centrée, ombre légère) — repris de
   EconomyNumeric-Challenge-1/dashboard/theme.py, avec notre propre palette (section 3.3). */
.pied-identite { background: #ffffff; border: 1px solid #e2dfd6; border-radius: 12px; padding: 16px 24px;
  margin-top: 20px; text-align: center; box-shadow: 0 1px 4px rgba(13, 54, 107, 0.06); }
.pied-identite-titre { font-size: 0.92rem; font-weight: 800; color: #0d366b; line-height: 1.4; }
.pied-identite-sous-titre { font-size: 0.78rem; color: #55534e; margin-top: 4px; line-height: 1.5; }
/* Fond blanc pour distinguer la barre du haut du fond crème de la page, comme le défi 1 (.st-key-bande_officielle,
   fond blanc, ombre légère au lieu d'un simple filet). Hauteur minimale généreuse et alignement vertical centré
   des trois colonnes (pas un ajustement au pixel près) : le sous-titre et la carte du logo Togo AI Lab (56px) ne
   doivent jamais toucher le bord de la barre, même si une police de repli change légèrement la hauteur du texte. */
[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-topbar) { margin-bottom: 0.8rem; }
div.st-key-topbar { background: #ffffff; min-height: 92px; padding: 16px 22px; box-shadow: 0 1px 8px rgba(13, 54, 107, 0.08);
  margin-bottom: 0.6rem; box-sizing: border-box; border: 1px solid #e2dfd6; border-radius: 18px; }
div.st-key-topbar [data-testid="stHorizontalBlock"] { align-items: center; }
div.st-key-topbar_droite { display: flex; align-items: center; justify-content: flex-end; gap: 8px; }
div.st-key-topbar_droite button { padding: 0.15rem 0.55rem !important; min-height: 1.6rem !important; }

/* Bouton d'ouverture/fermeture de la barre latérale : toujours visible (pas seulement au survol), bordure jaune clair */
[data-testid="stSidebarCollapseButton"], [data-testid="stExpandSidebarButton"] { display: flex !important; visibility: visible !important; opacity: 1 !important; }
[data-testid="stSidebarCollapseButton"] button, [data-testid="stExpandSidebarButton"] { background: transparent !important; border: 1.5px solid #fce588 !important; border-radius: 8px !important; }
[data-testid="stSidebarCollapseButton"] button:hover, [data-testid="stExpandSidebarButton"]:hover { background: rgba(252, 229, 136, 0.15) !important; }

/* Onglet actif de la barre latérale (page ouverte) : bordure arrondie jaune clair */
[data-testid="stSidebarNavLink"] { border: 1.5px solid transparent; border-radius: 8px; }
[data-testid="stSidebarNavLink"][aria-current="page"] { border-color: #fce588 !important; }

/* Filtres de la barre latérale : titres de section (Région, Maille, Priorité, Milieu) en majuscules jaune clair, distincts des choix */
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { text-transform: uppercase; letter-spacing: 0.07em; font-size: 0.74rem !important;
  font-weight: 700; color: #fce588 !important; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] { margin-top: 0.5rem; }

/* Graphiques et cartes sur fond blanc, pour les distinguer du fond de la page */
[data-testid="stPlotlyChart"] { background: #ffffff; border-radius: 10px; }
/* Sous-onglets d'une page, en pastilles sur une barre blanche (demande du 27/09/2026, sur le modèle de l'image jointe ;
   même principe que les onglets du défi 1, theme.py). Streamlit 1.61 construit ses onglets avec React Aria, plus avec
   BaseWeb : la barre est [role="tablist"], chaque onglet [data-testid="stTab"], le soulignement de l'onglet actif
   .react-aria-SelectionIndicator (masqué). Les pastilles se partagent toute la largeur de la barre, texte centré
   (28/09/2026), et passent à la ligne sur un écran étroit plutôt que de défiler. */
.stTabs [role="tablist"] { gap: 4px; background: #ffffff; padding: 6px; border-radius: 12px; border: 1px solid #e2dfd6;
  box-shadow: 0 1px 4px rgba(13,54,107,0.06); flex-wrap: wrap; }
.stTabs [data-testid="stTab"] { border-radius: 8px; padding: 7px 15px; height: auto; margin: 0; flex: 1 1 auto; justify-content: center; text-align: center; }
.stTabs [data-testid="stTab"] p { font-size: 0.9rem; font-weight: 600; color: #55534e; }
.stTabs [data-testid="stTab"]:hover { background: #e8f0fb; }
.stTabs [data-testid="stTab"]:hover p { color: #0d366b; }
.stTabs [data-testid="stTab"][aria-selected="true"] { background: #0d366b !important; }
.stTabs [data-testid="stTab"][aria-selected="true"] p { color: #ffffff !important; }
.stTabs .react-aria-SelectionIndicator { display: none; }
.onglets-aide { font-size: 0.84rem; font-weight: 600; color: #3a3935; margin: 0.8rem 0 0.3rem; }
.onglets-repere { font-size: 0.82rem; font-style: italic; color: #55534e; margin: 0.1rem 0 0.4rem; }
.periodes { display: flex; flex-direction: column; gap: 10px; font-size: 0.92rem; line-height: 1.45; }
.periodes b { color: #141413; }
.note-graphique { font-size: 0.875rem; line-height: 1.5; color: #0d366b; margin: 0.2rem 0 0.6rem; }
.note-graphique.forte { font-weight: 700; }
</style>
"""


def appliquer_theme():
    st.markdown(CSS, unsafe_allow_html=True)
