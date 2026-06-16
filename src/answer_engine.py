def answer(
query,
events
):

    selected=[]

    ignored=[]

    for e in events:

        text=e.content

        if (

            e.memory_type
            !=
            "noise"

        ):

            selected.append(
                text
            )

        else:

            ignored.append(
                text
            )

    return {

        "query":query,

        "answer":
        selected[:10],

        "selected_context":[

            {

                "timestamp":
                str(
                    x.timestamp
                ),

                "source":
                x.source,

                "content":
                x.content

            }

            for x

            in events
        ],

        "reasoning":{

            "why_selected":

            selected[:5],

            "why_ignored":

            ignored[:5],

            "uncertainty":

            (
            "Deadline inference "
            "and missing "
            "explicit completion."
            )
        }
    }