
import time

from pathlib import Path
from gtts import gTTS

from django.core.management.base import BaseCommand
from apps.curriculum.models import LessonContent


class Command(BaseCommand):

    help = "Generate local Kannada lesson audio"

    def handle(self, *args, **options):

        root = Path(
            r"D:\student\frontend"
        )

        audio_root = (
            root / "assets" / "audio" / "kannada"
        )

        audio_root.mkdir(
            parents=True,
            exist_ok=True
        )

        contents = LessonContent.objects.filter(
            lesson__chapter__subject__slug="english",
            lesson__chapter__slug="alphabet-recognition"
        ).exclude(
            text_kannada=""
        )

        success = 0
        failed = 0

        for content in contents:

            filename = (
                f"{content.lesson.slug}-{content.id}.mp3"
            )

            destination = audio_root / filename

            temporary = destination.with_suffix(
                ".tmp.mp3"
            )

            try:

                if not destination.exists():

                    speech = gTTS(
                        text=content.text_kannada,
                        lang="kn",
                        slow=False
                    )

                    speech.save(str(temporary))

                    if temporary.stat().st_size == 0:
                        raise ValueError("Empty audio file")

                    temporary.replace(destination)

                    time.sleep(2)

                content.audio_kannada = (
                    destination.relative_to(root).as_posix()
                )

                content.save(
                    update_fields=["audio_kannada"]
                )

                success += 1

                self.stdout.write(
                    self.style.SUCCESS(
                        f"Audio ready: {filename}"
                    )
                )

            except Exception as error:

                failed += 1

                self.stdout.write(
                    self.style.ERROR(
                        f"Failed: {filename}: {error}"
                    )
                )

            finally:

                if temporary.exists():
                    temporary.unlink()

        self.stdout.write(
            "\nKANNADA AUDIO REPORT"
        )

        self.stdout.write(
            f"Successful: {success}"
        )

        self.stdout.write(
            f"Failed: {failed}"
        )
