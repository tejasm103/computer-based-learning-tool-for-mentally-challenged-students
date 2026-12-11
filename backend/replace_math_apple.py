
from pathlib import Path
import os
import json
import shutil

import fix_missing_images as downloader

ROOT = Path(__file__).resolve().parent.parent

DESTINATION = (
    ROOT / "frontend"
    / "assets/images/lessons/mathematics"
)

DESTINATION.mkdir(parents=True, exist_ok=True)

IMAGES = {
    "apple.jpg": [
        "Single red apple white background",
        "Red apple fruit isolated",
        "Single Malus domestica fruit",
        "One red apple photograph",
    ],
    "half-apple.jpg": [
        "Apple cut into two halves",
        "Red apple cross section",
        "Halved apple fruit photograph",
    ],
}

ATTRIBUTION = DESTINATION / "image_attributions.json"

records = []

if ATTRIBUTION.exists():
    records = json.loads(
        ATTRIBUTION.read_text(encoding="utf-8")
    )

for filename, queries in IMAGES.items():

    destination = DESTINATION / filename
    preview = DESTINATION / f"preview-{filename}"

    installed = False

    for query in queries:

        preview.unlink(missing_ok=True)

        try:

            result = downloader.download_photo(
                [query],
                preview
            )

            if not result:
                continue

            if not downloader.valid_image(preview):
                continue

            os.startfile(str(preview))

            print(f"\nChecking {filename}")

            answer = input(
                "Correct real apple photograph? (y/n): "
            ).strip().lower()

            if answer != "y":
                continue

            if destination.exists():
                shutil.copy2(
                    destination,
                    DESTINATION / f"backup-{filename}"
                )

            preview.replace(destination)

            result["file"] = filename

            records = [
                item for item in records
                if item.get("file") != filename
            ]

            records.append(result)

            ATTRIBUTION.write_text(
                json.dumps(
                    records,
                    ensure_ascii=False,
                    indent=2
                ),
                encoding="utf-8"
            )

            installed = True

            print(f"SUCCESS: {filename}")

            break

        except Exception as error:
            print(error)

        finally:
            preview.unlink(missing_ok=True)

    if not installed:
        print(f"FAILED: {filename}")

os.startfile(str(DESTINATION))
