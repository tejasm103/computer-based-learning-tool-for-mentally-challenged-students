
import asyncio
import hashlib

from pathlib import Path

import edge_tts

from mutagen.mp3 import MP3

from django.core.management.base import BaseCommand

from apps.curriculum.models import LessonContent


ROOT = Path(__file__).resolve().parents[5]

FRONTEND = ROOT / "frontend"

AUDIO_ROOT = (
    FRONTEND / "assets/audio/mathematics"
)


LANGUAGES = {

    "english": {
        "voice": "en-IN-NeerjaNeural",
        "text_field": "text_english",
        "audio_field": "audio_english",
    },

    "kannada": {
        "voice": "kn-IN-SapnaNeural",
        "text_field": "text_kannada",
        "audio_field": "audio_kannada",
    },

    "hindi": {
        "voice": "hi-IN-SwaraNeural",
        "text_field": "text_hindi",
        "audio_field": "audio_hindi",
    },

}


KANNADA_NUMBERS = [
    "ಸೊನ್ನೆ",
    "ಒಂದು",
    "ಎರಡು",
    "ಮೂರು",
    "ನಾಲ್ಕು",
    "ಐದು",
    "ಆರು",
    "ಏಳು",
    "ಎಂಟು",
    "ಒಂಬತ್ತು",
    "ಹತ್ತು",
]


HINDI_NUMBERS = [
    "शून्य",
    "एक",
    "दो",
    "तीन",
    "चार",
    "पाँच",
    "छह",
    "सात",
    "आठ",
    "नौ",
    "दस",
]


def valid_audio(path):

    try:
        return (
            path.is_file()
            and MP3(str(path)).info.length > 0
        )

    except Exception:
        return False


async def generate_audio(text, voice, path):

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate="-20%",
        volume="+0%",
        pitch="+0Hz",
    )

    await communicate.save(str(path))


class Command(BaseCommand):

    help = "Generate Mathematics multilingual audio"

    def handle(self, *args, **options):

        generated = 0
        existing = 0
        failed = 0
        skipped = 0

        contents = (
            LessonContent.objects
            .filter(
                lesson__chapter__subject__slug="mathematics",
                lesson__is_published=True,
                lesson__chapter__is_published=True,
                content_type="text",
            )
            .select_related(
                "lesson",
                "lesson__chapter"
            )
            .order_by("id")
        )

        for content in contents:

            lesson = content.lesson

            # Add translations for number lessons.

            if (
                lesson.chapter.slug == "number-recognition"
                and lesson.slug.startswith("number-")
            ):

                try:
                    number = int(
                        lesson.slug.split("-")[-1]
                    )

                except ValueError:
                    number = -1

                if 0 <= number <= 100:

                    if number <= 10:

                        kn = KANNADA_NUMBERS[number]
                        hi = HINDI_NUMBERS[number]

                        if number == 0:

                            english = (
                                "This is the number zero. "
                                "There are no apples. Zero."
                            )

                            kannada = (
                                "ಇದು ಸಂಖ್ಯೆ ಸೊನ್ನೆ. "
                                "ಇಲ್ಲಿ ಯಾವುದೇ ಸೇಬು ಇಲ್ಲ. "
                                "ಸೊನ್ನೆ."
                            )

                            hindi = (
                                "यह संख्या शून्य है। "
                                "यहाँ कोई सेब नहीं है। "
                                "शून्य।"
                            )

                        else:

                            apple_word = (
                                "apple"
                                if number == 1
                                else "apples"
                            )

                            english = (
                                f"This is the number {number}. "
                                f"Count {number} {apple_word}. "
                                f"Repeat after me. {number}."
                            )

                            kannada = (
                                f"ಇದು ಸಂಖ್ಯೆ {kn}. "
                                f"ಇಲ್ಲಿ {kn} ಸೇಬುಗಳಿವೆ. "
                                f"ನನ್ನ ಜೊತೆ ಎಣಿಸಿ. {kn}."
                            )

                            hindi = (
                                f"यह संख्या {hi} है। "
                                f"चित्र में {hi} सेब गिनिए। "
                                f"मेरे साथ बोलिए। {hi}।"
                            )

                        content.text_english = english
                        content.text_kannada = kannada
                        content.text_hindi = hindi

                    else:

                        content.text_kannada = (
                            f"ಇದು ಸಂಖ್ಯೆ {number}. "
                            f"ಈ ಸಂಖ್ಯೆಯನ್ನು ಓದಿ. "
                            f"{number} ಬರೆಯಲು ಅಭ್ಯಾಸ ಮಾಡಿ."
                        )

                        content.text_hindi = (
                            f"यह संख्या {number} है। "
                            f"इस संख्या को पढ़िए। "
                            f"{number} लिखने का अभ्यास कीजिए।"
                        )

                    content.save(
                        update_fields=[
                            "text_english",
                            "text_kannada",
                            "text_hindi",
                        ]
                    )

            for language, config in LANGUAGES.items():

                text = getattr(
                    content,
                    config["text_field"],
                    ""
                ).strip()

                if not text:

                    skipped += 1
                    continue

                folder = AUDIO_ROOT / language

                folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                digest = hashlib.sha256(
                    (
                        config["voice"]
                        + "|slow-v1|"
                        + text
                    ).encode("utf-8")
                ).hexdigest()[:12]

                filename = (
                    f"math-{content.id}-{digest}.mp3"
                )

                path = folder / filename

                temporary = folder / (
                    f"temp-{filename}"
                )

                if valid_audio(path):

                    existing += 1

                else:

                    success = False

                    for attempt in range(3):

                        temporary.unlink(
                            missing_ok=True
                        )

                        try:

                            asyncio.run(
                                generate_audio(
                                    text,
                                    config["voice"],
                                    temporary
                                )
                            )

                            if not valid_audio(temporary):
                                raise ValueError(
                                    "Invalid MP3 file"
                                )

                            temporary.replace(path)

                            generated += 1

                            success = True

                            break

                        except Exception as error:

                            self.stdout.write(
                                f"Attempt {attempt + 1}: "
                                f"{error}"
                            )

                        finally:

                            temporary.unlink(
                                missing_ok=True
                            )

                    if not success:

                        failed += 1

                        continue

                relative_path = (
                    path.relative_to(FRONTEND)
                    .as_posix()
                )

                setattr(
                    content,
                    config["audio_field"],
                    relative_path
                )

                content.save(
                    update_fields=[
                        config["audio_field"]
                    ]
                )

                self.stdout.write(
                    self.style.SUCCESS(
                        f"READY: {lesson.title} "
                        f"[{language}]"
                    )
                )

        self.stdout.write("\n" + "=" * 45)

        self.stdout.write(
            "MATHEMATICS VOICE REPORT"
        )

        self.stdout.write("=" * 45)

        self.stdout.write(
            f"Generated: {generated}"
        )

        self.stdout.write(
            f"Existing: {existing}"
        )

        self.stdout.write(
            f"Failed: {failed}"
        )

        self.stdout.write(
            f"Skipped untranslated: {skipped}"
        )
