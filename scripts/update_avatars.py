import json
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
IMAGE_TYPES = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".avif", ".svg"}


def main():
    catalog = []
    ids = set()
    for image in sorted((ROOT / "avatars").rglob("*")):
        if image.suffix.lower() not in IMAGE_TYPES or not image.is_file():
            continue
        avatar_id = image.relative_to(ROOT / "avatars").with_suffix("").as_posix()
        if avatar_id in ids:
            raise SystemExit(f"Duplicate avatar ID {avatar_id!r}. Rename one of the images.")
        ids.add(avatar_id)
        url = quote(image.relative_to(ROOT).as_posix())
        catalog.append({"id": avatar_id, "url": url})

    (ROOT / "avatars.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
