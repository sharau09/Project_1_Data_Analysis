import os
from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.eda import perform_eda
from src.multivariate_analysis import correlation_heatmap
from src.visualization import plot_distribution

# Paths
RAW_DATA_PATH = "data/raw/dataset.csv"
CLEAN_DATA_PATH = "data/processed/cleaned_data.csv"
FIGURES_PATH = "outputs/figures/"
REPORT_PATH = "outputs/reports/summary.txt"

# Create folders if not exist
os.makedirs(FIGURES_PATH, exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# Load data
df = load_data(RAW_DATA_PATH)

# Clean data
df_clean = clean_data(df)

# Save cleaned data
df_clean.to_csv(CLEAN_DATA_PATH, index=False)

# Perform EDA
eda_results = perform_eda(df_clean)

# Save EDA report
with open(REPORT_PATH, "w") as f:
    f.write("EDA SUMMARY\n")
    f.write("====================\n")
    for key, value in eda_results.items():
        f.write(f"{key}: {value}\n\n")

# Multivariate Analysis
correlation_heatmap(df_clean, FIGURES_PATH + "correlation_heatmap.png")

# Visualization
plot_distribution(df_clean, "age", FIGURES_PATH + "age_distribution.png")

print("✅ Data Analysis Project Completed Successfully!")