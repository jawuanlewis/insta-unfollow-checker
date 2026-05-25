from dataclasses import dataclass, field
from datetime import datetime

from .config import INSTAGRAM_BASE_URL


@dataclass
class InstagramAccount:
    username: str
    profile_url: str = ""
    follower_count: int | None = None
    is_verified: bool | None = None
    first_seen_date: datetime | None = None
    last_seen_date: datetime | None = None

    def __post_init__(self) -> None:
        if not self.profile_url:
            self.profile_url = f"{INSTAGRAM_BASE_URL}/{self.username}/"

    def to_dict(self) -> dict:
        return {
            "username": self.username,
            "profile_url": self.profile_url,
            "follower_count": self.follower_count,
            "is_verified": self.is_verified,
            "first_seen_date": self.first_seen_date.isoformat() if self.first_seen_date else None,
            "last_seen_date": self.last_seen_date.isoformat() if self.last_seen_date else None,
        }
