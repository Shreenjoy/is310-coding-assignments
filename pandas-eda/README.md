# Exploring and Visualizing Culture

Shreenjoy (Joy) Sengupta | IS310 Fall 2026

## What's here

- `national_parks_visits_eda.ipynb`: the notebook
- `US-National-Parks_RecreationVisits_1979-2024.csv`: the dataset, downloaded from the [Responsible Datasets in Context GitHub repo](https://github.com/melaniewalsh/responsible-datasets-in-context/tree/main/datasets/national-parks)
- `visits_by_region_chart.html`: the interactive chart, saved by the notebook. Open it in a browser, since GitHub doesn't run Altair charts.

## The dataset

U.S. National Park Visit Data (1979-2024) from [Responsible Datasets in Context](https://www.responsible-datasets-in-context.com/posts/np-data/index.html). One row is one park in one year, with the number of recreation visits the National Park Service counted. It covers the current 63 national parks.

## What the notebook does

1. Loads the CSV into a pandas DataFrame
2. Looks at its shape and contents with `head()`, `shape`, `info()`, `describe()`, `value_counts()` and `nunique()`
3. Uses `groupby` to find which parks start after 1979 and which years record 0 visits
4. Sums visits by region and year, then makes an Altair line chart with tooltips and a clickable legend that highlights one region
5. Ends with what I noticed: the 2020 COVID drop, how much Intermountain and Great Smoky Mountains dominate, and how every park is listed under its current name even for years before it became a national park

## How to run it

From the repo root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pandas altair jupyter
cd pandas-eda
jupyter notebook national_parks_visits_eda.ipynb
```

Then run all cells. The `.venv` folder is gitignored.

## AI use

I used Claude to write the notebook and this README. See `ai-chat-log.md`.
