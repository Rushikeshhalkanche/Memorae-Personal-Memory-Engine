import json
import pandas as pd

def load_events(path):

    with open(
        path,
        "r",
        encoding="utf8"
    ) as f:

        events=json.load(f)

    df=pd.DataFrame(events)

    df["timestamp"]=pd.to_datetime(
        df["timestamp"],
        utc=True
    )

    return df