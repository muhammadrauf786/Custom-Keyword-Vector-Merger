# Product Requirements Document (PRD)

**Project Title:** Python Custom Hybrid Search (Custom Keyword Vector Merger)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** NLP Engineers.

## 1. Executive Summary & Objective
While Day 352 normalized and aggregated raw scores from multiple remote sources, this project implements an in-memory **Custom Keyword & Vector Merger** using Reciprocal Rank Fusion (RRF). RRF is a highly effective algorithm used when raw scores are non-comparable. It merges multiple ranked lists by combining their inverse ranks.

## 2. Core Features & Capabilities
- **Reciprocal Rank Fusion:** Implements the RRF algorithm: `Score = 1 / (k + Rank)`.
- **Rank Merging:** Combines two ranked lists (e.g., from an exact keyword search and a semantic vector search).
- **Result Output:** Outputs a final fused and sorted list of document IDs.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** built-in `typing`

### 3.1 Required Directory Structure
```text
Custom_Keyword_Vector_Merger/
├── Custom_Keyword_Vector_Merger_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── rrf_merger.py
└── tests/
    └── test_rrf_merger.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Research / Information Retrieval.
- **Commit Strategy:** 
  - `init RRF keyword vector merger project`
  - `implement reciprocal rank fusion algorithm`
  - `add list merging logic and unit tests`

## 5. Security & Edge Cases
- **Missing Elements:** Documents present in one list but missing in another get an RRF score based only on the list they appeared in.
- **Constant `k`:** Uses standard RRF constant `k=60` to mitigate the impact of top-heavy ranking outliers.
