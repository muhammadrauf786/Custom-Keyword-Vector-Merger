# Custom Keyword Vector Merger: Reciprocal Rank Fusion in Python

A small Python implementation of Reciprocal Rank Fusion (RRF) that merges ranked lists, such as BM25 keyword results and vector search results, using only rank position: each appearance scores 1 / (k + rank), with k defaulting to 60.

Full write-up: https://muhammadrauf.com/reciprocal-rank-fusion-hybrid-search-python/

## Features

- Fuses any number of ranked lists, not just a keyword and vector pair
- One-based ranks, documents in several lists accumulate score
- Standard library only, no numpy or search dependency
- Demo in the main block with exact printed scores
- Three unit tests covering single list, multiple lists, and empty lists

## Installation

Requires Python 3.9 or newer. Nothing to install for the merger itself. pytest is optional for the documented test command.

```bash
git clone https://github.com/muhammadrauf786/Custom-Keyword-Vector-Merger.git
cd Custom-Keyword-Vector-Merger
python src/rrf_merger.py
```

## Usage

```python
from src.rrf_merger import RRFMerger

keyword_ids = ["docC", "docD", "docA"]
vector_ids = ["docA", "docC", "docB", "docE"]

merger = RRFMerger(k=60)
fused = merger.fuse([keyword_ids, vector_ids])
print(fused[:10])
```

Demo output, verified 2026-12-27:

```text
Reciprocal Rank Fusion Results:
Rank 1: docC (Score: 0.03252)
Rank 2: docA (Score: 0.03227)
Rank 3: docD (Score: 0.01613)
Rank 4: docB (Score: 0.01587)
Rank 5: docE (Score: 0.01562)
```

## Configuration

No environment variables. The only setting is k in the constructor. Start at 60, the value from the original 2009 RRF paper and the Elasticsearch default, and change it only with an evaluation set. Scores are comparable within one query only, never across queries.

## Testing

```bash
pytest tests/
```

Three unittest tests, run and passed on 2026-12-27 with the standard library runner: single list ordering and score, multiple list arithmetic, empty lists.

## Limitations

- No weighting: every ranked list counts equally
- No score awareness, reranking, chunk handling, evaluation, or serving layer
- Duplicate IDs inside one list are counted twice, deduplicate before fusing
- k is not validated: k = -1 raises ZeroDivisionError, negative k above -1 silently gives wrong scores
- Document IDs must be hashable and must match exactly across lists
- Output is the full union with no top N cut, slice it yourself

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
