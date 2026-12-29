import json


def dataframe_to_records(df):
    return json.loads(df.to_json(orient="records", date_format="iso"))