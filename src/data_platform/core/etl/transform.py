
def run_transform(df):
    df["amount"] = df["amount"].astype(float)
    df["created_at"] = df["created_at"]
    return df