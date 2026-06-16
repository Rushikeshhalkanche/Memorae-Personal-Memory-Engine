from sentence_transformers import (
SentenceTransformer
)

from sklearn.metrics.pairwise import (
cosine_similarity
)

from rank_bm25 import (
BM25Okapi
)

import numpy as np


class HybridRetriever:

    def __init__(
        self,
        df
    ):

        self.df=df

        self.model=(
            SentenceTransformer(
            "all-MiniLM-L6-v2"
            )
        )

        self.texts=(
            df.content.tolist()
        )

        self.emb=(
            self.model.encode(
                self.texts
            )
        )

        self.bm25=(
            BM25Okapi(

            [
            x.lower().split()

            for x

            in self.texts
            ]
            )
        )

    def search(
        self,
        query,
        k=30
    ):

        q=(
            self.model.encode(
                [query]
            )
        )

        semantic=(
            cosine_similarity(
                q,
                self.emb
            )[0]
        )

        lexical=(
            self.bm25
            .get_scores(
                query.lower()
                .split()
            )
        )

        final=(
            semantic*0.7
            +
            lexical*0.3
        )

        idx=(
            np.argsort(
                final
            )[::-1][:k]
        )

        return (
            self.df
            .iloc[idx]
        )