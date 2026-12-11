
from pathlib import Path
import hashlib
import time

from django.core.management.base import BaseCommand

from gtts import gTTS
from mutagen.mp3 import MP3

from apps.curriculum.models import LessonContent


FRONTEND = Path(__file__).resolve().parents[5] / "frontend"

AUDIO_ROOT = FRONTEND / "assets/audio/hindi"


def valid_audio(path):

    try:

        return (
            path.is_file()
            and MP3(str(path)).info.length > 0
        )

    except Exception:

        return False


class Command(BaseCommand):

    help = "Generate Hindi pronunciation audio"

    def handle(self, *args, **options):

        AUDIO_ROOT.mkdir(
            parents=True,
            exist_ok=True
        )

        contents = LessonContent.objects.filter(
            lesson__chapter__subject__slug="hindi",
            lesson__is_published=True,
            lesson__chapter__is_published=True,
        ).exclude(
            text_hindi=""
        ).select_related("lesson")

        generated = 0
        existing = 0
        failed = 0

        for content in contents:

            text = content.text_hindi.strip()

            if not text:
                continue

            digest = hashlib.sha256(
                text.encode("utf-8")
            ).hexdigest()[:12]

            filename = (
                f"hindi-{content.id}-{digest}.mp3"
            )

            destination = AUDIO_ROOT / filename

            temporary = destination.with_suffix(
                ".tmp.mp3"
            )

            try:

                if not valid_audio(destination):

                    gTTS(
                        text=text,
                        lang="hi",
                        slow=False,
                        timeout=30
                    ).save(str(temporary))

                    if not valid_audio(temporary):

                        raise ValueError(
                            "Invalid MP3 file"
                        )

                    temporary.replace(destination)

                    generated += 1

                    time.sleep(1)

                else:

                    existing += 1

                content.audio_hindi = (
                    destination.relative_to(
                        FRONTEND
                    ).as_posix()
                )

                content.save(
                    update_fields=["audio_hindi"]
                )

                self.stdout.write(
                    self.style.SUCCESS(
                        f"Ready: {content.lesson.title}"
                    )
                )

            except Exception as error:

                failed += 1

                self.stdout.write(
                    self.style.WARNING(
                        f"Failed: {content.lesson.title}: {error}"
                    )
                )

            finally:

                temporary.unlink(missing_ok=True)

        self.stdout.write("\nHINDI AUDIO REPORT")
        self.stdout.write(f"Generated: {generated}")
        self.stdout.write(f"Existing: {existing}")
        self.stdout.write(f"Failed: {failed}")
