from pathlib import Path

import click

from .compare import find_non_followers
from .output import export_results, print_results
from .parser import parse_followers, parse_following


@click.command()
@click.argument("data_dir", type=click.Path(exists=True, path_type=Path))
@click.option(
    "--threshold",
    type=int,
    default=None,
    help="Exclude accounts with a follower count above this number.",
)
@click.option(
    "--output-dir",
    type=click.Path(path_type=Path),
    default=None,
    help="Directory to write results.json. Defaults to current directory.",
)
def main(data_dir: Path, threshold: int | None, output_dir: Path | None) -> None:
    """Analyze an Instagram data export to find who doesn't follow you back.

    DATA_DIR is the path to the followers_and_following/ directory from your
    Instagram data export.
    """
    try:
        followers = parse_followers(data_dir)
        following = parse_following(data_dir)
    except FileNotFoundError as e:
        raise click.ClickException(str(e)) from e

    click.echo(f"Parsed {len(followers)} followers and {len(following)} following.")

    non_followers = find_non_followers(following, followers, threshold=threshold)
    print_results(non_followers)

    dest = output_dir or Path.cwd()
    dest.mkdir(parents=True, exist_ok=True)
    results_path = export_results(non_followers, dest)
    click.echo(f"Results exported to {results_path}")
