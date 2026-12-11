
from pathlib import Path
from datetime import datetime
import shutil
import os
import json

import fix_missing_images as downloader


ROOT = Path(__file__).resolve().parent.parent

IMAGE_ROOT = (
    ROOT / "frontend"
    / "assets"
    / "images"
    / "lessons"
    / "kannada"
)

PREVIEW = ROOT / "kannada_image_preview"

BACKUP = (
    ROOT / "image_backups"
    / datetime.now().strftime("kannada_%Y%m%d_%H%M%S")
)

IMAGE_ROOT.mkdir(parents=True, exist_ok=True)
PREVIEW.mkdir(parents=True, exist_ok=True)
BACKUP.mkdir(parents=True, exist_ok=True)


TARGETS = {

    "mouse": [

        "Living pet fancy rat white background",

        "Healthy domestic brown rat portrait",

        "Fancy rat Rattus norvegicus pet",

        "Living pet rat full body side view",

    ],

    "king": [

        "Krishnaraja Wadiyar IV royal portrait",

        "Maharaja of Mysore royal portrait",

        "Indian Maharaja seated on throne portrait",

        "Indian king traditional royal clothing",

    ],

}


def main():

    replaced = 0
    skipped = 0

    attribution_file = (
        IMAGE_ROOT / "image_attributions.json"
    )

    records = []

    if attribution_file.exists():

        records = json.loads(
            attribution_file.read_text(
                encoding="utf-8"
            )
        )

        shutil.copy2(
            attribution_file,
            BACKUP / attribution_file.name
        )

    for name, queries in TARGETS.items():

        print("\n" + "=" * 45)
        print(f"Downloading new {name} image")
        print("=" * 45)

        destination = IMAGE_ROOT / f"{name}.jpg"

        temporary = PREVIEW / f"{name}_preview.jpg"

        temporary.unlink(missing_ok=True)

        try:

            result = downloader.download_photo(
                queries,
                temporary
            )

            if not result:

                print("No suitable image found.")
                skipped += 1
                continue

            if not downloader.valid_image(temporary):

                print("Invalid image file.")
                skipped += 1
                continue

            # Open image for manual verification.

            os.startfile(str(temporary))

            print("\nCheck the preview image carefully.")

            approval = input(
                "Is this image correct? (y/n): "
            ).strip().lower()

            if approval != "y":

                print("Image rejected.")
                skipped += 1
                continue

            # Backup original image.

            if destination.exists():

                shutil.copy2(
                    destination,
                    BACKUP / destination.name
                )

            # Install approved image.

            shutil.copy2(
                temporary,
                destination
            )

            result["file"] = destination.name

            records = [

                record for record in records

                if Path(
                    record.get("file", "")
                ).name != destination.name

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

            replaced += 1

            print(f"SUCCESS: {name}.jpg replaced")

        except Exception as error:

            skipped += 1

            print(f"ERROR: {error}")

    print("\n" + "=" * 45)
    print("KANNADA IMAGE REPLACEMENT REPORT")
    print("=" * 45)

    print(f"Images replaced: {replaced}")
    print(f"Images skipped: {skipped}")
    print(f"Backup folder: {BACKUP}")

    print("\nProcess completed.")


if __name__ == "__main__":
    main()
