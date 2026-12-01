# Customer Data Analysis Project

An exploratory data analysis project using Python and Pandas. It loads the included customer dataset, removes duplicate rows, encodes the gender field, fills numeric missing values with medians, and generates distribution and correlation outputs.

## Repository layout
The input file is `dataset.csv` in the repository root. The Python modules (`data_loader.py`, `data_cleaning.py`, `eda.py`, `multivariate_analysis.py`, `visualization.py`) and `main.py` are also in the root directory.

Generated files are written under `outputs/data/`, `outputs/figures/` and `outputs/reports/`.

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

## Notes
This is a small academic EDA example, not a production data-quality framework. Review the source dataset and generated summary before interpreting correlations. The cleaning module expects the dataset to include the columns referenced by its analysis code (including `gender` and `age`).

## Stack
Python · Pandas · NumPy · Matplotlib · Seaborn

## Author
**Sharau Jagtap** · [GitHub](https://github.com/sharau09)
