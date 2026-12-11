
from pathlib import Path
import json
import os

import fix_missing_images as downloader


ROOT = Path(__file__).resolve().parent.parent

DESTINATION = (
    ROOT / "frontend"
    / "assets/images/lessons/mathematics"
)

DESTINATION.mkdir(parents=True, exist_ok=True)


IMAGES = {

    "half-apple.jpg": [
        "Apple fruit cross section",
        "Apple cut in half photograph",
        "Malus domestica sliced fruit",
        "Halved red apple",
    ],

    "ruler.jpg": [
        "Metric ruler photograph",
        "Plastic 30 cm ruler",
        "Centimeter measuring ruler",
        "School measuring ruler",
    ],

    "shopping-basket.jpg": [
        "Supermarket shopping basket",
        "Grocery shopping basket with food",
        "Plastic shopping basket groceries",
        "Basket of groceries",
    ],

    "thermometer.jpg": [
        "Digital clinical thermometer",
        "Electronic medical thermometer",
        "Digital body temperature thermometer",
        "Digital thermometer LCD",
    ],

}


ATTRIBUTION = DESTINATION / "image_attributions.json"

records = []

if ATTRIBUTION.exists():
    records = json.loads(
        ATTRIBUTION.read_text(encoding="utf-8")
    )


success = []
failed = []


for filename, queries in IMAGES.items():

    print(f"\nDownloading: {filename}")

    destination = DESTINATION / filename

    temporary = DESTINATION / f"preview-{filename}"

    installed = False

    for query in queries:

        temporary.unlink(missing_ok=True)

        try:

            result = downloader.download_photo(
                [query],
                temporary
            )

            if not result:
                continue

            if not downloader.valid_image(temporary):
                continue

            os.startfile(str(temporary))

            approval = input(
                "Correct original photograph? (y/n): "
            ).strip().lower()

            if approval != "y":
                continue

            if destination.exists():
                import shutil
                shutil.copy2(
                    destination,
                    DESTINATION / f"backup-{filename}"
                )

            temporary.replace(destination)

            result["file"] = filename

            records = [
                item for item in records
                if item.get("file") != filename
            ]

            records.append(result)

            ATTRIBUTION.write_text(
                json.dumps(
                    records,
                    indent=2,
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

            success.append(filename)

            installed = True

            print(f"SUCCESS: {filename}")

            break

        except Exception as error:

            print(f"Error: {error}")

        finally:

            temporary.unlink(missing_ok=True)

    if not installed:

        failed.append(filename)

        print(f"FAILED: {filename}")


print("\n" + "=" * 45)
print("FINAL MATHEMATICS IMAGE REPORT")
print("=" * 45)

print(f"Downloaded: {len(success)}")
print(f"Failed: {len(failed)}")

for filename in failed:
    print(filename)

print(f"\nImage folder: {DESTINATION}")

os.startfile(str(DESTINATION))
