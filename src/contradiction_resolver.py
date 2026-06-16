def resolve(df):

    rows=[]

    seen=[]

    for _,r in (
        df
        .sort_values(
            "timestamp"
        )
        .iterrows()
    ):

        txt=(
            r.content
            .lower()
        )

        if (
            "ignore my earlier"
            in txt
        ):

            continue

        if txt not in seen:

            rows.append(r)

            seen.append(txt)

    return rows