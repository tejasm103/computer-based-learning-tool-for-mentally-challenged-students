
from pathlib import Path
import json

from PIL import Image, ImageOps, ImageDraw, ImageFont

import fix_missing_images as downloader


ROOT = Path(__file__).resolve().parent.parent

FRONTEND = ROOT / "frontend"

IMAGE_ROOT = FRONTEND / "assets/images/lessons"

DESTINATION = IMAGE_ROOT / "mathematics"

DESTINATION.mkdir(
    parents=True,
    exist_ok=True
)


IMAGES = {

    "books.jpg": [
        "School textbooks stacked",
        "Stack of books photograph",
    ],

    "bus.jpg": [
        "Indian public transport bus",
        "KSRTC passenger bus",
    ],

    "coin-1.jpg": [
        "India one rupee coin",
        "Indian 1 rupee coin",
    ],

    "coin-2.jpg": [
        "India two rupee coin",
        "Indian 2 rupee coin",
    ],

    "coin-5.jpg": [
        "India five rupee coin",
        "Indian 5 rupee coin",
    ],

    "coin-10.jpg": [
        "India ten rupee bimetallic coin",
        "Indian 10 rupee coin",
    ],

    "coins.jpg": [
        "Indian rupee coins collection",
        "Indian currency coins",
    ],

    "cups.jpg": [
        "Ceramic drinking cups",
        "Multiple tea cups",
    ],

    "fruit-shop.jpg": [
        "Indian fruit market stall",
        "Fresh fruit shop India",
    ],

    "half-apple.jpg": [
        "Apple cut in half",
        "Apple fruit cross section",
    ],

    "measuring-jug.jpg": [
        "Measuring jug kitchen",
        "Graduated measuring cup",
    ],

    "measuring-tape.jpg": [
        "Measuring tape",
        "Metric tape measure",
    ],

    "note-10.jpg": [
        "Indian 10 rupee banknote",
        "India ten rupees banknote",
    ],

    "note-20.jpg": [
        "Indian 20 rupee banknote",
        "India twenty rupees banknote",
    ],

    "note-50.jpg": [
        "Indian 50 rupee banknote",
        "India fifty rupees banknote",
    ],

    "note-100.jpg": [
        "Indian 100 rupee banknote",
        "India one hundred rupees banknote",
    ],

    "pencils.jpg": [
        "Wooden pencils photograph",
        "School pencils",
    ],

    "piggy-bank.jpg": [
        "Ceramic piggy bank",
        "Piggy bank savings",
    ],

    "pizza.jpg": [
        "Pizza cut into four slices",
        "Pizza slices overhead",
    ],

    "ruler.jpg": [
        "Metric ruler centimetres",
        "School ruler photograph",
    ],

    "shopping-basket.jpg": [
        "Grocery shopping basket",
        "Basket of groceries",
    ],

    "thermometer.jpg": [
        "Digital thermometer",
        "Medical thermometer photograph",
    ],

    "vegetable-shop.jpg": [
        "Vegetable market India",
        "Indian vegetable stall",
    ],

    "weighing-scale.jpg": [
        "Digital kitchen weighing scale",
        "Kitchen food scale",
    ],

}


ATTRIBUTION_FILE = (
    DESTINATION / "image_attributions.json"
)

records = []

if ATTRIBUTION_FILE.exists():

    records = json.loads(
        ATTRIBUTION_FILE.read_text(
            encoding="utf-8"
        )
    )


