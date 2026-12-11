import os
import time
import json
import html
import re
import io
import django
import requests

from pathlib import Path
from PIL import Image, ImageOps

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from django.db import transaction
from django.utils.text import slugify

from apps.curriculum.models import Lesson, LessonContent
from seed_missing_lessons import CURRICULUM


# ==========================================
# CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

FRONTEND = ROOT / "frontend"

IMAGE_ROOT = (
    FRONTEND / "assets" / "images" / "lessons"
)

IMAGE_ROOT.mkdir(
    parents=True,
    exist_ok=True
)

MANIFEST = IMAGE_ROOT / "new_lesson_attribution.json"

API = "https://commons.wikimedia.org/w/api.php"

SESSION = requests.Session()

SESSION.headers.update({
    "User-Agent": (
        "MindVerseEducationalProject/1.0 "
        "(local educational image downloader)"
    )
})

MAX_BYTES = 15 * 1024 * 1024

Image.MAX_IMAGE_PIXELS = 25000000


# ==========================================
# ACCURATE IMAGE SEARCH KEYWORDS
# ==========================================

SEARCH_TERMS = {

    "Primary Colours": "red yellow blue paint",
    "Secondary Colours": "orange green purple paint",
    "Colours Around Us": "colorful everyday objects",
    "Light and Dark Colours": "color value paint chart",

    "Circle": "circle geometric shape",
    "Square": "square geometric shape",
    "Triangle": "triangle geometric shape",
    "Rectangle": "rectangle geometric shape",

    "Domestic Animals": "domestic dog cat cow",
    "Wild Animals": "wild elephants wildlife",
    "Farm Animals": "farm sheep cows",
    "Animal Homes": "rabbit burrow animal habitat",

    "Common Birds": "sparrow pigeon birds",
    "Parts of a Bird": "bird anatomy illustration",
    "Bird Sounds": "singing bird",
    "Bird Nests": "bird nest eggs",

    "Common Fruits": "fresh assorted fruits",
    "Fruit Colours": "colorful fruits assortment",
    "Fruit Seeds": "apple fruit seeds",
    "Washing Fruits": "washing fruit water",

    "Common Vegetables": "fresh assorted vegetables",
    "Root Vegetables": "carrot radish beetroot",
    "Leafy Vegetables": "spinach cabbage leaves",
    "Vegetable Identification": "vegetable market display",

    "External Body Parts": "human body anatomy diagram",
    "Hands and Fingers": "human hand fingers",
    "Legs and Feet": "human legs feet anatomy",
    "Internal Organs": "human internal organs diagram",

    "Sense of Sight": "human eye",
    "Sense of Hearing": "human external ear",
    "Smell and Taste": "nose tongue senses illustration",
    "Sense of Touch": "hand touching fabric",

    "Handwashing": "hand washing soap water",
    "Brushing Teeth": "toothbrush brushing teeth",
    "Bathing and Clean Clothes": "clean towels folded clothes",
    "Coughing and Sneezing": "cover cough elbow illustration",

    "Morning Routine": "breakfast morning routine",
    "School Routine": "school classroom books",
    "Evening Routine": "family reading books",
    "Bedtime Routine": "bed pillow bedroom",

    "Traffic Lights": "traffic signal red yellow green",
    "Zebra Crossing": "pedestrian zebra crossing",
    "Walking Safely": "pedestrian sidewalk",
    "School Bus Safety": "school bus",

    "Understanding Happiness": "happy facial expression",
    "Understanding Sadness": "sad facial expression",
    "Understanding Anger": "angry facial expression illustration",
    "Expressing Feelings": "emotion expression illustrations",

    "Greeting Others": "people waving greeting",
    "Please and Thank You": "polite greeting illustration",
    "Taking Turns": "people playing board game",
    "Respecting Personal Space": "personal space illustration",

    "Asking for Help": "teacher helping student",
    "Making Choices": "choosing fruits market",
    "Listening and Responding": "people conversation",
    "Saying Yes and No": "yes no symbols",

    "Parts of a Plant": "plant parts botanical diagram",
    "Plant Growth": "seed germination stages",
    "Importance of Trees": "green forest trees",
    "Caring for Plants": "watering potted plant",

    "The Sun": "Sun NASA photograph",
    "Planet Earth": "Earth blue marble NASA",
    "The Moon": "full moon photograph",
    "Eight Planets": "eight planets solar system diagram",

    "Parts of a Computer": "desktop computer keyboard monitor",
    "Using a Mouse": "computer mouse hand",
    "Using a Keyboard": "computer keyboard",
    "Opening and Closing Applications": "computer desktop application",

    "Private Information": "privacy lock illustration",
    "Safe Passwords": "password security illustration",
    "Unknown Messages": "phishing email illustration",
    "Reporting Online Problems": "online safety illustration",

    "Indian Coins": "Indian rupee coins",
    "Indian Currency Notes": "Indian rupee banknotes",
    "Buying an Item": "grocery shopping checkout",
    "Understanding Change": "Indian coins money",

    "Reading a Clock": "analogue wall clock",
    "Hours and Minutes": "clock face",
    "Days of the Week": "weekly calendar",
    "Using a Daily Schedule": "weekly planner schedule",

    "Organising Personal Belongings": "organized bookshelf",
    "Preparing a School Bag": "school backpack books",
    "Making a Shopping List": "grocery shopping list",
    "Asking for Daily Support": "person helping another person",

    "Picture Memory": "everyday objects arrangement",
    "Remembering Sequences": "sequence pattern illustration",
    "Matching Pairs": "matching pairs cards",
    "Missing Object": "objects arranged on table",

    "Odd One Out": "different colored objects",
    "Cause and Effect": "rain wet ground",
    "Sorting Objects": "sorted colored blocks",
    "Completing Patterns": "repeating geometric pattern",

    "Water Around Us": "river lake water",
    "Clean Surroundings": "clean park waste bins",
    "Weather and Seasons": "four seasons landscape",
    "Saving Water": "water tap",

    "Light and Shadows": "sunlight object shadow",
    "Sound": "musical instrument vibration",
    "Push and Pull": "push pull force illustration",
    "Floating and Sinking": "floating objects water",

    "Solids": "solid wooden blocks",
    "Liquids": "water in glass",
    "Gases": "inflated balloon air",
    "Changes in Water": "melting ice cubes",

    "National Flag of India": "Flag of India",
    "National Symbols": "Bengal tiger Indian peacock",
    "Common Occupations": "teacher farmer occupations",
    "Types of Transport": "bus train bicycle transport",

    "Drawing Straight Lines": "straight line drawing",
    "Drawing Basic Shapes": "basic geometric shapes",
    "Colouring Pictures": "colored pencils drawing",
    "Creative Drawing": "colorful garden drawing",

    "Alphabet Keys": "QWERTY keyboard",
    "Number Keys": "numeric keypad",
    "Space and Backspace": "computer keyboard spacebar",
    "Typing Simple Words": "hands typing keyboard",

    "What Is Coding": "computer programming screen",
    "Sequence of Instructions": "sequence flowchart",
    "Understanding Repetition": "programming loop flowchart",
    "Understanding Conditions": "decision flowchart"
}


