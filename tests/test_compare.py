from insta_unfollow_checker.compare import find_non_followers
from insta_unfollow_checker.models import InstagramAccount


def _account(username: str, follower_count: int | None = None) -> InstagramAccount:
    return InstagramAccount(username=username, follower_count=follower_count)


def test_finds_non_followers() -> None:
    following = [_account("alice"), _account("bob"), _account("charlie")]
    followers = [_account("alice"), _account("charlie")]
    result = find_non_followers(following, followers)
    assert [a.username for a in result] == ["bob"]


def test_case_insensitive() -> None:
    following = [_account("Alice")]
    followers = [_account("alice")]
    result = find_non_followers(following, followers)
    assert result == []


def test_all_follow_back() -> None:
    following = [_account("alice")]
    followers = [_account("alice")]
    result = find_non_followers(following, followers)
    assert result == []


def test_threshold_filters_high_follower_counts() -> None:
    following = [
        _account("celeb", follower_count=1_000_000),
        _account("friend", follower_count=200),
    ]
    followers: list[InstagramAccount] = []
    result = find_non_followers(following, followers, threshold=50_000)
    assert [a.username for a in result] == ["friend"]


def test_threshold_keeps_none_follower_count() -> None:
    following = [_account("unknown")]
    followers: list[InstagramAccount] = []
    result = find_non_followers(following, followers, threshold=50_000)
    assert [a.username for a in result] == ["unknown"]


def test_results_sorted_alphabetically() -> None:
    following = [_account("zara"), _account("alice"), _account("mike")]
    followers: list[InstagramAccount] = []
    result = find_non_followers(following, followers)
    assert [a.username for a in result] == ["alice", "mike", "zara"]
