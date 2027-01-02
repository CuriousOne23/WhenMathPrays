# S2M Operator Guide

## Requirements

- Python 3.11+ (validated in this repository environment)
- No external package installation required for the scaffold

## Prepare and start

Example:

```bash
python -c "from pathlib import Path; from s2m.main import build_engine; engine = build_engine(Path('tmp_s2m')); print(engine.handle_turn('Where is the book?'))"
```

## Ordinary operation

Supported utterance forms:

- `The <x> is on the <y>.`
- `The <x> is in the <y>.`
- `Where is the <x>?`
- `infer location of <x>.`
- `withdraw <RELATION_ID>.`
- `change objective to <OBJECTIVE_ID>.`
- `clarify <x>.`

## Recovery behavior

- Checkpoints are written per turn into SQLite.
- Restart recovery reads the latest durable checkpoint.
- Pending frontier identity is preserved in checkpoint payload when propagation is incomplete.
- Resume helper is available via `s2m.main.resume_engine`.

## Logs and evidence

- Structured events are stored in table `structured_events`.
- Turn summaries are emitted as `turn_summary` events.
- Diagnostic counters and exhaustion flags are included in summary payloads.
