# Project Context - `insta-unfollow-checker`

Local Python CLI tool that parses Instagram data exports to find accounts you follow who don't follow you back.

## Architecture

- **cli.py** — Click-based entry point, wires together parsing → comparison → output
- **parser.py** — Reads Instagram's `string_list_data` JSON format; handles split follower files (`followers_1.json`, `followers_2.json`, etc.) and both list and dict formats for `following.json`
- **compare.py** — Set-based diffing of following vs followers, with optional threshold filtering
- **models.py** — `InstagramAccount` dataclass with fields for future enrichment (follower_count, is_verified, etc.)
- **output.py** — Terminal table printing and `results.json` export
- **config.py** — Constants (base URL, default threshold, output filename)
- **snapshots/** — Placeholder module for future timestamped export storage and diffing

## Conventions

- Python 3.10+ with type hints throughout
- Click for CLI
- pytest for tests (no fixtures beyond tmp_path)
- `pyproject.toml` for packaging — no setup.py/setup.cfg

## Known decisions

- `--threshold` filtering is a no-op in v1 since `follower_count` is always None; the plumbing exists for when enrichment is added
- Accounts with `follower_count=None` pass through threshold filtering (not excluded)
- Comparison is case-insensitive on usernames
- Results are sorted alphabetically

## Gotchas

- On macOS, `python`/`python3` may resolve to the system Python 3.9 (pip 21), which can't do `pip install -e .` from a pyproject-only project. Create the venv with 3.10+ explicitly (e.g. `python3.12 -m venv .venv`) and upgrade pip.
