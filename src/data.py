"""Load one of the four datasets specified in final-project.pdf.

Downloads are cached outside version control. Analytical decisions and validation
of the chosen data belong in the notebook, rather than being hidden in this loader.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd
import requests

DATASET_CHOICES = ("yelp", "movielens", "polblogs", "nsw")
PROJECT_ROOT = Path(__file__).resolve().parents[1]

NSW_COLUMNS = [
    "treatment", "age", "education", "black", "hispanic", "married",
    "nodegree", "re74", "re75", "re78",
]
MOVIE_GENRES = [
    "unknown", "Action", "Adventure", "Animation", "Children's", "Comedy",
    "Crime", "Documentary", "Drama", "Fantasy", "Film-Noir", "Horror",
    "Musical", "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western",
]


def _download(url: str, directory: Path, filename: str) -> Path:
    """Cache a complete download, then record its source and checksum."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / filename
    if not target.exists():
        temporary = target.with_name(target.name + ".part")
        try:
            with requests.get(url, stream=True, timeout=(15, 120)) as response:
                response.raise_for_status()
                with temporary.open("wb") as output:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        output.write(chunk)
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)

    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    manifest[filename] = {
        "source_url": url,
        "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        "bytes": target.stat().st_size,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return target


def load_dataset(name: str, data_dir: str | Path | None = None) -> dict:
    """Return named tables (or a graph) for exactly one allowed dataset.

    Keys:
      yelp: reviews
      movielens: ratings, users, movies
      polblogs: graph
      nsw: experimental_treated, experimental_control, cps_control, psid_control
    """
    if name not in DATASET_CHOICES:
        raise ValueError(f"Choose one of {DATASET_CHOICES}; received {name!r}")

    directory = (Path(data_dir) if data_dir is not None else PROJECT_ROOT / "data" / "raw") / name

    if name == "yelp":
        path = _download(
            "https://tools4ds.github.io/ds701/data/review.json", directory, "review.json"
        )
        return {"reviews": pd.read_json(path, lines=True)}

    if name == "movielens":
        path = _download(
            "https://files.grouplens.org/datasets/movielens/ml-100k.zip",
            directory,
            "ml-100k.zip",
        )
        with ZipFile(path) as archive:
            ratings = pd.read_csv(
                archive.open("ml-100k/u.data"), sep="\t", header=None,
                names=["user_id", "movie_id", "rating", "timestamp"],
            )
            users = pd.read_csv(
                archive.open("ml-100k/u.user"), sep="|", header=None,
                names=["user_id", "age", "gender", "occupation", "zip_code"],
                dtype={"zip_code": str},
            )
            movies = pd.read_csv(
                archive.open("ml-100k/u.item"), sep="|", header=None, encoding="latin-1",
                names=["movie_id", "title", "release_date", "video_release_date", "url"]
                + [f"genre_{genre}" for genre in MOVIE_GENRES],
            )
        return {"ratings": ratings, "users": users, "movies": movies}

    if name == "polblogs":
        import networkx as nx

        path = _download(
            "https://tools4ds.github.io/ds701/data/polblogs.gml", directory, "polblogs.gml"
        )
        return {"graph": nx.read_gml(path)}

    files = {
        "experimental_treated": "nswre74_treated.txt",
        "experimental_control": "nswre74_control.txt",
        "cps_control": "cps_controls.txt",
        "psid_control": "psid_controls.txt",
    }
    return {
        key: pd.read_csv(
            _download(f"https://users.nber.org/~rdehejia/data/{filename}", directory, filename),
            sep=r"\s+", header=None, names=NSW_COLUMNS,
        )
        for key, filename in files.items()
    }
