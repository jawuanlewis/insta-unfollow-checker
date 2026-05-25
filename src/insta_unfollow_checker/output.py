import json
from pathlib import Path

from .config import RESULTS_FILENAME
from .models import InstagramAccount


def print_results(non_followers: list[InstagramAccount]) -> None:
    if not non_followers:
        print("Everyone you follow follows you back!")
        return

    print(f"\nAccounts you follow that don't follow you back ({len(non_followers)}):\n")
    print(f"{'Username':<30} Profile URL")
    print("-" * 70)
    for account in non_followers:
        print(f"{account.username:<30} {account.profile_url}")
    print()


def export_results(non_followers: list[InstagramAccount], output_dir: Path) -> Path:
    output_path = output_dir / RESULTS_FILENAME
    data = {
        "count": len(non_followers),
        "accounts": [a.to_dict() for a in non_followers],
    }
    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)
    return output_path
