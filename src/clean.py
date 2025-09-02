def clean_stock_data(df):
    df = df.dropna()
    df.columns = [col.lower().replace(" ", "_") for col in df.columns]
    return df
