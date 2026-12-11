
from pathlib import Path
from datetime import datetime
import json
import shutil

from PIL import Image

from django.core.management.base import BaseCommand
from apps.curriculum.models import Lesson, LessonContent

import fix_missing_images as downloader


ROOT = Path(__file__).resolve().parents[5]

FRONTEND = ROOT / "frontend"

IMAGE_ROOT = FRONTEND / "assets/images/lessons"

DESTINATION = IMAGE_ROOT / "hindi"

PREVIEW = ROOT / "hindi_image_preview"

BACKUP = (
    ROOT / "image_backups"
    / datetime.now().strftime("hindi_%Y%m%d_%H%M%S")
)


IMAGES = {

    "bear": "Living brown bear animal",

    "cart": "Traditional Indian wooden handcart",

    "door": "Wooden residential house door",

    "drum": "Traditional Indian musical drum",

    "flower-pot": "Flower plant in terracotta pot",

    "forest": "Green natural forest trees",

    "goat": "Living domestic goat animal",

    "heel": "Human foot heel educational illustration",

    "human-body": "Human body educational diagram",

    "laddu": "Indian sweet laddu food",

    "mortar": "Traditional mortar and pestle",

    "owl": "Living owl bird portrait",

    "plate": "Round stainless steel plate",

    "pomegranate": "Fresh whole pomegranate fruit",

    "ship": "Passenger ship sailing on water",

    "spectacles": "Eyeglasses spectacles",

    "sugarcane": "Fresh sugarcane stalks",

    "tamarind": "Fresh tamarind fruit pods",

    "tap": "Water tap faucet",

    "triangle": "Simple geometric triangle",

    "woman": "Indian adult woman portrait",

    "wool": "Ball of knitting wool yarn",

    "yoga": "Seated yoga educational illustration",

    # Matras pictures

    "lotus": "Pink lotus flower",

    "necklace": "Traditional flower garland",

    "book": "Open school textbook",

    "fish": "Living fish underwater",

    "rose": "Red rose flower",

    "flower": "Fresh flower",

    "tree": "Green tree",

    "apple": "Fresh red apple",

    "myna": "Living common myna bird",

    "peacock": "Living Indian peacock",

    "crow": "Living house crow bird",

    "grapes": "Fresh bunch of grapes",

}


MATRAS = {

    "matra-01": "lotus",
    "matra-02": "necklace",
    "matra-03": "book",
    "matra-04": "fish",
    "matra-05": "rose",
    "matra-06": "flower",
    "matra-07": "tree",
    "matra-08": "apple",
    "matra-09": "myna",
    "matra-10": "peacock",
    "matra-11": "crow",
    "matra-12": "grapes",

}


ALPHABET_IMAGES = {

    "अनार": "pomegranate",
    "आम": "mango",
    "इमली": "tamarind",
    "ईख": "sugarcane",
    "उल्लू": "owl",
    "ऊन": "wool",
    "ऋषि": "sage",
    "एड़ी": "heel",
    "ऐनक": "spectacles",
    "ओखली": "mortar",
    "औरत": "woman",
    "अंगूर": "grapes",
    "कमल": "lotus",
    "खरगोश": "rabbit",
    "गमला": "flower-pot",
    "घर": "house",
    "चम्मच": "spoon",
    "छाता": "umbrella",
    "जहाज": "ship",
    "झरना": "waterfall",
    "टमाटर": "tomato",
    "ठेला": "cart",
    "डमरू": "drum",
    "ढोल": "drum",
    "तरबूज": "watermelon",
    "थाली": "plate",
    "दरवाजा": "door",
    "नल": "tap",
    "पतंग": "kite",
    "फल": "fruit",
    "बकरी": "goat",
    "भालू": "bear",
    "मछली": "fish",
    "योग": "yoga",
    "रथ": "chariot",
    "लड्डू": "laddu",
    "वन": "forest",
    "शेर": "lion",
    "सेब": "apple",
    "हाथी": "elephant",
    "त्रिकोण": "triangle",
    "ज्ञान": "book",

}


