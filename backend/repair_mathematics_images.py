
from pathlib import Path
from datetime import datetime

import json
import os
import shutil

import fix_missing_images as downloader


ROOT = Path(__file__).resolve().parent.parent

DESTINATION = (
    ROOT / "frontend"
    / "assets/images/lessons/mathematics"
)

PREVIEW = ROOT / "mathematics_image_preview"

BACKUP = (
    ROOT / "image_backups"
    / datetime.now().strftime("math_%Y%m%d_%H%M%S")
)

for folder in [DESTINATION, PREVIEW, BACKUP]:
    folder.mkdir(parents=True, exist_ok=True)


IMAGES = {

    "half-apple.jpg": [
        "Apple cross section fruit photograph",
        "Malus domestica cut fruit",
        "Apple cut in half",
        "Halved apple fruit",
        "Apple longitudinal section",
    ],

    "ruler.jpg": [
        "Plastic metric ruler",
        "30 centimetre ruler",
        "Transparent centimeter ruler",
        "School ruler measuring instrument",
        "Metric ruler photograph",
    ],

    "shopping-basket.jpg": [
        "Supermarket shopping basket groceries",
        "Shopping basket supermarket",
        "Grocery basket food",
        "Plastic shopping basket",
        "Shopping basket vegetables",
    ],

    "thermometer.jpg": [
        "Digital clinical thermometer",
        "Electronic medical thermometer",
        "Digital fever thermometer",
        "Clinical thermometer LCD",
        "Digital thermometer photograph",
    ],

}


attribution_file = (
    DESTINATION / "image_attributions.json"
)

records = []

if attribution_file.exists():

    shutil.copy2(
        attribution_file,
        BACKUP / attribution_file.name
    )

    records = json.loads(
        attribution_file.read_text(
            encoding="utf-8"
        )
    )


success = []
failed = []

print("=" * 55)
print("MINDVERSE REAL MATHEMATICS PHOTO REPAIR")
print("=" * 55)


for filename, queries in IMAGES.items():

    print(f"\nProcessing: {filename}")

    destination = DESTINATION / filename

    candidate = PREVIEW / filename

    candidate.unlink(missing_ok=True)

    installed = False

    for query in queries:

        print(f"Searching: {query}")

        candidate.unlink(missing_ok=True)

        try:

            result = downloader.download_photo(
                [query],
                candidate
            )

            if not result:
                continue

            if not downloader.valid_image(candidate):
                continue

            # Open the original photo candidate

            os.startfile(str(candidate))

            print("\nCheck the photograph carefully.")

            approval = input(
                "Is this the correct real photograph? "
                "(y/n): "
            ).strip().lower()

            if approval != "y":

                print("Rejected. Trying another search.")

                continue

            # Preserve the old photograph

            if destination.exists():

                shutil.copy2(
                    destination,
                    BACKUP / filename
                )

            shutil.copy2(
                candidate,
                destination
            )

            result["file"] = filename

            records = [
                record for record in records
                if Path(
                    record.get("file", "")
                ).name != filename
            ]

            records.append(result)

            attribution_file.write_text(
                json.dumps(
                    records,
                    ensure_ascii=False,
                    indent=2
                ),
                encoding="utf-8"
            )

            installed = True

            success.append(filename)

            print(f"INSTALLED: {filename}")

            break

        except Exception as error:

            print(f"ERROR: {error}")

    if not installed:

        failed.append(filename)

        print(f"STILL MISSING: {filename}")


print("\n" + "=" * 55)
print("FINAL IMAGE REPAIR REPORT")
print("=" * 55)

print(f"Successfully installed: {len(success)}")
print(f"Remaining missing: {len(failed)}")

for filename in failed:

    print(filename)

print(f"\nImage folder: {DESTINATION}")
print(f"Backup folder: {BACKUP}")

os.startfile(str(DESTINATION))
