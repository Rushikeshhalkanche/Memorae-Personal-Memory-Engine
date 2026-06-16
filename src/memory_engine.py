MEMORY_TYPES=[

"commitment",
"deadline",
"preference",
"project",
"noise"

]

def classify(text):

    t=text.lower()

    if (
        "due" in t
        or "deadline" in t
    ):
        return "deadline"

    if (
        "proposal" in t
        or "review" in t
    ):
        return "project"

    if (
        "prefer" in t
        or "likes" in t
    ):
        return "preference"

    if (
        "need" in t
        or "must" in t
    ):
        return "commitment"

    return "noise"


def build_memory(df):

    df["memory_type"]=(
        df.content
        .apply(
            classify
        )
    )

    return df