# ==========================================
# LOAD IMAGE ATTRIBUTION
# ==========================================

if MANIFEST.exists():

    attribution = json.loads(
        MANIFEST.read_text(encoding="utf-8")
    )

else:

    attribution = {}


def clean_text(value):

    value = html.unescape(value or "")

    return re.sub(
        r"<[^>]+>",
        "",
        value
    ).strip()


def save_manifest():

    MANIFEST.write_text(

        json.dumps(
            attribution,
            indent=2,
            ensure_ascii=False
        ),

        encoding="utf-8"
    )


# ==========================================
# LICENSE CHECK
# ==========================================

def allowed_license(license_name):

    name = license_name.lower().strip()

    return (

        name == "public domain"

        or name == "cc0"

        or name.startswith("cc0 ")

        or name.startswith("cc by ")

        or name.startswith("cc by-sa ")

    )


# ==========================================
# SEARCH WIKIMEDIA COMMONS
# ==========================================

def search_images(query):

    params = {

        "action": "query",

        "generator": "search",

        "gsrsearch": query + " filetype:bitmap",

        "gsrnamespace": 6,

        "gsrlimit": 8,

        "prop": "imageinfo",

        "iiprop": "url|mime|extmetadata",

        "iiurlwidth": 1000,

        "format": "json",

        "formatversion": 2,

    }

    response = SESSION.get(
        API,
        params=params,
        timeout=25
    )

    response.raise_for_status()

    pages = response.json().get(
        "query", {}
    ).get("pages", [])

    pages.sort(
        key=lambda page: page.get("index", 999)
    )

    results = []

    for page in pages:

        information = page.get(
            "imageinfo", []
        )

        if not information:
            continue

        info = information[0]

        metadata = info.get(
            "extmetadata", {}
        )

        license_name = clean_text(

            metadata.get(
                "LicenseShortName", {}
            ).get("value", "")

        )

        if not allowed_license(license_name):
            continue

        if info.get("mime") not in [

            "image/jpeg",
            "image/png",
            "image/webp"

        ]:
            continue

        if metadata.get(
            "Restrictions", {}
        ).get("value"):
            continue

        url = info.get("thumburl")

        if not url:
            continue

        if not url.startswith(
            "https://upload.wikimedia.org/"
        ):
            continue

        results.append({

            "title": page.get("title", ""),

            "url": url,

            "source": info.get(
                "descriptionurl", ""
            ),

            "license": license_name,

            "license_url": metadata.get(
                "LicenseUrl", {}
            ).get("value", ""),

            "author": clean_text(
                metadata.get(
                    "Artist", {}
                ).get("value", "")
            ),

        })

    return results


# ==========================================
# DOWNLOAD AND OPTIMIZE IMAGE
# ==========================================

