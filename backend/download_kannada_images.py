
from pathlib import Path
import json
import shutil

import fix_missing_images as downloader


ROOT = Path(__file__).resolve().parent.parent

LESSON_ROOT = (
    ROOT / "frontend" / "assets" / "images" / "lessons"
)

DESTINATION = LESSON_ROOT / "kannada"

DESTINATION.mkdir(parents=True, exist_ok=True)


IMAGES = {

    # VOWELS

    "king": [
        "Indian king historical portrait",
        "Maharaja royal portrait painting",
    ],

    "elephant": [
        "Indian elephant full body",
        "Asian elephant photograph",
    ],

    "mouse": [
        "House mouse animal photograph",
        "Mus musculus mouse",
    ],

    "swimming": [
        "Swimming pool swimmer",
        "Freestyle swimming sport",
    ],

    "ring": [
        "Gold finger ring",
        "Gold jewellery ring",
    ],

    "meal": [
        "South Indian vegetarian thali",
        "Indian meal plate",
    ],

    "sage": [
        "Indian rishi traditional painting",
        "Ancient Indian sage illustration",
    ],

    "leaf": [
        "Single green leaf",
        "Green plant leaf close up",
    ],

    "ladder": [
        "Wooden ladder",
        "Standing ladder",
    ],

    "five": [
        "Five apples in a row",
        "Five apples",
    ],

    "camel": [
        "Camel full body",
        "Dromedary camel standing",
    ],

    "reading": [
        "Student reading a book",
        "Person reading book",
    ],

    "medicine": [
        "Medicine packaging pharmacy",
    ],

    "shop": [
        "Indian fruit shop",
        "Fruit market stall",
    ],


    # CONSONANTS

    "lotus": [
        "Pink lotus flower",
        "Nelumbo nucifera flower",
    ],

    "rhinoceros": [
        "Indian rhinoceros full body",
        "Rhinoceros unicornis",
    ],

    "clock": [
        "Analog wall clock",
        "Clock face",
    ],

    "bell": [
        "Brass hand bell",
        "Metal handbell",
    ],

    "spoon": [
        "Stainless steel spoon",
        "Single spoon",
    ],

    "umbrella": [
        "Open umbrella",
        "Colourful umbrella",
    ],

    "deer": [
        "Spotted deer full body",
        "Chital deer",
    ],

    "waterfall": [
        "Waterfall in forest",
        "Natural waterfall",
    ],

    "tomato": [
        "Red tomato fruit",
        "Single ripe tomato",
    ],

    "police-station": [
        "Police station building India",
    ],

    "box": [
        "Cardboard storage box",
        "Wooden box",
    ],

    "vegetables": [
        "Fresh assorted vegetables",
        "Vegetable basket",
    ],

    "boat": [
        "Wooden rowing boat",
        "Small boat on lake",
    ],

    "flag": [
        "Indian national flag photograph",
    ],

    "dog": [
        "Domestic dog full body",
        "Dog animal photograph",
    ],

    "pigeon": [
        "Rock pigeon bird",
        "Columba livia pigeon",
    ],

    "fruit": [
        "Fresh fruit basket",
        "Assorted fruits",
    ],

    "banana": [
        "Yellow banana fruit",
        "Bunch of bananas",
    ],

    "earth": [
        "Earth blue marble NASA",
        "Planet Earth photograph",
    ],

    "house": [
        "Residential house exterior",
        "Small Indian house",
    ],

    "machine": [
        "Sewing machine",
        "Manual sewing machine",
    ],

    "chariot": [
        "Traditional Indian chariot",
        "Wooden temple chariot",
    ],

    "tumbler": [
        "Stainless steel drinking tumbler",
        "Metal drinking cup",
    ],

    "aeroplane": [
        "Passenger airplane side view",
        "Commercial aircraft",
    ],

    "school": [
        "Indian school building",
        "School building exterior",
    ],

    "apple": [
        "Single red apple fruit",
        "Red apple white background",
    ],

    "cow": [
        "Domestic cow full body",
        "Cow standing field",
    ],


    # WORD BUILDING AND READING

    "parrot": [
        "Rose ringed parakeet",
        "Green parrot bird",
    ],

    "colours": [
        "Colour pencils arranged rainbow",
        "Colour samples",
    ],

    "family": [
        "Family sitting together",
    ],

    "human-body": [
        "Human body external anatomy illustration",
    ],

    "book": [
        "Open book",
        "School textbook",
    ],

    "calendar": [
        "Calendar days of week",
        "Monthly calendar",
    ],

    "student": [
        "Student studying classroom",
    ],

    "garden": [
        "Flower garden",
        "Green public garden",
    ],

    "handwashing": [
        "Hand washing with soap",
        "Washing hands under tap",
    ],

    "friends": [
        "Students learning together",
        "Friends studying together",
    ],

    "greeting": [
        "Namaste greeting gesture",
    ],

    "teacher": [
        "Teacher teaching classroom",
    ],

    "water": [
        "Glass of drinking water",
    ],

    "emotions": [
        "Facial expressions educational illustration",
    ],

}


def main():

    copied = 0
    downloaded = 0
    existing = 0
    failed = []

    records = []

    attribution_file = (
        DESTINATION / "image_attributions.json"
    )

    if attribution_file.exists():

        try:
            records = json.loads(
                attribution_file.read_text(
                    encoding="utf-8"
                )
            )
        except (ValueError, OSError):
            raise RuntimeError(
                "Existing attribution file needs review."
            )

    for name, queries in IMAGES.items():

        destination = DESTINATION / f"{name}.jpg"

        print(f"\nProcessing: {name}")

        # Preserve valid existing images.

        if downloader.valid_image(destination):

            existing += 1
            print("Already available")
            continue

        # Reuse images from other learning subjects.

        source = next(
            (
                path
                for path in LESSON_ROOT.rglob(
                    f"{name}.jpg"
                )
                if path.parent != DESTINATION
                and downloader.valid_image(path)
            ),
            None,
        )

        if source:

            shutil.copy2(source, destination)

            records.append({
                "file": destination.name,
                "reused_from": str(
                    source.relative_to(LESSON_ROOT)
                ),
                "note": (
                    "Retain original source attribution."
                ),
            })

            copied += 1
            print(f"Copied: {source.name}")
            continue

        # Download missing photographs.

        try:

            result = downloader.download_photo(
                queries,
                destination,
            )

            if result and downloader.valid_image(
                destination
            ):

                records.append(result)

                downloaded += 1

                print("Downloaded successfully")

            else:

                failed.append(name)

                print("Image not found")

        except Exception as error:

            failed.append(name)

            print(f"Error: {error}")

    attribution_file.write_text(
        json.dumps(
            records,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print("\n" + "=" * 50)
    print("KANNADA IMAGE REPORT")
    print("=" * 50)

    print(f"Required images: {len(IMAGES)}")
    print(f"Existing images: {existing}")
    print(f"Reused images: {copied}")
    print(f"Downloaded images: {downloaded}")
    print(f"Missing images: {len(failed)}")

    if failed:

        print("\nMissing filenames:")

        for name in failed:
            print(f"{name}.jpg")


if __name__ == "__main__":
    main()
