from .models import InstagramAccount


def find_non_followers(
    following: list[InstagramAccount],
    followers: list[InstagramAccount],
    threshold: int | None = None,
) -> list[InstagramAccount]:
    follower_usernames = {a.username.lower() for a in followers}
    non_followers = [
        a for a in following
        if a.username.lower() not in follower_usernames
    ]
    if threshold is not None:
        non_followers = [
            a for a in non_followers
            if a.follower_count is None or a.follower_count <= threshold
        ]
    return sorted(non_followers, key=lambda a: a.username.lower())
