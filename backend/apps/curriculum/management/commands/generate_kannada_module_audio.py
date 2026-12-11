
from pathlib import Path
import hashlib
import time

from django.core.management.base import (
    BaseCommand,
    CommandError,
)

from gtts import gTTS
from gtts.lang import tts_langs
from mutagen.mp3 import MP3

from apps.curriculum.models import LessonContent


FRONTEND = (
    Path(__file__).resolve().parents[5]
    / "frontend"
)

AUDIO_ROOT = (
    FRONTEND
    / "assets"
    / "audio"
    / "kannada"
    / "kannada-module"
)


def valid_audio(path):

    try:

        return (
            path.is_file()
            and MP3(str(path)).info.length > 0
        )

    except Exception:

        return False


class Command(BaseCommand):

    help = "Generate local Kannada module pronunciation"

    def handle(self, *args, **options):

        if "kn" not in tts_langs():

            raise CommandError(
                "This gTTS version does not support Kannada."
            )

        AUDIO_ROOT.mkdir(
            parents=True,
            exist_ok=True,
        )

        contents = LessonContent.objects.filter(

            lesson__chapter__subject__slug="kannada",

            lesson__chapter__subject__is_published=True,

            lesson__chapter__is_published=True,

            lesson__is_published=True,

        ).select_related(
            "lesson",
            "lesson__chapter",
        ).order_by(
            "lesson__chapter__order",
            "lesson__order",
            "order",
        )

        generated = 0
        existing = 0
        failed = 0
        skipped = 0

        total = contents.count()

        for index, content in enumerate(contents, 1):

            text = (
                content.text_kannada or ""
            ).strip()

            if not text:

                skipped += 1
                continue

            # Unique filename changes when lesson text changes.

            digest = hashlib.sha256(
                text.encode("utf-8")
            ).hexdigest()[:12]

            filename = (
                f"lesson-{content.lesson_id}"
                f"-content-{content.id}"
                f"-{digest}.mp3"
            )

            destination = AUDIO_ROOT / filename

            relative_path = destination.relative_to(
                FRONTEND
            ).as_posix()

            self.stdout.write(
                f"[{index}/{total}] "
                f"{content.lesson.title}"
            )

            if valid_audio(destination):

                content.audio_kannada = relative_path

                content.save(
                    update_fields=["audio_kannada"]
                )

                existing += 1

                continue

            temporary = destination.with_suffix(
                ".tmp.mp3"
            )

            success = False

            for attempt in range(3):

                try:

                    voice = gTTS(
                        text=text,
                        lang="kn",
                        slow=False,
                        timeout=30,
                    )

                    voice.save(str(temporary))

                    if not valid_audio(temporary):

                        raise ValueError(
                            "Invalid generated audio"
                        )

                    temporary.replace(destination)

                    content.audio_kannada = relative_path

                    content.save(
                        update_fields=["audio_kannada"]
                    )

                    generated += 1

                    success = True

                    self.stdout.write(
                        self.style.SUCCESS(
                            "Audio generated"
                        )
                    )

                    time.sleep(1)

                    break

                except Exception as error:

                    temporary.unlink(
                        missing_ok=True
                    )

                    self.stdout.write(
                        self.style.WARNING(
                            f"Attempt {attempt + 1}: "
                            f"{error}"
                        )
                    )

                    time.sleep(2 ** attempt)

            if not success:

                failed += 1

        self.stdout.write(
            "\n" + "=" * 45
        )

        self.stdout.write(
            "KANNADA AUDIO REPORT"
        )

        self.stdout.write(
            "=" * 45
        )

        self.stdout.write(
            f"Total content blocks: {total}"
        )

        self.stdout.write(
            f"Generated audio: {generated}"
        )

        self.stdout.write(
            f"Existing audio: {existing}"
        )

        self.stdout.write(
            f"Skipped empty text: {skipped}"
        )

        self.stdout.write(
            f"Failed audio: {failed}"
        )

        if failed:

            self.stdout.write(
                self.style.WARNING(
                    "Some audio files failed. "
                    "Run the command again to retry."
                )
            )

        else:

            self.stdout.write(
                self.style.SUCCESS(
                    "Audio generation finished."
                )
            )
