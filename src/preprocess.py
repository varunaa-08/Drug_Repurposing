def clean_ctd(df):
    return df[
        df["DirectEvidence"].notna() &
        (df["DirectEvidence"] != "")
    ]