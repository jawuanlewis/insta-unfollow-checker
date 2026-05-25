import json
from pathlib import Path

from insta_unfollow_checker.models import InstagramAccount
from insta_unfollow_checker.output import export_results


def test_export_results_writes_json(tmp_path: Path) -> None:
    accounts = [
        InstagramAccount(username="alice"),
        InstagramAccount(username="bob"),
    ]
    path = export_results(accounts, tmp_path)
    assert path.exists()
    data = json.loads(path.read_text())
    assert data["count"] == 2
    assert data["accounts"][0]["username"] == "alice"
    assert data["accounts"][1]["username"] == "bob"


def test_export_results_empty_list(tmp_path: Path) -> None:
    path = export_results([], tmp_path)
    data = json.loads(path.read_text())
    assert data["count"] == 0
    assert data["accounts"] == []
