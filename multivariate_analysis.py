import matplotlib.pyplot as plt
import seaborn as sns

def correlation_heatmap(df, save_path):
    """
    Generate correlation heatmap
    """
    corr = df.corr()

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()