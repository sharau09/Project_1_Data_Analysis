def clean_data(df):
    """
    Perform basic data cleaning
    """
    # Remove duplicates
    df = df.drop_duplicates()

    # Convert gender to numeric
    df["gender"] = df["gender"].map({"M": 1, "F": 0})

    # Handle missing values (numeric)
    df = df.fillna(df.median(numeric_only=True))

    return df