def valid_image(path):

    try:

        if not path.is_file():
            return False

        with Image.open(path) as image:

            image.verify()

        return True

    except Exception:

        return False


def find_image(name):

    folders = [
        "hindi",
        "english",
        "kannada",
        "animals",
        "fruits",
        "colours",
    ]

    for folder in folders:

        path = IMAGE_ROOT / folder / f"{name}.jpg"

        if valid_image(path):

            return path

    return None


class Command(BaseCommand):

    help = "Repair missing Hindi lesson images"

    def handle(self, *args, **options):

        DESTINATION.mkdir(
            parents=True,
            exist_ok=True
        )

        PREVIEW.mkdir(
            parents=True,
            exist_ok=True
        )

        BACKUP.mkdir(
            parents=True,
            exist_ok=True
        )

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

        downloaded = 0
        existing = 0
        failed = []

        self.stdout.write(
            "\nDOWNLOADING HINDI IMAGES"
        )

        for name, query in IMAGES.items():

            destination = (
                DESTINATION / f"{name}.jpg"
            )

            if find_image(name):

                existing += 1

                self.stdout.write(
                    f"EXISTS: {name}"
                )

                continue

            temporary = (
                PREVIEW / f"{name}.jpg"
            )

            temporary.unlink(missing_ok=True)

            try:

                result = downloader.download_photo(
                    [
                        query,
                        query + " photograph",
                        query + " Wikimedia Commons",
                    ],
                    temporary
                )

                if not result or not valid_image(
                    temporary
                ):

                    failed.append(name)

                    self.stdout.write(
                        f"FAILED: {name}"
                    )

                    continue

                self.stdout.write(
                    f"Candidate: {temporary}"
                )

                approval = input(
                    "Open the image and check it. "
                    "Install this image? (y/n): "
                ).strip().lower()

                if approval != "y":

                    failed.append(name)
                    continue

                if destination.exists():

                    shutil.copy2(
                        destination,
                        BACKUP / destination.name
                    )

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

                downloaded += 1

                self.stdout.write(
                    self.style.SUCCESS(
                        f"DOWNLOADED: {name}"
                    )
                )

            except Exception as error:

                failed.append(name)

                self.stdout.write(
                    f"ERROR: {name}: {error}"
                )

        # Update lesson database

        updated = 0

        lessons = Lesson.objects.filter(
            chapter__subject__slug="hindi"
        ).select_related("chapter")

        for lesson in lessons:

            image_name = None

            if lesson.chapter.slug == "matras":

                image_name = MATRAS.get(
                    lesson.slug
                )

            elif lesson.chapter.slug == "varnamala":

                parts = lesson.title.split("—", 1)

                if len(parts) == 2:

                    word = parts[1].strip()

                    image_name = ALPHABET_IMAGES.get(
                        word
                    )

            elif lesson.title.startswith("शरीर के अंग"):

                image_name = "human-body"

            if not image_name:

                continue

            path = find_image(image_name)

            if not path:

                continue

            relative = path.relative_to(
                FRONTEND
            ).as_posix()

            lesson.thumbnail = relative

            lesson.save(
                update_fields=["thumbnail"]
            )

            content = LessonContent.objects.filter(
                lesson=lesson,
                content_type="text"
            ).order_by("order").first()

            if content:

                content.image = relative

                content.image_alt = lesson.title

                content.save(
                    update_fields=[
                        "image",
                        "image_alt"
                    ]
                )

            updated += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"IMAGE ATTACHED: {lesson.title}"
                )
            )

        self.stdout.write("\n" + "=" * 45)
        self.stdout.write("HINDI IMAGE REPAIR REPORT")
        self.stdout.write("=" * 45)

        self.stdout.write(
            f"Downloaded: {downloaded}"
        )

        self.stdout.write(
            f"Existing: {existing}"
        )

        self.stdout.write(
            f"Lessons updated: {updated}"
        )

        self.stdout.write(
            f"Missing or rejected: {len(failed)}"
        )

        for name in failed:

            self.stdout.write(
                f"MISSING: {name}.jpg"
            )

        self.stdout.write(
            f"Backup: {BACKUP}"
        )
