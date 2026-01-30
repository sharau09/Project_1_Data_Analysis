import matplotlib.pyplot as plt
import seaborn as sns

def plot_distribution(df, column, save_path):
    """
    Plot distribution of a feature
    """
    plt.figure(figsize=(6, 4))
    sns.histplot(df[column], kde=True)
    plt.title(f"Distribution of {column}")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()