
import json
import shutil

from datetime import datetime
from pathlib import Path

import fix_missing_images as downloader


ROOT = downloader.IMAGE_ROOT

BACKUP = (
    ROOT.parents[3]
    / "image_backups"
    / datetime.now().strftime("%Y%m%d_%H%M%S")
)

TARGETS = {

    "animals/rabbit.jpg": [
        "White domestic rabbit",
        "Oryctolagus cuniculus domestic rabbit",
        "White rabbit on grass",
        "Domestic rabbit"
    ],

    "animals/horse.jpg": [
        "Brown horse standing",
        "Chestnut horse",
        "Horse in pasture",
        "Domestic horse"
    ],

    "colours/black.jpg": [
        "Black umbrella",
        "Black leather shoes",
        "Black handbag",
        "Black ceramic mug"
    ],

}


def main():

    attribution_file = ROOT / "image_attributions.json"

    records = {}

    if attribution_file.exists():

        records = json.loads(
            attribution_file.read_text(
                encoding="utf-8"
            )
        )

    BACKUP.mkdir(
        parents=True,
        exist_ok=True
    )

    if attribution_file.exists():

        shutil.copy2(
            attribution_file,
            BACKUP / "image_attributions.json"
        )

    updated = 0
    failed = 0

    print("=" * 50)
    print("MINDVERSE IMAGE REPLACEMENT")
    print("=" * 50)

    for filename, queries in TARGETS.items():

        destination = ROOT / filename

        destination.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        temporary = destination.with_name(
            destination.stem + "_replacement.jpg"
        )

        print(f"\nReplacing: {filename}")

        result = downloader.download_photo(
            queries,
            temporary
        )

        if (
            result
            and downloader.valid_image(temporary)
        ):

            backup_file = BACKUP / filename

            backup_file.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            if destination.exists():

                shutil.copy2(
                    destination,
                    backup_file
                )

            temporary.replace(destination)

            result["file"] = filename

            records[filename] = result

            attribution_file.write_text(
                json.dumps(
                    records,
                    indent=4,
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

            updated += 1

            print("SUCCESS: Photograph replaced")

        else:

            failed += 1

            if temporary.exists():
                temporary.unlink()

            print(
                "FAILED: Original image preserved"
            )

    print("\n" + "=" * 50)

    print("FINAL REPLACEMENT REPORT")

    print("=" * 50)

    print("Expected: 3")
    print(f"Replaced: {updated}")
    print(f"Failed: {failed}")
    print(f"Backup: {BACKUP}")


if __name__ == "__main__":

    main()
