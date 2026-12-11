
import json
import time
import urllib.request
import urllib.parse

from pathlib import Path
from io import BytesIO
from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parent.parent

IMAGE_ROOT = (
    ROOT / "frontend" / "assets" /
    "images" / "lessons"
)

API = "https://commons.wikimedia.org/w/api.php"

HEADERS = {
    "User-Agent": (
        "MindVerseLearning/1.0 "
        "(educational image downloader)"
    )
}


DATA = {

    "english": {
        "apple": "red apple fruit photograph",
        "ball": "football ball photograph",
        "cat": "domestic cat photograph",
        "dog": "domestic dog photograph",
        "elephant": "elephant animal photograph",
        "fish": "goldfish photograph",
        "grapes": "grapes fruit photograph",
        "house": "house exterior photograph",
        "ice": "ice cubes photograph",
        "jug": "water jug photograph",
        "kite": "flying kite photograph",
        "lion": "lion animal photograph",
        "mango": "mango fruit photograph",
        "nest": "bird nest photograph",
        "orange": "orange fruit photograph",
        "parrot": "green parrot photograph",
        "queen": "queen chess piece photograph",
        "rabbit": "rabbit animal photograph",
        "sun": "sun in sky photograph",
        "tree": "green tree photograph",
        "umbrella": "open umbrella photograph",
        "van": "passenger van photograph",
        "water": "glass of water photograph",
        "xylophone": "xylophone instrument photograph",
        "yak": "yak animal photograph",
        "zebra": "zebra animal photograph",
    },

    "animals": {
        "dog": "domestic dog photograph",
        "cat": "domestic cat photograph",
        "cow": "cow animal photograph",
        "elephant": "elephant animal photograph",
        "lion": "lion animal photograph",
        "tiger": "tiger animal photograph",
        "rabbit": "rabbit animal photograph",
        "horse": "horse animal photograph",
        "monkey": "monkey animal photograph",
        "giraffe": "giraffe animal photograph",
    },

    "fruits": {
        "apple": "red apple fruit photograph",
        "banana": "yellow banana fruit photograph",
        "mango": "ripe mango fruit photograph",
        "orange": "orange fruit photograph",
        "grapes": "grapes fruit photograph",
        "watermelon": "watermelon fruit photograph",
        "pineapple": "pineapple fruit photograph",
        "papaya": "papaya fruit photograph",
        "guava": "guava fruit photograph",
        "strawberry": "strawberry fruit photograph",
    },

    "colours": {
        "red": "red rose flower photograph",
        "blue": "blue toy ball photograph",
        "yellow": "yellow sunflower photograph",
        "green": "green leaf photograph",
        "orange": "orange pumpkin photograph",
        "purple": "purple flower photograph",
        "pink": "pink rose photograph",
        "white": "white flower photograph",
        "black": "black umbrella photograph",
        "brown": "brown wooden chair photograph",
    },

}


ALLOWED_LICENSES = {
    "CC0",
    "Public domain",
    "CC BY 4.0",
    "CC BY 3.0",
    "CC BY 2.0",
    "CC BY-SA 4.0",
    "CC BY-SA 3.0",
    "CC BY-SA 2.0",
}


def request_data(url, limit=20_000_000):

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
            raise ValueError("Response too large")

        return data


def search_images(query):

    params = {

        "action": "query",
        "generator": "search",
        "gsrsearch": query + " filetype:bitmap",
        "gsrnamespace": 6,
        "gsrlimit": 12,

        "prop": "imageinfo",

        "iiprop": (
            "url|mime|extmetadata"
        ),

        "iiurlwidth": 800,

        "format": "json",

    }

    url = API + "?" + urllib.parse.urlencode(params)

    data = json.loads(
        request_data(url)
    )

    return sorted(
        data.get("query", {}).get("pages", {}).values(),
        key=lambda page: page.get("index", 999)
    )


def metadata_value(metadata, key):

    return metadata.get(key, {}).get("value", "")


def download_image(query, destination):

    pages = search_images(query)

    for page in pages:

        info_list = page.get("imageinfo", [])

        if not info_list:
            continue

        info = info_list[0]

        if info.get("mime") != "image/jpeg":
            continue

        metadata = info.get("extmetadata", {})

        license_name = metadata_value(
            metadata,
            "LicenseShortName"
        )

        if license_name not in ALLOWED_LICENSES:
            continue

        image_url = info.get(
            "thumburl",
            info.get("url")
        )

        if not image_url:
            continue

        try:

            raw = request_data(image_url)

            with Image.open(BytesIO(raw)) as source:

                image = ImageOps.exif_transpose(
                    source
                ).convert("RGB")

                image.thumbnail((800, 800))

                if min(image.size) < 200:
                    continue

                image.save(
                    destination,
                    format="JPEG",
                    quality=88,
                    optimize=True
                )

            return {

                "file": destination.relative_to(
                    IMAGE_ROOT
                ).as_posix(),

                "title": page.get("title"),

                "artist": metadata_value(
                    metadata,
                    "Artist"
                ),

                "license": license_name,

                "license_url": metadata_value(
                    metadata,
                    "LicenseUrl"
                ),

                "source": info.get("descriptionurl"),

                "image_url": image_url,

                "changes": (
                    "Resized and converted to JPEG"
                ),

            }

        except Exception as error:

            print(f"Candidate failed: {error}")

            time.sleep(2)

    return None


def valid_image(path):

    try:

        with Image.open(path) as image:
            image.verify()

        return True

    except Exception:

        return False


def main():

    IMAGE_ROOT.mkdir(
        parents=True,
        exist_ok=True
    )

    attribution_file = (
        IMAGE_ROOT / "image_attributions.json"
    )

    if attribution_file.exists():

        records = json.loads(
            attribution_file.read_text(
                encoding="utf-8"
            )
        )

    else:

        records = {}

    downloaded = 0
    skipped = 0
    failed = []

    total = sum(
        len(items)
        for items in DATA.values()
    )

    current = 0

    for subject, items in DATA.items():

        folder = IMAGE_ROOT / subject

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        for filename, query in items.items():

            current += 1

            destination = folder / f"{filename}.jpg"

            key = f"{subject}/{filename}.jpg"

            print(
                f"\n[{current}/{total}] {key}"
            )

            if (
                destination.exists()
                and valid_image(destination)
            ):

                print("Already available")

                skipped += 1
                continue

            try:

                result = download_image(
                    query,
                    destination
                )

                if result:

                    records[key] = result

                    attribution_file.write_text(
                        json.dumps(
                            records,
                            indent=4,
                            ensure_ascii=False
                        ),
                        encoding="utf-8"
                    )

                    downloaded += 1

                    print("Downloaded successfully")

                else:

                    failed.append(key)

                    print("No suitable image found")

            except Exception as error:

                failed.append(key)

                print(f"Failed: {error}")

            time.sleep(3)

    print("\n" + "=" * 45)

    print("MINDVERSE IMAGE DOWNLOAD REPORT")

    print("=" * 45)

    print(f"Expected: {total}")
    print(f"Downloaded: {downloaded}")
    print(f"Already available: {skipped}")
    print(f"Failed: {len(failed)}")

    if failed:

        print("\nMissing files:")

        for item in failed:
            print(item)

    print(f"\nImage folder: {IMAGE_ROOT}")

    print(f"Attributions: {attribution_file}")


if __name__ == "__main__":

    main()