def save_attribution(record):

    global records

    filename = record["file"]

    records = [
        item for item in records
        if item.get("file") != filename
    ]

    records.append(record)

    ATTRIBUTION_FILE.write_text(
        json.dumps(
            records,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )


def download_images():

    downloaded = 0
    existing = 0
    failed = []

    print("\nDOWNLOADING REAL-WORLD IMAGES")
    print("=" * 50)

    for index, (filename, queries) in enumerate(
        IMAGES.items(), start=1
    ):

        destination = DESTINATION / filename

        print(
            f"\n[{index}/{len(IMAGES)}] {filename}"
        )

        if downloader.valid_image(destination):

            print("Already exists")

            existing += 1

            continue

        temporary = (
            DESTINATION / f"temp-{filename}"
        )

        try:

            result = downloader.download_photo(
                queries,
                temporary
            )

            if result and downloader.valid_image(
                temporary
            ):

                temporary.replace(destination)

                result["file"] = filename

                save_attribution(result)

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

    return downloaded, existing, failed


def find_apple():

    folders = [
        "mathematics",
        "fruits",
        "english",
        "kannada",
        "hindi",
    ]

    for folder in folders:

        path = IMAGE_ROOT / folder / "apple.jpg"

        if downloader.valid_image(path):

            return path

    return None


def load_font(size):

    font_paths = [

        Path("C:/Windows/Fonts/arialbd.ttf"),

        Path("C:/Windows/Fonts/arial.ttf"),

    ]

    for path in font_paths:

        if path.exists():

            return ImageFont.truetype(
                str(path),
                size
            )

    return ImageFont.load_default()


def generate_number_cards():

    apple_path = find_apple()

    if apple_path is None:

        print(
            "\nERROR: A real apple.jpg "
            "was not found."
        )

        return 0

    print("\nApple photograph:")
    print(apple_path)

    print(
        "\nVerify that this image contains "
        "exactly one apple."
    )

    approval = input(
        "Is the photograph correct? (y/n): "
    ).strip().lower()

    if approval != "y":

        print("Number card generation skipped.")

        return 0

    apple = Image.open(
        apple_path
    ).convert("RGB")

    apple = ImageOps.contain(
        apple,
        (140, 140)
    )

    number_font = load_font(100)

    label_font = load_font(30)

    generated = 0

    for number in range(11):

        canvas = Image.new(
            "RGB",
            (1000, 650),
            "white"
        )

        draw = ImageDraw.Draw(canvas)

        draw.rounded_rectangle(
            (15, 15, 985, 635),
            radius=30,
            outline="#D8CFF0",
            width=5
        )

        draw.text(
            (500, 90),
            str(number),
            font=number_font,
            fill="#302A4D",
            anchor="mm"
        )

        if number == 0:

            draw.rounded_rectangle(
                (300, 230, 700, 450),
                radius=20,
                outline="#BBBBBB",
                width=3
            )

            draw.text(
                (500, 340),
                "Empty",
                font=label_font,
                fill="#666666",
                anchor="mm"
            )

        else:

            rows = (number + 4) // 5

            for row in range(rows):

                remaining = number - row * 5

                count = min(5, remaining)

                spacing = 170

                start_x = (
                    1000 - count * spacing
                ) // 2

                y = 200 + row * 170

                for col in range(count):

                    x = start_x + col * spacing

                    canvas.paste(
                        apple,
                        (
                            x + (spacing - apple.width) // 2,
                            y
                        )
                    )

        label = (
            "0 apples"
            if number == 0
            else "1 apple"
            if number == 1
            else f"{number} apples"
        )

        draw.text(
            (500, 590),
            label,
            font=label_font,
            fill="#302A4D",
            anchor="mm"
        )

        filename = f"number-{number}.jpg"

        canvas.save(
            DESTINATION / filename,
            format="JPEG",
            quality=95
        )

        save_attribution({
            "file": filename,
            "source_asset": str(
                apple_path.relative_to(FRONTEND)
            ),
            "changes": (
                "Repeated source photograph "
                "and added number labels."
            ),
            "license": (
                "Retain the original apple "
                "photograph licence and credits."
            ),
        })

        generated += 1

        print(f"CREATED: {filename}")

    return generated


def main():

    print("=" * 50)

    print("MINDVERSE MATHEMATICS IMAGE LAB")

    print("=" * 50)

    downloaded, existing, failed = (
        download_images()
    )

    generated = generate_number_cards()

    print("\n" + "=" * 50)

    print("FINAL MATHEMATICS IMAGE REPORT")

    print("=" * 50)

    print(f"Downloaded: {downloaded}")

    print(f"Already exists: {existing}")

    print(f"Number cards created: {generated}")

    print(f"Download failures: {len(failed)}")

    missing = []

    expected = list(IMAGES.keys()) + [
        f"number-{n}.jpg"
        for n in range(11)
    ]

    for filename in expected:

        if not downloader.valid_image(
            DESTINATION / filename
        ):

            missing.append(filename)

    print(f"Remaining missing: {len(missing)}")

    for filename in missing:

        print(filename)

    print(f"\nSaved in:\n{DESTINATION}")


if __name__ == "__main__":

    main()
