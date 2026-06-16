import re

ACTION_WORDS=[

"due",
"need",
"must",
"review",
"proposal",
"confirm",
"send",
"renew",
"deadline",
"risk",
"schedule",
"follow up",

]

def score_event(text):

    text=text.lower()

    score=0

    for k in ACTION_WORDS:

        if k in text:

            score+=1

    return score


def enrich(df):

    df["signal"]=df.content.apply(
        score_event
    )

    return df  