
from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import LessonContent


TRANSLATIONS = {

    "counting-objects": (
        "ಚಿತ್ರದಲ್ಲಿರುವ ವಸ್ತುಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಎಣಿಸಿ. "
        "ಒಟ್ಟು ಎಷ್ಟು ವಸ್ತುಗಳಿವೆ ಎಂದು ಹೇಳಿ.",

        "चित्र में दी गई वस्तुओं को एक-एक करके गिनिए। "
        "बताइए कि कुल कितनी वस्तुएँ हैं।",
    ),

    "greater-and-smaller": (
        "ಎರಡು ಸಂಖ್ಯೆಗಳನ್ನು ಹೋಲಿಸಿ. "
        "ಯಾವುದು ದೊಡ್ಡ ಸಂಖ್ಯೆ ಮತ್ತು ಯಾವುದು ಚಿಕ್ಕ ಸಂಖ್ಯೆ ಎಂದು ಗುರುತಿಸಿ. "
        "ಉದಾಹರಣೆ: 5 ದೊಡ್ಡದು, 3 ಚಿಕ್ಕದು.",

        "दो संख्याओं की तुलना कीजिए। "
        "बड़ी और छोटी संख्या पहचानिए। "
        "उदाहरण: 5 बड़ा है और 3 छोटा है।",
    ),

    "simple-addition": (
        "ಸಂಕಲನ ಎಂದರೆ ಸಂಖ್ಯೆಗಳನ್ನು ಸೇರಿಸುವುದು. "
        "ಎರಡು ಸೇಬುಗಳಿಗೆ ಮೂರು ಸೇಬುಗಳನ್ನು ಸೇರಿಸಿದರೆ "
        "ಒಟ್ಟು ಐದು ಸೇಬುಗಳು ಆಗುತ್ತವೆ. "
        "2 ಮತ್ತು 3 ಸೇರಿಸಿದರೆ 5.",

        "जोड़ का अर्थ संख्याओं को मिलाना है। "
        "दो सेब और तीन सेब मिलाकर पाँच सेब होते हैं। "
        "2 और 3 जोड़ने पर 5 होते हैं।",
    ),

    "simple-subtraction": (
        "ವ್ಯವಕಲನ ಎಂದರೆ ಒಂದು ಸಂಖ್ಯೆಯಿಂದ ಮತ್ತೊಂದು ಸಂಖ್ಯೆಯನ್ನು ಕಳೆಯುವುದು. "
        "ಐದು ಸೇಬುಗಳಲ್ಲಿ ಎರಡು ಸೇಬುಗಳನ್ನು ತೆಗೆದರೆ "
        "ಮೂರು ಸೇಬುಗಳು ಉಳಿಯುತ್ತವೆ.",

        "घटाव का अर्थ एक संख्या में से दूसरी संख्या घटाना है। "
        "पाँच सेबों में से दो सेब निकालने पर "
        "तीन सेब बचते हैं।",
    ),

    "multiplication": (
        "ಗುಣಾಕಾರ ಎಂದರೆ ಸಮಾನ ಸಂಖ್ಯೆಗಳನ್ನು ಪದೇ ಪದೇ ಸೇರಿಸುವುದು. "
        "ಮೂರು ಗುಂಪುಗಳಲ್ಲಿ ತಲಾ ಎರಡು ಸೇಬುಗಳಿದ್ದರೆ "
        "ಒಟ್ಟು ಆರು ಸೇಬುಗಳಿರುತ್ತವೆ. "
        "3 ಗುಣಿಸು 2 ಸಮ 6.",

        "गुणा का अर्थ समान संख्याओं को बार-बार जोड़ना है। "
        "तीन समूहों में दो-दो सेब हों तो कुल छह सेब होंगे। "
        "3 गुणा 2 बराबर 6।",
    ),

    "division": (
        "ಭಾಗಾಕಾರ ಎಂದರೆ ವಸ್ತುಗಳನ್ನು ಸಮಾನ ಭಾಗಗಳಾಗಿ ಹಂಚುವುದು. "
        "ಆರು ಸೇಬುಗಳನ್ನು ಇಬ್ಬರಿಗೆ ಸಮಾನವಾಗಿ ಹಂಚಿದರೆ "
        "ಪ್ರತಿಯೊಬ್ಬರಿಗೆ ಮೂರು ಸೇಬುಗಳು ಸಿಗುತ್ತವೆ.",

        "भाग का अर्थ वस्तुओं को बराबर हिस्सों में बाँटना है। "
        "छह सेब दो लोगों में बराबर बाँटने पर "
        "प्रत्येक व्यक्ति को तीन सेब मिलते हैं।",
    ),

    "understanding-money": (
        "ಹಣವನ್ನು ವಸ್ತುಗಳನ್ನು ಖರೀದಿಸಲು ಬಳಸುತ್ತೇವೆ. "
        "ನಾಣ್ಯಗಳು ಮತ್ತು ನೋಟುಗಳ ಮೌಲ್ಯವನ್ನು ಗುರುತಿಸಿ. "
        "ಐದು ರೂಪಾಯಿ ಮತ್ತು ಹತ್ತು ರೂಪಾಯಿ ಸೇರಿಸಿದರೆ "
        "ಹದಿನೈದು ರೂಪಾಯಿ ಆಗುತ್ತದೆ.",

        "पैसे का उपयोग वस्तुएँ खरीदने के लिए करते हैं। "
        "सिक्कों और नोटों का मूल्य पहचानिए। "
        "पाँच रुपये और दस रुपये मिलाकर पंद्रह रुपये होते हैं।",
    ),

    "measuring-length": (
        "ವಸ್ತುವಿನ ಉದ್ದವನ್ನು ಅಳತೆಪಟ್ಟಿಯಿಂದ ಅಳೆಯಬಹುದು. "
        "ಅಳತೆಯನ್ನು ಸೊನ್ನೆಯಿಂದ ಪ್ರಾರಂಭಿಸಿ. "
        "ವಸ್ತುವಿನ ಉದ್ದವನ್ನು ಸೆಂಟಿಮೀಟರ್‌ಗಳಲ್ಲಿ ಓದಿ.",

        "किसी वस्तु की लंबाई पैमाने से माप सकते हैं। "
        "मापना शून्य से शुरू कीजिए। "
        "वस्तु की लंबाई सेंटीमीटर में पढ़िए।",
    ),

    "shopping-mathematics": (
        "ಅಂಗಡಿಯಲ್ಲಿ ವಸ್ತುಗಳ ಬೆಲೆಯನ್ನು ಗಮನಿಸಿ. "
        "ಒಂದು ಸೇಬಿನ ಬೆಲೆ ಹತ್ತು ರೂಪಾಯಿ. "
        "ಎರಡು ಸೇಬುಗಳ ಬೆಲೆ ಇಪ್ಪತ್ತು ರೂಪಾಯಿ. "
        "ಒಟ್ಟು ಬೆಲೆಯನ್ನು ಲೆಕ್ಕ ಮಾಡಿ.",

        "दुकान में वस्तुओं की कीमत देखिए। "
        "एक सेब की कीमत दस रुपये है। "
        "दो सेबों की कीमत बीस रुपये है। "
        "कुल कीमत निकालिए।",
    ),
}


