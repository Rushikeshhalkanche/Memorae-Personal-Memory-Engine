from datetime import datetime

NOW = datetime.fromisoformat(
    "2026-04-13T03:00:00+00:00"
)


def build(df):

    scored=[]

    for _, r in df.iterrows():

        age = (
            NOW
            -
            r.timestamp
        ).days

        recency = max(
            0,
            15-age
        )

        signal = (
            int(r.signal)
        )

        final_score = (
            signal
            +
            recency
        )

        scored.append(
            {
                "score":final_score,
                "row":r
            }
        )

    scored = sorted(

        scored,

        key=lambda x:
        x["score"],

        reverse=True
    )

    return [

        x["row"]

        for x

        in scored[:20]

    ]