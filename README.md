# Togo Digital & Financial Inclusion — Data Challenge, Digital Economy, Challenge 2

Mobile phones are now everywhere in Togo, but fewer than 4 people in 10 use the Internet, and financial branches remain
concentrated in the cities. This project measures digital adoption and the role of mobile money in financial inclusion,
territory by territory, and turns the findings into quantified recommendations for the least-served territories.

The main deliverable is an 11-page **bilingual Streamlit dashboard (French, English)** built on precomputed tables: it
presents the analyses and recalculates nothing. The only exception is the weights of the priority score, which readers can
adjust; the formula is the same as in the prioritization document.

Live project:

```properties
URL='https://togo-econum-finance-defi2-5d98fee2ba7c.herokuapp.com'

URL2='https://togo-numeric-finance-defi2.streamlit.app/'
```

## Running the dashboard

```bash
pip install -r requirements-runtime.txt
streamlit run dashboard/app.py          # from the repository root
```

Or in a container:

```bash
docker build -t togo-econum-defi2 .
docker run -p 8501:8501 togo-econum-defi2      # then http://localhost:8501
```

## The 11 pages

| Group       | Page                                | Question                                                                                      |
| ----------- | ----------------------------------- | --------------------------------------------------------------------------------------------- |
| Main        | National overview                   | Where do digital access and financial inclusion stand in Togo?                                |
| Analysis    | Internet use (objective 1)          | Is usage growing, and at what price?                                                          |
|             | Telecom market (objective 2)        | Who leads the market, and are they still investing?                                           |
|             | Financial services (objective 3)    | Where are the financial institutions?                                                         |
|             | Population and services (objective 4) | How many inhabitants per service point, and where is mobile money the only option?          |
|             | Map                                 | What does each commune look like?                                                             |
| Action      | Priorities (objective 5)            | Which territories should come first?                                                          |
|             | Diagnosis                           | Why these territories?                                                                        |
|             | Recommendations                     | What action should be taken?                                                                  |
|             | Estimates and projections           | Where is Togo heading if action is taken, and if nothing changes?                             |
| Methodology | Sources and method                  | The challenge data, the role of external sources, the 27 indicators, the conventions          |

Each analysis page is divided into sub-tabs (an overview, then one view per analysis), states its main finding and its
limitation, and follows the sidebar filters (region, commune or prefecture scale, priority, area type).

## The approach, document by document

The documents are written in French.

| Document                                          | Step                                                                                             |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `01_problem_definition.md`                        | the problem, the 5 objectives, the order in which they are addressed                             |
| `02_decision_matrix.*`                            | the decision matrix: indicators, classification rules and thresholds, set before any calculation |
| `03_data_understanding.md`                        | the 6 challenge datasets, their gaps, the additional sources                                     |
| `04_data_Preparation.md`                          | data preparation: territorial reference table, population, service points, time series           |
| `05_data_analysis.md`                             | exploration: services, population, national series, disparities, contradictions                  |
| `06_data_spatial_analysis.md`                     | spatial analysis: maps, neighbourhoods, distances                                                |
| `07_indicators.md`                                | the 27 indicators for objectives 1 to 4, with their classes and limitations                      |
| `08_prioritization.md`                            | the priority score of the 39 prefectures and its robustness                                      |
| `09_diagnostic.md`                                | the diagnosis of the 10 priority prefectures and the 25 flagged communes                         |
| `10_recommendations.md`                           | 12 quantified recommendations, their order, the parties responsible, target monitoring           |
| `presentation/Togo-Economie-Numerique-Defi2.pptx` | the presentation of the results, for decision-makers                                             |

## Repository layout

```
dashboard/          dashboard (app.py, pages in views/, components, dictionary for both languages)
prep/               data preparation (python prep/executer_tout.py) → data/interim/, data/processed/
analyse/            analyses and figures (p05 to p10, figures_*, cartes_06) → data/analysis/
data/raw/           challenge datasets and additional sources (without the World Bank microdata)
data/processed/     prepared tables and administrative boundaries (data/processed/geo/)
data/interim/       intermediate tables and preparation log
data/analysis/      tables and figures for documents 05 to 10 — what the dashboard reads
presentation/       PowerPoint presentation and submission archives (.zip)
tests/              smoke test: 11 pages and all their tabs, in both languages
scripts/            presentation generation, dependency check, archive build
```

**Raw data** (`data/raw/`): the challenge datasets and the additional sources are included in the repository, except for the
World Bank survey microdata (EHCVM, Findex), which were obtained under conditions and cannot be redistributed. All sources
are listed (URL, date, checksum, objectives served) in `03_data_understanding.md`, section 12. Rerunning the full
preparation and the analyses requires requesting the microdata from the World Bank; the dashboard itself does not need any
raw data.

## Testing

```bash
pip install -r requirements.txt
pytest                                  # from the repository root
```

The tests render every page and every sub-tab, in French and in English. They fail if any of them raises an error, if an
acronym, a source name or an internal code appears outside the Sources and method page, or if a table read by the dashboard
is missing.

## License

MIT (see `LICENSE`). Coat of arms of the Togolese Republic: rendering by Edem Fiadjoe, Wikimedia Commons, CC BY-SA 4.0.
