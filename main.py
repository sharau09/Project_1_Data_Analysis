from pathlib import Path
from data_loader import load_data
from data_cleaning import clean_data
from eda import perform_eda
from multivariate_analysis import correlation_heatmap
from visualization import plot_distribution

ROOT = Path(__file__).resolve().parent
RAW_DATA_PATH = ROOT / 'dataset.csv'
OUTPUTS = ROOT / 'outputs'
CLEAN_DATA_PATH = OUTPUTS / 'data' / 'cleaned_data.csv'
FIGURES_PATH = OUTPUTS / 'figures'
REPORT_PATH = OUTPUTS / 'reports' / 'summary.txt'

def main():
    for folder in (CLEAN_DATA_PATH.parent, FIGURES_PATH, REPORT_PATH.parent):
        folder.mkdir(parents=True, exist_ok=True)
    if not RAW_DATA_PATH.is_file():
        raise FileNotFoundError(f'Dataset not found: {RAW_DATA_PATH}')
    cleaned = clean_data(load_data(str(RAW_DATA_PATH)))
    cleaned.to_csv(CLEAN_DATA_PATH, index=False)
    results = perform_eda(cleaned)
    with REPORT_PATH.open('w', encoding='utf-8') as report:
        report.write('EDA SUMMARY\n============\n')
        for key, value in results.items():
            report.write(f'{key}: {value}\n\n')
    correlation_heatmap(cleaned, str(FIGURES_PATH / 'correlation_heatmap.png'))
    if 'age' in cleaned.columns:
        plot_distribution(cleaned, 'age', str(FIGURES_PATH / 'age_distribution.png'))
    print(f'Analysis complete. Outputs saved to {OUTPUTS}')

if __name__ == '__main__':
    main()
