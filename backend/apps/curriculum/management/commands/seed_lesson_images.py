
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import Lesson, LessonContent


PROJECT_ROOT = Path(__file__).resolve().parents[5]

FRONTEND_ROOT = PROJECT_ROOT / "frontend"

IMAGE_ROOT = FRONTEND_ROOT / "assets" / "images" / "lessons"


ENGLISH_WORDS = [
    "apple", "ball", "cat", "dog",
    "elephant", "fish", "grapes", "house",
    "ice", "jug", "kite", "lion",
    "mango", "nest", "orange", "parrot",
    "queen", "rabbit", "sun", "tree",
    "umbrella", "van", "water",
    "xylophone", "yak", "zebra"
]


ANIMALS = [
    "dog", "cat", "cow", "elephant",
    "lion", "tiger", "rabbit", "horse",
    "monkey", "giraffe"
]


FRUITS = [
    "apple", "banana", "mango",
    "orange", "grapes", "watermelon",
    "pineapple", "papaya", "guava",
    "strawberry"
]


COLOURS = [
    "red", "blue", "yellow", "green",
    "orange", "purple", "pink",
    "white", "black", "brown"
]


class Command(BaseCommand):

    help = "Connect local photographs to MindVerse lessons."

    @transaction.atomic
    def handle(self, *args, **options):

        mappings = []

        for letter, word in zip(
            "abcdefghijklmnopqrstuvwxyz",
            ENGLISH_WORDS
        ):

            mappings.append((
                "english",
                "alphabet-recognition",
                f"letter-{letter}",
                word,
                f"Photograph of {word}"
            ))

        for animal in ANIMALS:

            mappings.append((
                "animals",
                "animal-recognition",
                animal,
                animal,
                f"Photograph of a {animal}"
            ))

        for fruit in FRUITS:

            mappings.append((
                "fruits",
                "fruit-recognition",
                fruit,
                fruit,
                f"Photograph of {fruit}"
            ))

        for colour in COLOURS:

            mappings.append((
                "colours",
                "recognise-basic-colours",
                colour,
                colour,
                f"Example of the colour {colour}"
            ))

        updated = 0
        missing = 0
        skipped = 0

        for (
            subject,
            chapter,
            lesson_slug,
            filename,
            alt_text
        ) in mappings:

            image_file = (
                IMAGE_ROOT
                / subject
                / f"{filename}.jpg"
            )

            if not image_file.is_file():

                self.stdout.write(
                    self.style.WARNING(
                        f"Missing image: {image_file}"
                    )
                )

                missing += 1
                continue

            lesson = Lesson.objects.filter(
                chapter__subject__slug=subject,
                chapter__slug=chapter,
                slug=lesson_slug
            ).first()

            if lesson is None:

                self.stdout.write(
                    self.style.WARNING(
                        f"Lesson not found: {lesson_slug}"
                    )
                )

                skipped += 1
                continue

            content = LessonContent.objects.filter(
                lesson=lesson,
                content_type="text"
            ).order_by("order", "id").first()

            if content is None:

                skipped += 1
                continue

            relative_path = (
                image_file.relative_to(
                    FRONTEND_ROOT
                ).as_posix()
            )

            lesson.thumbnail = relative_path

            lesson.save(
                update_fields=["thumbnail"]
            )

            content.image = relative_path
            content.image_alt = alt_text

            content.save(
                update_fields=[
                    "image",
                    "image_alt"
                ]
            )

            updated += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"Connected: {lesson.title}"
                )
            )

        self.stdout.write(
            "\nIMAGE INTEGRATION REPORT"
        )

        self.stdout.write(
            f"Expected photographs: {len(mappings)}"
        )

        self.stdout.write(
            f"Connected photographs: {updated}"
        )

        self.stdout.write(
            f"Missing photographs: {missing}"
        )

        self.stdout.write(
            f"Skipped lessons: {skipped}"
        )
