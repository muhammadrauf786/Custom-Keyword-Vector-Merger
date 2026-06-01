# Custom Keyword Vector Merger (RRF)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a **Reciprocal Rank Fusion (RRF)** merger in Python. In advanced Retrieval-Augmented Generation (RAG) applications, it is common to use Hybrid Search (combining Semantic Vector Search with Lexical Keyword Search). Since raw scores from different algorithms are often not directly comparable, RRF is the industry-standard algorithm used to merge ranked lists fairly without score normalization.

> **White-Hat Educational Disclaimer:** This tool is purely for educational backend engineering and complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Reciprocal Rank Fusion:** Combines ranked lists efficiently using `Score = 1 / (k + Rank)`.
- **Rank Merging:** Supports combining arbitrary numbers of search results (2 or more lists).
- **Outlier Mitigation:** Uses the standard RRF `k=60` constant to reduce the dominance of extreme high ranks.

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test output:
```bash
python src/rrf_merger.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