def download_image(url, destination):

    with SESSION.get(

        url,

        timeout=30,

        stream=True

    ) as response:

        response.raise_for_status()

        data = bytearray()

        for chunk in response.iter_content(
            chunk_size=65536
        ):

            data.extend(chunk)

            if len(data) > MAX_BYTES:

                raise ValueError(
                    "Image exceeds size limit"
                )

    with Image.open(io.BytesIO(data)) as image:

        image = ImageOps.exif_transpose(image)

        if min(image.size) < 200:

            raise ValueError(
                "Image resolution too small"
            )

        image.thumbnail(
            (1000, 1000),
            Image.Resampling.LANCZOS
        )

        image = image.convert("RGB")

        image.save(
            destination,
            format="JPEG",
            quality=88,
            optimize=True
        )


# ==========================================
# CONNECT IMAGE TO DATABASE
# ==========================================

@transaction.atomic
def connect_image(lesson, image_path):

    relative_path = image_path.relative_to(
        FRONTEND
    ).as_posix()

    if not lesson.thumbnail:

        lesson.thumbnail = relative_path

        lesson.save(
            update_fields=["thumbnail"]
        )

    content = lesson.contents.order_by(
        "order", "id"
    ).first()

    if content and not content.image:

        content.image = relative_path

        content.image_alt = lesson.title

        content.save(
            update_fields=[
                "image",
                "image_alt"
            ]
        )


# ==========================================
# MAIN IMAGE DOWNLOADER
# ==========================================

def main():

    downloaded = 0
    skipped = 0
    connected = 0
    failed = []

    print("\nMINDVERSE LESSON IMAGE DOWNLOADER")

    print("=" * 55)

    for subject_slug, topics in CURRICULUM.items():

        folder = IMAGE_ROOT / subject_slug

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        print("\nSUBJECT:", subject_slug)

        for title, text in topics:

            lesson = Lesson.objects.filter(

                chapter__subject__slug=subject_slug,

                title__iexact=title

            ).first()

            if lesson is None:

                lesson = Lesson.objects.filter(

                    chapter__subject__slug=subject_slug,

                    slug=slugify(title)

                ).first()

            if lesson is None:

                failed.append(
                    f"{subject_slug}: {title} - lesson missing"
                )

                continue

            # Preserve existing images.

            if lesson.thumbnail or lesson.contents.exclude(
                image=""
            ).exists():

                print("SKIPPED:", title)

                skipped += 1

                continue

            destination = folder / (
                slugify(title) + ".jpg"
            )

            if destination.exists():

                print(
                    "Existing local image:",
                    destination
                )

                os.startfile(str(destination))

                answer = input(
                    "Connect this image? [y/n]: "
                ).strip().lower()

                if answer == "y":

                    connect_image(
                        lesson,
                        destination
                    )

                    connected += 1

                continue

            query = SEARCH_TERMS.get(
                title,
                title + " " + subject_slug
            )

            print("\nSearching:", title)

            accepted = False

            try:

                candidates = search_images(query)

                for candidate in candidates[:4]:

                    temporary = folder / (
                        slugify(title) + ".preview.jpg"
                    )

                    try:

                        download_image(

                            candidate["url"],

                            temporary

                        )

                        print(
                            "Candidate:",
                            candidate["title"]
                        )

                        print(
                            "License:",
                            candidate["license"]
                        )

                        print(
                            "Source:",
                            candidate["source"]
                        )

                        os.startfile(str(temporary))

                        answer = input(

                            "Accept [y], "
                            "next image [n], "
                            "skip lesson [s]: "

                        ).strip().lower()

                        if answer == "y":

                            temporary.replace(
                                destination
                            )

                            key = destination.relative_to(
                                FRONTEND
                            ).as_posix()

                            attribution[key] = {

                                **candidate,

                                "lesson": title,

                                "subject": subject_slug,

                                "modified":
                                    "Resized and converted to JPEG"

                            }

                            save_manifest()

                            connect_image(
                                lesson,
                                destination
                            )

                            downloaded += 1

                            connected += 1

                            accepted = True

                            print("SAVED:", destination)

                            break

                        if answer == "s":
                            break

                    except Exception as error:

                        print(
                            "Candidate failed:",
                            error
                        )

                    finally:

                        temporary.unlink(
                            missing_ok=True
                        )

                    time.sleep(1)

            except requests.RequestException as error:

                print(
                    "Network error:",
                    error
                )

            if not accepted:

                failed.append(
                    f"{subject_slug}: {title}"
                )

            time.sleep(1)

    report = ROOT / "missing_lesson_images.txt"

    report.write_text(

        "\n".join(failed),

        encoding="utf-8"

    )

    print("\n" + "=" * 55)

    print("IMAGE DOWNLOAD COMPLETE")

    print("=" * 55)

    print("New images downloaded:", downloaded)

    print("Existing images skipped:", skipped)

    print("Images connected:", connected)

    print("Images still required:", len(failed))

    print("Missing image report:", report)

    print("Attribution file:", MANIFEST)


if __name__ == "__main__":

    main()