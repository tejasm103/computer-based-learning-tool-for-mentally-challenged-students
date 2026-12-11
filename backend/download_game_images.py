import requests
from pathlib import Path
from PIL import Image
from io import BytesIO
from datetime import datetime
import shutil
import json
import time
import os

# ==========================================
# MINDVERSE - FINAL GAME IMAGE REPLACEMENT
# ==========================================

FOLDER = Path(
    r"D:\student\frontend\assets\images\games"
)

BACKUP = Path(
    r"D:\student\game_image_backup"
) / datetime.now().strftime("%Y%m%d_%H%M%S")

FOLDER.mkdir(parents=True, exist_ok=True)
BACKUP.mkdir(parents=True, exist_ok=True)

API = "https://commons.wikimedia.org/w/api.php"

HEADERS = {
    "User-Agent": "MindVerseEducationalProject/3.0"
}

# ==========================================
# REPLACE ONLY THREE IMAGES
# ==========================================

GAMES = {

    "colour-find": [
        'intitle:"colored pencils"',
        'intitle:"coloured pencils"',
        'intitle:"crayons"'
    ],

    "daily-routine": [
        'intitle:"breakfast table"',
        'intitle:"morning breakfast"',
        'intitle:"toothbrush and toothpaste"'
    ],

    "odd-one-out": [
        'intitle:"red and green apples"',
        'intitle:"apple varieties"',
        'intitle:"different apples"'
    ]

}

session = requests.Session()
session.headers.update(HEADERS)

manifest = FOLDER / "image_attribution.json"

if manifest.exists():

    records = json.loads(
        manifest.read_text(encoding="utf-8")
    )

    shutil.copy2(
        manifest,
        BACKUP / manifest.name
    )

else:

    records = []


# ==========================================
# SAVE ATTRIBUTION
# ==========================================

def save_manifest():

    manifest.write_text(
        json.dumps(
            records,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )


# ==========================================
# DOWNLOAD AND REVIEW IMAGE
# ==========================================

def download_image(name, queries):

    destination = FOLDER / f"{name}.jpg"

    temporary = BACKUP / f"{name}.preview.jpg"

    old_sources = {
        record.get("source")
        for record in records
        if record.get("file") == destination.name
    }

    reviewed_sources = set()

    if destination.exists():

        shutil.copy2(
            destination,
            BACKUP / destination.name
        )

        print(f"BACKUP CREATED: {name}")

    for query in queries:

        print(f"\nSearching: {query}")

        try:

            response = session.get(
                API,
                params={
                    "action": "query",
                    "generator": "search",
                    "gsrsearch": (
                        query + " filetype:bitmap"
                    ),
                    "gsrnamespace": 6,
                    "gsrlimit": 20,
                    "prop": "imageinfo",
                    "iiprop": "url|extmetadata",
                    "iiurlwidth": 1000,
                    "format": "json"
                },
                timeout=30
            )

            response.raise_for_status()

            pages = response.json().get(
                "query", {}
            ).get("pages", {})

            candidates = sorted(
                pages.values(),
                key=lambda page: page.get(
                    "index", 999
                )
            )

            for page in candidates:

                try:

                    info = page["imageinfo"][0]

                    metadata = info.get(
                        "extmetadata", {}
                    )

                    title = page.get("title", "")

                    source = info.get(
                        "descriptionurl", ""
                    )

                    if source in old_sources:
                        continue

                    if source in reviewed_sources:
                        continue

                    reviewed_sources.add(source)

                    license_name = metadata.get(
                        "LicenseShortName", {}
                    ).get("value", "")

                    allowed = (
                        license_name.startswith("CC BY")
                        or license_name.startswith("CC0")
                        or license_name == "Public domain"
                    )

                    if not allowed:
                        continue

                    unwanted = [
                        "diagram",
                        "logo",
                        "icon",
                        "map",
                        "screenshot",
                        "symbol",
                        "poster",
                        "flag",
                        "clipart",
                        "drawing"
                    ]

                    if any(
                        word in title.lower()
                        for word in unwanted
                    ):
                        continue

                    url = info.get(
                        "thumburl",
                        info["url"]
                    )

                    photo = session.get(
                        url,
                        timeout=30
                    )

                    photo.raise_for_status()

                    image = Image.open(
                        BytesIO(photo.content)
                    ).convert("RGB")

                    if min(image.size) < 350:
                        continue

                    image.thumbnail((1200, 1200))

                    image.save(
                        temporary,
                        "JPEG",
                        quality=95
                    )

                    with Image.open(temporary) as check:
                        check.verify()

                    # ==================================
                    # PREVIEW BEFORE REPLACEMENT
                    # ==================================

                    print("\n" + "-" * 50)
                    print(f"GAME: {name}")
                    print(f"IMAGE: {title}")
                    print(f"LICENSE: {license_name}")
                    print(f"SOURCE: {source}")
                    print("-" * 50)

                    os.startfile(str(temporary))

                    choice = input(
                        "\nAccept image? "
                        "[Y = Yes / N = Next / S = Skip game]: "
                    ).strip().lower()

                    if choice == "s":

                        print(f"SKIPPED: {name}")
                        return False

                    if choice != "y":

                        print("Rejected. Searching next image.")
                        continue

                    # ==================================
                    # REPLACE APPROVED IMAGE
                    # ==================================

                    shutil.copy2(
                        temporary,
                        destination
                    )

                    records[:] = [
                        record
                        for record in records
                        if record.get("file")
                        != destination.name
                    ]

                    records.append({

                        "file": destination.name,

                        "title": title,

                        "artist": metadata.get(
                            "Artist", {}
                        ).get("value", ""),

                        "license": license_name,

                        "license_url": metadata.get(
                            "LicenseUrl", {}
                        ).get("value", ""),

                        "source": source,

                        "image_url": url,

                        "changes": (
                            "Resized and converted to JPEG"
                        ),

                        "review_status": "approved"

                    })

                    save_manifest()

                    print(f"\nREPLACED: {name}")

                    return True

                except Exception as error:

                    print(f"Skipped candidate: {error}")
                    continue

        except Exception as error:

            print(f"Search error: {error}")

        time.sleep(2)

    print(f"\nREPLACEMENT FAILED: {name}")

    if destination.exists():
        print("Previous image preserved.")

    return False


# ==========================================
# START REPLACEMENT
# ==========================================

print("=" * 55)
print("MINDVERSE FINAL GAME IMAGE REPLACEMENT")
print("=" * 55)

successful = 0
failed = []

for name, queries in GAMES.items():

    print("\n" + "-" * 55)
    print(f"Processing: {name}")
    print("-" * 55)

    if download_image(name, queries):

        successful += 1

    else:

        failed.append(name)

    time.sleep(2)


# ==========================================
# FINAL REPORT
# ==========================================

print("\n" + "=" * 55)
print("FINAL REPLACEMENT REPORT")
print("=" * 55)

print(f"Requested replacements: {len(GAMES)}")

print(
    f"Successfully replaced: "
    f"{successful}/{len(GAMES)}"
)

print(f"Failed or skipped: {len(failed)}")

print(
    f"Total JPG images: "
    f"{len(list(FOLDER.glob('*.jpg')))}"
)

print(f"Backup folder: {BACKUP}")

if failed:

    print("\nImages requiring attention:")

    for name in failed:
        print(f" - {name}")

print("\nAll other 12 game covers remain unchanged.")
print("=" * 55)