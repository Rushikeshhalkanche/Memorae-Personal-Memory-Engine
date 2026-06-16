def evaluate(result):

    total=(
        len(
        result[
        "selected_context"
        ]
        )
    )

    return {

        "precision":

        round(
            total/20,
            2
        ),

        "context_reduction":

        round(
            1-total/200,
            2
        )
    }