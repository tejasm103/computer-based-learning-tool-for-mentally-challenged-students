
import json
import time
import html
import re
import urllib.request
import urllib.parse

from pathlib import Path
from io import BytesIO

from PIL import Image, ImageOps


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

IMAGE_ROOT = (
    PROJECT_ROOT
    / "frontend"
    / "assets"
    / "images"
    / "lessons"
)

API = "https://commons.wikimedia.org/w/api.php"

HEADERS = {
    "User-Agent": "MindVerseLearning/2.0 educational image downloader"
}


# ==========================================
# MISSING PHOTOGRAPHS
# ==========================================

TARGETS = {

    "english/dog.jpg": [
        "Golden retriever",
        "Domestic dog",
        "Labrador retriever",
        "Dog"
    ],

    "english/kite.jpg": [
        "Flying kite",
        "Diamond kite",
        "Kite flying"
    ],

    "english/ice.jpg": [
        "Ice cubes",
        "Ice cube",
        "Ice in glass"
    ],

    "english/van.jpg": [
        "Passenger van",
        "Toyota Hiace",
        "Minivan",
        "Volkswagen Transporter"
    ],

    "english/zebra.jpg": [
        "Plains zebra",
        "Equus quagga",
        "Zebra"
    ],

    "animals/cow.jpg": [
        "Dairy cow",
        "Holstein cow",
        "Domestic cattle",
        "Cow"
    ],

    "animals/dog.jpg": [
        "Labrador retriever",
        "Beagle dog",
        "Domestic dog"
    ],

    "animals/horse.jpg": [
        "Brown horse",
        "Domestic horse",
        "Equus caballus",
        "Horse"
    ],

    "colours/yellow.jpg": [
        "Yellow sunflower",
        "Helianthus annuus flower",
        "Yellow rose",
        "Yellow flower"
    ],

}


ALLOWED_LICENSES = {
    "CC0",
    "Public domain",
    "CC BY 2.0",
    "CC BY 2.5",
    "CC BY 3.0",
    "CC BY 4.0",
    "CC BY-SA 2.0",
    "CC BY-SA 2.5",
    "CC BY-SA 3.0",
    "CC BY-SA 4.0",
}


ALLOWED_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
}


# ==========================================
# NETWORK REQUEST
# ==========================================

def fetch(url, limit=25_000_000):

    request = urllib.request.Request(
        url,
        headers=HEADERS
    )

    with urllib.request.urlopen(
        request,
        timeout=40
    ) as response:

        data = response.read(limit + 1)

        if len(data) > limit:
            raise ValueError("File too large")

        return data


# ==========================================
# IMAGE SEARCH
# ==========================================

def search_images(query):

    params = {

        "action": "query",
        "generator": "search",
        "gsrsearch": query + " filetype:bitmap",
        "gsrnamespace": 6,
        "gsrlimit": 20,
        "prop": "imageinfo",
        "iiprop": "url|mime|extmetadata",
        "iiurlwidth": 800,
        "format": "json",

    }

    url = API + "?" + urllib.parse.urlencode(params)

    result = json.loads(fetch(url))

    pages = result.get(
        "query", {}
    ).get(
        "pages", {}
    )

    return sorted(
        pages.values(),
        key=lambda page: page.get("index", 999)
    )


def metadata_value(metadata, key):

    value = metadata.get(
        key, {}
    ).get(
        "value", ""
    )

    value = re.sub(
        r"<[^>]+>",
        "",
        str(value)
    )

    return html.unescape(value).strip()


# ==========================================
# VALIDATE LOCAL IMAGE
# ==========================================

def valid_image(path):

    if not path.exists():
        return False

    try:

        with Image.open(path) as image:
            image.verify()

        return True

    except Exception:

        return False


# ==========================================
# DOWNLOAD AND CONVERT
# ==========================================

def download_photo(queries, destination):

    for query in queries:

        print(f"Searching: {query}")

        try:

            pages = search_images(query)

        except Exception as error:

            print(f"Search failed: {error}")

            time.sleep(5)
            continue

        for page in pages:

            info_list = page.get("imageinfo", [])

            if not info_list:
                continue

            info = info_list[0]

            if info.get("mime") not in ALLOWED_TYPES:
                continue

            metadata = info.get("extmetadata", {})

            license_name = metadata_value(
                metadata,
                "LicenseShortName"
            )

            if license_name not in ALLOWED_LICENSES:
                continue

            artist = metadata_value(
                metadata,
                "Artist"
            )

            if (
                license_name.startswith("CC BY")
                and not artist
            ):
                continue

            image_url = info.get(
                "thumburl"
            ) or info.get("url")

            if not image_url:
                continue

            temporary = destination.with_suffix(
                ".tmp.jpg"
            )

            try:

                raw = fetch(image_url)

                with Image.open(BytesIO(raw)) as source:

                    image = ImageOps.exif_transpose(
                        source
                    ).convert("RGBA")

                    if min(image.size) < 200:
                        continue

                    image.thumbnail((800, 800))

                    background = Image.new(
                        "RGB",
                        image.size,
                        "white"
                    )

                    background.paste(
                        image,
                        mask=image.getchannel("A")
                    )

                    background.save(
                        temporary,
                        format="JPEG",
                        quality=90,
                        optimize=True
                    )

                if not valid_image(temporary):
                    continue

                temporary.replace(destination)

                return {

                    "file": destination.relative_to(
                        IMAGE_ROOT
                    ).as_posix(),

                    "title": page.get("title", ""),

                    "artist": artist,

                    "license": license_name,

                    "license_url": metadata_value(
                        metadata,
                        "LicenseUrl"
                    ),

                    "source": info.get(
                        "descriptionurl", ""
                    ),

                    "image_url": image_url,

                    "changes": (
                        "Resized and converted to JPEG"
                    ),

                }

            except Exception as error:

                print(f"Candidate failed: {error}")

                time.sleep(3)

            finally:

                if temporary.exists():
                    temporary.unlink()

        time.sleep(3)

    return None


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    IMAGE_ROOT.mkdir(
        parents=True,
        exist_ok=True
    )

    attribution_file = (
        IMAGE_ROOT / "image_attributions.json"
    )

    records = {}

    if attribution_file.exists():

        records = json.loads(
            attribution_file.read_text(
                encoding="utf-8"
            )
        )

    downloaded = 0
    skipped = 0
    failed = []

    print("=" * 50)
    print("MINDVERSE MISSING IMAGE REPAIR")
    print("=" * 50)

    for index, (filename, queries) in enumerate(
        TARGETS.items(),
        start=1
    ):

        destination = IMAGE_ROOT / filename

        destination.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        print(
            f"\n[{index}/{len(TARGETS)}] {filename}"
        )

        if valid_image(destination):

            print("Already available")

            skipped += 1
            continue

        result = download_photo(
            queries,
            destination
        )

        if result:

            records[filename] = result

            attribution_file.write_text(
                json.dumps(
                    records,
                    indent=4,
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

            downloaded += 1

            print("SUCCESS: Image downloaded")

        else:

            failed.append(filename)

            print("FAILED: No suitable image found")

        time.sleep(3)

    print("\n" + "=" * 50)

    print("FINAL REPAIR REPORT")

    print("=" * 50)

    print(f"Expected: {len(TARGETS)}")
    print(f"Downloaded: {downloaded}")
    print(f"Already available: {skipped}")
    print(f"Failed: {len(failed)}")

    if failed:

        print("\nRemaining missing photographs:")

        for filename in failed:

            print(filename)

    print(f"\nImage directory: {IMAGE_ROOT}")


if __name__ == "__main__":

    main()
