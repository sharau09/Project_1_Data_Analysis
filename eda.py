def perform_eda(df):
    """
    Perform basic exploratory data analysis
    """
    eda_results = {
        "shape": df.shape,
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "summary_statistics": df.describe().to_dict()
    }
    return eda_results