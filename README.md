# Customer Data Analysis Project

An end-to-end exploratory data analysis project using Python, Pandas, and Matplotlib. The workflow loads a dataset, cleans the records, explores distributions and relationships, and exports visual summaries.

## Project workflow

1. Load the source dataset.
2. Inspect columns, data types, missing values, and duplicates.
3. Clean and prepare the data.
4. Perform univariate and multivariate exploratory analysis.
5. Generate visualizations and a written summary.

## Repository contents

| File | Purpose |
|---|---|
| `dataset.csv` | Input dataset |
| `data_loader.py` | Dataset loading |
| `data_cleaning.py` | Data cleaning |
| `eda.py` | Exploratory analysis |
| `multivariate_analysis.py` | Relationship analysis |
| `visualization.py` | Charts and plots |
| `main.py` | Main workflow |
| `cleaned_data.csv` | Cleaned output |
| `summary.txt` | Analysis summary |

## Requirements

- Python 3.9+
- pandas
- numpy
- matplotlib
- seaborn

## Run locally

```bash
git clone https://github.com/sharau09/Project_1_Data_Analysis.git
cd Project_1_Data_Analysis
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and run:

```bash
pip install -r requirements.txt
python main.py
```

## Outputs

The repository includes cleaned data, distribution and correlation visualizations, and a text summary. Review these outputs alongside the source code to understand the findings.

## Author

Sharau Jagtap · MCA Data Science
[GitHub profile](https://github.com/sharau09)
