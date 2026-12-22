# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This repository is a public commitment ledger: a Python standard-library tool plus append-only,
hash-chained, signed entries with OpenTimestamps proofs. Its history is the product, so a few rules differ from an ordinary project.

## Setup

```bash
python3 -m unittest discover -s tests -v
python3 eilikrineia.py verify
```

## The gate

Every change must leave all of these green (they are what the CI runs):

```bash
set -o pipefail
python -m unittest discover -s tests -v && \
python eilikrineia.py verify && \
ruff format --check . && ruff check .
```

## Rules

1. **Never edit an entry.** `chain/` is append-only; `history/` (the frozen v0 and v1 ledgers) and `keys/allowed_signers` change only through an entry signed by the owner; the timestamp proofs in `stamps/` are not edited.
2. **Version 1.0.0 is affected by a published advisory:** do not build on it (see `.github/SECURITY.md`).
3. **Add or update a test for every behaviour you change.**
4. **No private data.** No personal paths, tokens or private e-mail addresses.

## Welcome

A command from the documentation that fails; `verify` failing on an unmodified copy; a bug in the tool; a documentation error.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of
at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under Apache-2.0 for code and CC-BY-4.0 for text and data, as stated in `NOTICE`.

## Security

Report vulnerabilities privately through GitHub's private vulnerability reporting; see `.github/SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
