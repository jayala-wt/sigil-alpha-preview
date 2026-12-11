> **Archived (December 2026).** This was the public preview from Phase 1 of the Ayala
> Sigil research, which is now concluded. The code still runs as a small example of
> local SQLite FTS5 memory, but it is no longer developed. What held up and what did not:
> [Phase 1 closure report](https://osf.io/bvy3q/). New work continues in Phase 2.

# Sigil Alpha Preview

Sigil is a local-first memory experiment for AI workflows.

This alpha preview is intentionally small. It includes:
- a read-only memory library backed by SQLite FTS5
- a bootstrap script that creates synthetic sample data
- a verifier that confirms recall works locally

This package does not include:
- private research data
- deployment automation
- remote sync
- write replication
- model-specific orchestration

This release is a research preview, not a finished product. It is meant to make the core idea inspectable and runnable without exposing private data or internal infrastructure.

## Quick start

```bash
bash install.sh
source .venv/bin/activate
python verify.py
```

## What this proves

The alpha is meant to show the shape of the protocol:
- memory lives outside the chat
- recall is local and queryable
- a portable workspace can bootstrap itself on a fresh machine

## Who this is for

- people experimenting with local-first AI tooling
- researchers thinking about memory outside the prompt
- builders who want a tiny runnable artifact instead of a large framework

## What to expect

- the sample knowledge base is synthetic and intentionally small
- the verifier is a smoke test, not a benchmark
- the install path is simple on purpose
- breaking changes are likely between alpha versions

## Feedback

If you test this and it breaks, file an issue with:
- your OS
- Python version
- the full `verify.py` output
- anything unusual about your environment

## Notes

- `bootstrap_sample_data.py` creates a synthetic sample knowledge base.
- The sample data is small by design and exists only to make the alpha runnable.
- Bring-your-own corpus and replication workflows come later.
