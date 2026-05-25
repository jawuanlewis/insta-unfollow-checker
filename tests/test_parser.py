import json
from pathlib import Path

import pytest

from insta_unfollow_checker.parser import parse_followers, parse_following


@pytest.fixture()
def data_dir(tmp_path: Path) -> Path:
    return tmp_path


def _write_json(path: Path, data: object) -> None:
    with open(path, "w") as f:
        json.dump(data, f)


def test_parse_followers_single_file(data_dir: Path) -> None:
    _write_json(
        data_dir / "followers_1.json",
        [
            {"string_list_data": [{"value": "alice"}]},
            {"string_list_data": [{"value": "bob"}]},
        ],
    )
    result = parse_followers(data_dir)
    assert [a.username for a in result] == ["alice", "bob"]


def test_parse_followers_split_files(data_dir: Path) -> None:
    _write_json(
        data_dir / "followers_1.json",
        [
            {"string_list_data": [{"value": "alice"}]},
        ],
    )
    _write_json(
        data_dir / "followers_2.json",
        [
            {"string_list_data": [{"value": "bob"}]},
        ],
    )
    result = parse_followers(data_dir)
    assert [a.username for a in result] == ["alice", "bob"]


def test_parse_followers_missing_raises(data_dir: Path) -> None:
    with pytest.raises(FileNotFoundError):
        parse_followers(data_dir)


def test_parse_following_list_format(data_dir: Path) -> None:
    _write_json(
        data_dir / "following.json",
        [
            {"string_list_data": [{"value": "charlie"}]},
        ],
    )
    result = parse_following(data_dir)
    assert [a.username for a in result] == ["charlie"]


def test_parse_following_dict_format(data_dir: Path) -> None:
    _write_json(
        data_dir / "following.json",
        {
            "relationships_following": [
                {"string_list_data": [{"value": "dave"}]},
            ],
        },
    )
    result = parse_following(data_dir)
    assert [a.username for a in result] == ["dave"]


def test_parse_following_title_fallback(data_dir: Path) -> None:
    _write_json(
        data_dir / "following.json",
        {
            "relationships_following": [
                {
                    "title": "eve",
                    "string_list_data": [
                        {"href": "https://www.instagram.com/_u/eve", "timestamp": 123}
                    ],
                },
            ],
        },
    )
    result = parse_following(data_dir)
    assert [a.username for a in result] == ["eve"]


def test_parse_following_missing_raises(data_dir: Path) -> None:
    with pytest.raises(FileNotFoundError):
        parse_following(data_dir)
