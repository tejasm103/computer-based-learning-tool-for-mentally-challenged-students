
from pathlib import Path
import math
import json

from PIL import Image
from PIL import ImageOps
from PIL import ImageDraw
from PIL import ImageFont

from django.core.management.base import (
    BaseCommand,
    CommandError,
)

from django.db import transaction

from apps.curriculum.models import (
    Lesson,
    LessonContent,
)


ROOT = Path(__file__).resolve().parents[5]

FRONTEND = ROOT / "frontend"

IMAGE_ROOT = (
    FRONTEND
    / "assets/images/lessons/mathematics"
)

OUTPUT = IMAGE_ROOT / "number-cards"

APPLE = IMAGE_ROOT / "apple.jpg"

WIDTH = 1400

HEIGHT = 1400

BACKGROUND = "#FFFFFF"

TEXT_COLOR = "#302A4D"

ACCENT_COLOR = "#7655C5"


def get_font(size, bold=False):

    font_paths = [

        (
            "C:/Windows/Fonts/arialbd.ttf"
            if bold
            else "C:/Windows/Fonts/arial.ttf"
        ),

        "DejaVuSans.ttf",

    ]

    for font_path in font_paths:

        try:

            return ImageFont.truetype(
                font_path,
                size
            )

        except OSError:

            continue

    return ImageFont.load_default(size=size)


def centered_text(
    draw,
    text,
    y,
    font,
    color
):

    draw.text(
        (WIDTH // 2, y),
        text,
        font=font,
        fill=color,
        anchor="mt",
    )


def create_number_card(number, apple):

    canvas = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        BACKGROUND
    )

    draw = ImageDraw.Draw(canvas)

    title_font = get_font(130, True)

    label_font = get_font(48, True)

    small_font = get_font(32)

    centered_text(
        draw,
        "NUMBER RECOGNITION",
        35,
        small_font,
        ACCENT_COLOR,
    )

    centered_text(
        draw,
        str(number),
        95,
        title_font,
        TEXT_COLOR,
    )

    if number == 0:

        centered_text(
            draw,
            "No apples",
            650,
            label_font,
            TEXT_COLOR,
        )

    else:

        if number <= 5:

            columns = number

        elif number <= 10:

            columns = 5

        else:

            columns = 10

        rows = math.ceil(
            number / columns
        )

        available_width = 1260

        available_height = 960

        cell_width = (
            available_width // columns
        )

        cell_height = (
            available_height // rows
        )

        apple_size = min(
            cell_width - 14,
            cell_height - 14,
            250,
        )

        resized_apple = ImageOps.contain(
            apple,
            (apple_size, apple_size),
            Image.Resampling.LANCZOS,
        )

        grid_top = (
            280
            + (
                available_height
                - rows * cell_height
            ) // 2
        )

        for row in range(rows):

            remaining = (
                number - row * columns
            )

            row_count = min(
                columns,
                remaining
            )

            row_width = (
                row_count * cell_width
            )

            start_x = (
                WIDTH - row_width
            ) // 2

            for column in range(row_count):

                x = (
                    start_x
                    + column * cell_width
                    + (
                        cell_width
                        - resized_apple.width
                    ) // 2
                )

                y = (
                    grid_top
                    + row * cell_height
                    + (
                        cell_height
                        - resized_apple.height
                    ) // 2
                )

                canvas.paste(
                    resized_apple,
                    (x, y)
                )

            if number > 10:

                line_y = (
                    grid_top
                    + (row + 1) * cell_height
                )

                if row < rows - 1:

                    draw.line(
                        (
                            70,
                            line_y,
                            WIDTH - 70,
                            line_y,
                        ),
                        fill="#E7E1F0",
                        width=2,
                    )

    label = (
        f"{number} apple"
        if number == 1
        else f"{number} apples"
    )

    centered_text(
        draw,
        label,
        1260,
        label_font,
        TEXT_COLOR,
    )

    centered_text(
        draw,
        "MindVerse - Mathematics",
        1340,
        small_font,
        ACCENT_COLOR,
    )

    destination = (
        OUTPUT / f"number-{number}.jpg"
    )

    temporary = (
        OUTPUT / f"temp-number-{number}.jpg"
    )

    canvas.save(
        temporary,
        format="JPEG",
        quality=94,
        optimize=True,
    )

    temporary.replace(destination)

    return destination


class Command(BaseCommand):

    help = (
        "Generate real-photo number cards "
        "from zero to one hundred"
    )

    def handle(self, *args, **options):

        if not APPLE.is_file():

            raise CommandError(
                f"Original apple image missing: {APPLE}"
            )

        OUTPUT.mkdir(
            parents=True,
            exist_ok=True,
        )

        try:

            with Image.open(APPLE) as source:

                source = ImageOps.exif_transpose(
                    source
                ).convert("RGBA")

                white = Image.new(
                    "RGBA",
                    source.size,
                    "white",
                )

                white.alpha_composite(source)

                apple = white.convert("RGB")

        except Exception as error:

            raise CommandError(
                f"Invalid apple image: {error}"
            )

        generated = 0

        updated = 0

        missing = []

        cards = {}

        for number in range(101):

            destination = create_number_card(
                number,
                apple,
            )

            cards[number] = (
                destination.relative_to(FRONTEND)
                .as_posix()
            )

            generated += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"CREATED: Number {number}"
                )
            )

        with transaction.atomic():

            for number, relative_path in cards.items():

                lesson = Lesson.objects.filter(
                    chapter__subject__slug="mathematics",
                    chapter__slug="number-recognition",
                    slug=f"number-{number}",
                ).first()

                if lesson is None:

                    missing.append(number)

                    continue

                lesson.thumbnail = relative_path

                lesson.save(
                    update_fields=["thumbnail"]
                )

                content = (
                    LessonContent.objects.filter(
                        lesson=lesson,
                        content_type="text",
                        order=1,
                    ).first()
                )

                if content is None:

                    missing.append(number)

                    continue

                content.image = relative_path

                content.image_alt = (
                    f"Number {number}, "
                    f"shown using {number} apples"
                )

                content.save(
                    update_fields=[
                        "image",
                        "image_alt",
                    ]
                )

                updated += 1

        metadata = {

            "source_asset": (
                APPLE.relative_to(FRONTEND)
                .as_posix()
            ),

            "changes": (
                "Original photograph repeated "
                "to create educational counting cards"
            ),

            "generated_cards": generated,

            "licensing": (
                "Retain the original apple photograph "
                "license and attribution."
            ),

        }

        (
            OUTPUT / "source_attribution.json"
        ).write_text(
            json.dumps(
                metadata,
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

        self.stdout.write("\n" + "=" * 50)

        self.stdout.write(
            "NUMBER CARD GENERATION REPORT"
        )

        self.stdout.write("=" * 50)

        self.stdout.write(
            f"Generated images: {generated}"
        )

        self.stdout.write(
            f"Updated lessons: {updated}"
        )

        self.stdout.write(
            f"Missing lessons/content: {len(missing)}"
        )

        if missing:

            self.stdout.write(
                self.style.WARNING(
                    f"Missing numbers: {missing}"
                )
            )

        else:

            self.stdout.write(
                self.style.SUCCESS(
                    "ALL 101 NUMBER CARDS READY"
                )
            )
