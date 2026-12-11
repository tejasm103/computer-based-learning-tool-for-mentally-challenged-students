
from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import LessonContent


WORDS = [

    ("A", "Apple", "ಸೇಬು", "सेब"),
    ("B", "Ball", "ಚೆಂಡು", "गेंद"),
    ("C", "Cat", "ಬೆಕ್ಕು", "बिल्ली"),
    ("D", "Dog", "ನಾಯಿ", "कुत्ता"),
    ("E", "Elephant", "ಆನೆ", "हाथी"),
    ("F", "Fish", "ಮೀನು", "मछली"),
    ("G", "Grapes", "ದ್ರಾಕ್ಷಿ", "अंगूर"),
    ("H", "House", "ಮನೆ", "घर"),
    ("I", "Ice", "ಮಂಜುಗಡ್ಡೆ", "बर्फ"),
    ("J", "Jug", "ಜಗ್", "जग"),
    ("K", "Kite", "ಗಾಳಿಪಟ", "पतंग"),
    ("L", "Lion", "ಸಿಂಹ", "शेर"),
    ("M", "Mango", "ಮಾವಿನ ಹಣ್ಣು", "आम"),
    ("N", "Nest", "ಗೂಡು", "घोंसला"),
    ("O", "Orange", "ಕಿತ್ತಳೆ", "संतरा"),
    ("P", "Parrot", "ಗಿಳಿ", "तोता"),
    ("Q", "Queen", "ರಾಣಿ", "रानी"),
    ("R", "Rabbit", "ಮೊಲ", "खरगोश"),
    ("S", "Sun", "ಸೂರ್ಯ", "सूरज"),
    ("T", "Tree", "ಮರ", "पेड़"),
    ("U", "Umbrella", "ಛತ್ರಿ", "छाता"),
    ("V", "Van", "ವ್ಯಾನ್", "वैन"),
    ("W", "Water", "ನೀರು", "पानी"),
    ("X", "Xylophone", "ಕ್ಸೈಲೋಫೋನ್", "ज़ाइलोफ़ोन"),
    ("Y", "Yak", "ಯಾಕ್", "याक"),
    ("Z", "Zebra", "ಜೀಬ್ರಾ", "ज़ेब्रा"),

]


class Command(BaseCommand):

    help = "Add Kannada and Hindi support to English alphabet lessons."

    @transaction.atomic
    def handle(self, *args, **options):

        updated = 0
        missing = 0

        for letter, word, kannada, hindi in WORDS:

            content = LessonContent.objects.filter(

                lesson__chapter__subject__slug="english",

                lesson__chapter__slug="alphabet-recognition",

                lesson__slug=f"letter-{letter.lower()}",

                content_type="text"

            ).order_by("order", "id").first()

            if content is None:

                missing += 1

                self.stdout.write(
                    self.style.WARNING(
                        f"Missing lesson: {letter}"
                    )
                )

                continue

            content.text_kannada = (

                f"ಇದು ಇಂಗ್ಲಿಷ್ ಅಕ್ಷರ {letter}. "
                f"ಚಿತ್ರವನ್ನು ನೋಡಿ. "
                f"{word} ಎಂದರೆ {kannada}. "
                f"{kannada} ಎಂದು ಹೇಳಿ."

            )

            content.text_hindi = (

                f"यह अंग्रेज़ी का अक्षर {letter} है। "
                f"चित्र को देखिए। "
                f"{word} का अर्थ {hindi} है। "
                f"{hindi} बोलिए।"

            )

            content.save(

                update_fields=[
                    "text_kannada",
                    "text_hindi"
                ]

            )

            updated += 1

            self.stdout.write(

                self.style.SUCCESS(
                    f"Translated: {letter} for {word}"
                )

            )

        self.stdout.write(
            "\nTRANSLATION REPORT"
        )

        self.stdout.write(
            f"Updated lessons: {updated}"
        )

        self.stdout.write(
            f"Missing lessons: {missing}"
        )
