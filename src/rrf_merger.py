from typing import List, Dict, Tuple

class RRFMerger:
    def __init__(self, k: int = 60):
        """
        Initializes the Reciprocal Rank Fusion merger.
        :param k: The RRF constant (default 60). Mitigates the impact of high-ranking outliers.
        """
        self.k = k

    def fuse(self, ranked_lists: List[List[str]]) -> List[Tuple[str, float]]:
        """
        Fuses multiple ranked lists of document IDs using RRF.
        :param ranked_lists: A list containing lists of document IDs, pre-sorted by their respective search backends.
        :return: A list of tuples (doc_id, rrf_score) sorted by rrf_score descending.
        """
        rrf_scores: Dict[str, float] = {}

        for doc_list in ranked_lists:
            # Enumerate starts at 1 for rank (1-indexed)
            for rank, doc_id in enumerate(doc_list, start=1):
                if doc_id not in rrf_scores:
                    rrf_scores[doc_id] = 0.0
                rrf_scores[doc_id] += 1.0 / (self.k + rank)

        # Sort the documents based on their combined RRF score descending
        sorted_docs = sorted(rrf_scores.items(), key=lambda item: item[1], reverse=True)
        return sorted_docs

if __name__ == "__main__":
    # Example lists (e.g., from vector search and keyword search)
    vector_search_ranks = ["docA", "docC", "docB", "docE"]
    keyword_search_ranks = ["docC", "docD", "docA"]

    merger = RRFMerger()
    fused_results = merger.fuse([vector_search_ranks, keyword_search_ranks])

    print("Reciprocal Rank Fusion Results:")
    for rank, (doc_id, score) in enumerate(fused_results, start=1):
        print(f"Rank {rank}: {doc_id} (Score: {score:.5f})")