class Command(BaseCommand):

    help = "Repair remaining Mathematics translations"

    @transaction.atomic
    def handle(self, *args, **options):

        updated = 0
        unchanged = 0

        contents = LessonContent.objects.filter(
            lesson__chapter__subject__slug="mathematics",
            lesson__chapter__is_published=True,
            lesson__is_published=True,
            content_type="text",
            order=1,
        ).select_related("lesson")

        for content in contents:

            slug = content.lesson.slug

            if slug not in TRANSLATIONS:
                continue

            kannada, hindi = TRANSLATIONS[slug]

            fields = []

            if not content.text_kannada.strip():

                content.text_kannada = kannada
                content.audio_kannada = ""

                fields.extend([
                    "text_kannada",
                    "audio_kannada",
                ])

            if not content.text_hindi.strip():

                content.text_hindi = hindi
                content.audio_hindi = ""

                fields.extend([
                    "text_hindi",
                    "audio_hindi",
                ])

            if fields:

                content.save(update_fields=fields)

                updated += 1

                self.stdout.write(
                    self.style.SUCCESS(
                        f"FIXED: {content.lesson.title}"
                    )
                )

            else:

                unchanged += 1

        missing = []

        for content in contents:

            if (
                not content.text_kannada.strip()
                or not content.text_hindi.strip()
            ):

                missing.append(content.lesson.title)

        self.stdout.write("\n" + "=" * 50)
        self.stdout.write("FINAL MATHEMATICS TRANSLATION REPORT")
        self.stdout.write("=" * 50)

        self.stdout.write(
            f"Total content blocks: {contents.count()}"
        )

        self.stdout.write(
            f"Repaired: {updated}"
        )

        self.stdout.write(
            f"Already repaired: {unchanged}"
        )

        self.stdout.write(
            f"Missing translations: {len(missing)}"
        )

        for title in missing:

            self.stdout.write(
                self.style.WARNING(title)
            )

        if not missing:

            self.stdout.write(
                self.style.SUCCESS(
                    "ALL SELECTED MATHEMATICS TRANSLATIONS COMPLETE"
                )
            )
