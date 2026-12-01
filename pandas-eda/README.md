# Governors' entry ages: Pandas EDA and Altair

**Min Kim · IS310 · Exploring and Visualizing Culture**

`GovernorsEntryAgeEDA.ipynb` explores the Historical Dataset of U.S. Governors and asks how recorded age at first taking office differs across 25-year entry cohorts. It includes a Pandas overview (`head`, `shape`, `info`, `describe`, and `value_counts`), a missing-data audit, duplicate inspection, a cohort summary, and an Altair chart with hover tooltips. The saved notebook includes executed outputs.

## Open and run

Use Python 3.11 or newer (required by the pinned Pandas, Altair, and IPython kernel versions). From the repository root, create the course environment if you do not already have it, activate it, and install the requirements:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r pandas-eda/requirements.txt
```

On Windows PowerShell, use `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the first two lines. Open the notebook in VS Code with the Python and Jupyter extensions, select the course `.venv` as the kernel, and choose **Run All**. No network is needed to load the included CSV. The last cell writes a cohort CSV and an HTML chart. Run with the repository root or `pandas-eda` as the working directory.

GitHub may display the notebook's tables while omitting interactive chart output. Open `governor_age_chart.html` locally in a browser to use the tooltips; the HTML includes its rendering libraries and data, so no server is required. Hover over a dot or vertical bar to see its cohort, count, median, and quartiles.

## Source and transformations

The [Responsible Datasets in Context essay](https://www.responsible-datasets-in-context.com/posts/gubernatorial-bios/) links to the [source CSV](https://raw.githubusercontent.com/melaniewalsh/responsible-datasets-in-context/main/datasets/gubernatorial-bios/gubernatorial_bios_final.csv). The snapshot was downloaded November 30, 2026, and is preserved unchanged as `data/gubernatorial_bios_final.csv`. It contains 2,486 rows, 19 substantive columns plus a saved row index, and 55 states/territories. Its first-year values span 1775–2025, not the date of download. The notebook prints a SHA-256 checksum for reproducibility.

The working copy drops the exported index column. Two extra records are removed using state/territory, name, birth date, and first year as a combined key, leaving 2,484 records. This retains different people with the same name. The 18–100 age/year check excludes no rows. Ages are grouped by first year into 25-year bins. The chart excludes the incomplete 2025–2049 bin (12 entries in 2025), leaving 2,472 records across ten bins. No missing ages are filled, no birth dates are corrected, and the original dataset is not overwritten.

The chart's vertical bars are interquartile ranges, **not confidence intervals**. The notebook also compares medians before and after removing duplicate keys. Only the 1800–1824 median changes (47 to 47.5).

## Main observation and limits

Median entry age is 56 for the 2000–2024 cohort, versus 47 for 1950–1974, but earlier cohorts do not follow a steady increase. The middle half of ages is shown to make dispersion visible. This measures recorded entrants, not all governors serving in each year, election outcomes, political effectiveness, or public representation. The original authors document biographical errors and uneven school coverage; a complete age field can still contain mistakes. States and territories have different histories and are not equally weighted by population. The notebook discusses these limitations and avoids causal claims.

## Files and verification

- `GovernorsEntryAgeEDA.ipynb`: executed notebook, including explanations and chart.
- `data/gubernatorial_bios_final.csv`: unchanged original snapshot.
- `governor_age_cohorts.csv`: derived summary, including the excluded 2025 partial bin.
- `governor_age_chart.html`: standalone Altair chart with tooltips.
- `requirements.txt`: direct notebook/runtime dependencies pinned to tested versions.

The notebook was executed from top to bottom in the course environment. Outputs were checked for errors, cohort counts were reconciled to retained records, and the Altair chart was rendered for visual inspection. No virtual environment is included.

## Attribution and AI use

White, Sydney, Theo Serlin, Neel Gupta, and Kenneth Scheve. 2026. “A Historical Dataset of U.S. Governors.” Edited by Melanie Walsh, Anna Preus, Amardeep Singh, Sylvia Fernandez, and Miriam Posner. *Responsible Datasets in Context*, February 1. https://www.responsible-datasets-in-context.com/posts/gubernatorial-bios/. The dataset is licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

OpenAI Codex assisted with the notebook, analysis, chart, testing, and explanatory writing. All reported numbers were computed from the downloaded CSV.
