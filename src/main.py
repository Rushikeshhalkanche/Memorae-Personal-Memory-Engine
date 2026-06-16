import json

from loader import *
from event_processor import *
from memory_engine import *
from retrieval_engine import *
from contradiction_resolver import *
from context_builder import *
from answer_engine import *
from evaluator import *
from query_engine import *

df=load_events(
"data/memorae_mock_events.json"
)

df=enrich(df)

df=build_memory(df)

retriever=(
HybridRetriever(
df
)
)

for q in QUERIES:

    retrieved=(
        retriever
        .search(
            q
        )
    )

    ctx=(
        build(
            retrieved
        )
    )

    result=(
        answer(
            q,
            ctx
        )
    )

    result[
        "eval"
    ]=(
        evaluate(
            result
        )
    )

    name=(
        q
        .replace(
            "?",
            ""
        )
        .replace(
            " ",
            "_"
        )
        .lower()
    )

    with open(

        f"outputs/{name}.json",

        "w"

    ) as f:

        json.dump(

            result,

            f,

            indent=2,

            default=str
        )

print(
"completed"
)