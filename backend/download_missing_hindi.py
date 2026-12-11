
from pathlib import Path
import json

import fix_missing_images as downloader

ROOT = Path(__file__).resolve().parent.parent

DESTINATION = (
    ROOT / "frontend"
    / "assets/images/lessons/hindi"
)

DESTINATION.mkdir(parents=True, exist_ok=True)

IMAGES = {
    "bear.jpg": [
        "Brown bear Ursus arctos",
        "Brown bear wildlife photograph",
    ],
    "cart.jpg": [
        "Indian wooden handcart",
        "Wooden hand cart",
    ],
    "door.jpg": [
        "Wooden house door",
        "Residential wooden door",
    ],
    "drum.jpg": [
        "Indian dhol musical instrument",
        "Traditional Indian drum",
    ],
    "flower-pot.jpg": [
        "Flower plant in terracotta pot",
        "Potted flowering plant",
    ],
    "forest.jpg": [
        "Green forest trees",
        "Natural deciduous forest",
    ],
    "goat.jpg": [
        "Domestic goat animal",
        "Living goat farm",
    ],
    "heel.jpg": [
        "Human foot heel",
        "Heel anatomy illustration",
    ],
    "human-body.jpg": [
        "Human body external parts diagram",
        "Human body educational illustration",
    ],
    "laddu.jpg": [
        "Motichoor laddu Indian sweet",
        "Boondi ladoo",
    ],
    "mortar.jpg": [
        "Traditional mortar and pestle",
        "Indian stone mortar",
    ],
    "owl.jpg": [
        "Living owl bird",
        "Barn owl photograph",
    ],
    "plate.jpg": [
        "Stainless steel dinner plate",
        "Round metal plate",
    ],
    "pomegranate.jpg": [
        "Pomegranate whole fruit",
        "Punica granatum fruit",
    ],
    "ship.jpg": [
        "Passenger ship at sea",
        "Large cruise ship",
    ],
    "spectacles.jpg": [
        "Eyeglasses spectacles",
        "Prescription glasses",
    ],
    "sugarcane.jpg": [
        "Fresh sugarcane stalks",
        "Saccharum officinarum stems",
    ],
    "tamarind.jpg": [
        "Tamarind fruit pods",
        "Tamarindus indica fruit",
    ],
    "tap.jpg": [
        "Water tap faucet",
        "Metal water tap",
    ],
    "triangle.jpg": [
        "Simple geometric triangle diagram",
        "Equilateral triangle",
    ],
    "woman.jpg": [
        "Indian adult woman portrait",
        "Woman wearing traditional sari",
    ],
    "wool.jpg": [
        "Ball of wool yarn",
        "Knitting wool ball",
    ],
    "yoga.jpg": [
        "Seated yoga posture illustration",
        "Seated meditation posture",
    ],
}

attribution_file = DESTINATION / "image_attributions.json"

records = []

if attribution_file.exists():
    records = json.loads(
        attribution_file.read_text(encoding="utf-8")
    )

downloaded = 0
existing = 0
failed = []

print("=" * 55)
print("MINDVERSE - HINDI IMAGE DOWNLOADER")
print("=" * 55)

for index, (filename, queries) in enumerate(
    IMAGES.items(), start=1
):

    destination = DESTINATION / filename

    print(f"\n[{index}/{len(IMAGES)}] {filename}")

    if downloader.valid_image(destination):
        print("Already exists")
        existing += 1
        continue

    temporary = DESTINATION / f"temp-{filename}"

    try:
        result = downloader.download_photo(
            queries,
            temporary
        )

        if result and downloader.valid_image(temporary):

            temporary.replace(destination)

            result["file"] = filename

            records = [
                record for record in records
                if Path(record.get("file", "")).name
                != filename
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

            downloaded += 1

            print(f"SUCCESS: {filename}")

        else:
            failed.append(filename)
            print(f"FAILED: {filename}")

    except Exception as error:
        failed.append(filename)
        print(f"ERROR: {error}")

    finally:
        temporary.unlink(missing_ok=True)

print("\n" + "=" * 55)
print("FINAL DOWNLOAD REPORT")
print("=" * 55)

print(f"Total requested : {len(IMAGES)}")
print(f"Downloaded      : {downloaded}")
print(f"Already exists  : {existing}")
print(f"Failed          : {len(failed)}")

if failed:
    print("\nREMAINING MISSING IMAGES:")

    for filename in failed:
        print(filename)

print(f"\nImages saved in:\n{DESTINATION}")
