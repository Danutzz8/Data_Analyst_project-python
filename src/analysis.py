def moving_average(df, column: str, window: int = 20):
    df[f"{column}_ma{window}"] = df[column].rolling(window=window).mean()
    return df
