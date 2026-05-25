# Instagram Unfollow Checker

A local Python CLI tool that analyzes your Instagram data export to identify accounts you follow who don't follow you back.

## Prerequisites

- Python 3.10+

## Setup

```bash
cd insta-unfollow-checker
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

First, [download your Instagram data](https://help.instagram.com/181231772500920) in JSON format. Then point the tool at the `followers_and_following/` directory:

```bash
insta-unfollow-checker /path/to/your_instagram_data/followers_and_following/
```

### Options

| Flag | Description |
|------|-------------|
| `--threshold N` | Exclude accounts with a follower count above N (requires follower counts to be populated — see roadmap) |
| `--output-dir DIR` | Directory to write `results.json` (defaults to current directory) |

### Example output

```
Parsed 450 followers and 520 following.

Accounts you follow that don't follow you back (70):

Username                       Profile URL
----------------------------------------------------------------------
some_account                   https://www.instagram.com/some_account/
another_one                    https://www.instagram.com/another_one/
...

Results exported to /current/dir/results.json
```

## Running tests

```bash
pip install pytest
pytest
```

## Project structure

```
src/insta_unfollow_checker/
├── cli.py          # CLI entry point (Click)
├── config.py       # Constants and defaults
├── models.py       # InstagramAccount dataclass
├── parser.py       # Instagram JSON parsing
├── compare.py      # Follower/following comparison logic
├── output.py       # Terminal + JSON reporting
└── snapshots/      # Future: timestamped export storage and diffing
```

## Roadmap

- **Snapshot diffing** — store timestamped exports in `snapshots/` and diff them to see who unfollowed you over time
- **Follower count enrichment** — populate `follower_count` via the Instagram API to enable `--threshold` filtering
- **Verified account filtering** — use the `is_verified` field to optionally exclude verified/public accounts
- **Interactive mode** — TUI for browsing results and opening profiles
