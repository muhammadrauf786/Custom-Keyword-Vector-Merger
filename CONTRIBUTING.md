# Contributing

Thanks for your interest in the Custom Keyword Vector Merger.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python src/rrf_merger.py`, then the tests in `tests/`

## Process

- Open an issue first for weighting, validation, or API shape changes.
- Every behaviour change needs tests, including duplicates, ties, empty lists, and invalid k.
- Keep the formula honest: rank only, no hidden score normalisation.
- Standard library only unless a dependency is clearly justified.
- One focused change per pull request, with test output in the description.
