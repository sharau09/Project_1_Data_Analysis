# Customer Dataset — Exploratory Data Analysis

A modular Python and Pandas project that takes a customer CSV through basic cleaning, descriptive analysis and visual exploration. It demonstrates a repeatable workflow from raw data to cleaned data, summary statistics and figures.

## Workflow
1. Load `dataset.csv` from the repository root.
2. Remove duplicate rows and handle numeric missing values.
3. Encode the gender field where present.
4. Calculate descriptive statistics and explore feature relationships.
5. Save a cleaned dataset, text summary, correlation heatmap and age-distribution plot (when age is available).

## Run locally
```bash
git clone https://github.com/sharau09/Project_1_Data_Analysis.git
cd Project_1_Data_Analysis
python -m venv .venv
```
Activate the environment, then:
```bash
pip install -r requirements.txt
python main.py
```
Generated files are written under `outputs/data/`, `outputs/figures/` and `outputs/reports/`.

## Modules
- `data_loader.py` — source data loading.
- `data_cleaning.py` — duplicate handling, missing values and categorical preparation.
- `eda.py` — descriptive statistics and univariate analysis.
- `multivariate_analysis.py` — correlation analysis.
- `visualization.py` — distribution plots.
- `main.py` — pipeline orchestration.

## Tech
Python · Pandas · NumPy · Matplotlib · Seaborn

## Interpretation
Findings describe this dataset only. Correlation does not establish causation, and imputation or encoding choices can affect analysis. Review source-column definitions before interpreting results and never publish identifiable customer data.

## Author
**Sharau Jagtap** · [GitHub](https://github.com/sharau09)
