import json
from pathlib import Path

from .models import InstagramAccount


def _load_json_file(path: Path) -> list[dict]:
    with open(path) as f:
        return json.load(f)


def _extract_usernames(data: list[dict]) -> list[InstagramAccount]:
    accounts: list[InstagramAccount] = []
    for entry in data:
        username = None
        for item in entry.get("string_list_data", []):
            username = item.get("value")
            if username:
                break
        if not username:
            username = entry.get("title")
        if username:
            accounts.append(InstagramAccount(username=username))
    return accounts


def parse_followers(data_dir: Path) -> list[InstagramAccount]:
    files = sorted(data_dir.glob("followers_*.json"))
    if not files:
        raise FileNotFoundError(f"No followers_*.json files found in {data_dir}")
    accounts: list[InstagramAccount] = []
    for file in files:
        data = _load_json_file(file)
        accounts.extend(_extract_usernames(data))
    return accounts


def parse_following(data_dir: Path) -> list[InstagramAccount]:
    following_file = data_dir / "following.json"
    if not following_file.exists():
        raise FileNotFoundError(f"following.json not found in {data_dir}")
    raw = _load_json_file(following_file)
    data = raw.get("relationships_following", raw) if isinstance(raw, dict) else raw
    return _extract_usernames(data)
