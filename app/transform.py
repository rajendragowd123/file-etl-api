class EtlError(Exception):
    pass


def _trim(value):
    if isinstance(value, str):
        return value.strip()
    return value

def clean_dataframe(df):
    rows_read = len(df)
    df = df.copy()

    df.columns = [
        str(name).strip().lower().replace(" ", "_") for name in df.columns
    ]

    df = df.dropna(how="all")
    rows_after_empty = len(df)

    for column in df.columns:
        df[column] = df[column].map(_trim)

    df = df.drop_duplicates()

    if df.empty:
        raise EtlError("file has no data rows")

    summary = {
        "rows_read": rows_read,
        "empty_rows_removed": rows_read - rows_after_empty,
        "duplicates_removed": rows_after_empty - len(df),
        "rows_kept": len(df),
        "columns": list(df.columns),
    }
    return df.reset_index(drop=True), summary