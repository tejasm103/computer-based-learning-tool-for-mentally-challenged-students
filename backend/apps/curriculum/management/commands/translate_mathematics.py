
import re

from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import LessonContent


TRANSLATIONS = {

    # BASIC LEVEL

    "counting-apples": (
        "ಚಿತ್ರದಲ್ಲಿರುವ ಸೇಬುಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಎಣಿಸಿ.",
        "चित्र में दिए गए सेबों को एक-एक करके गिनिए।",
    ),

    "counting-bananas": (
        "ಬಾಳೆಹಣ್ಣುಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಎಣಿಸಿ.",
        "केलों को एक-एक करके गिनिए।",
    ),

    "counting-pencils": (
        "ಪೆನ್ಸಿಲ್‌ಗಳನ್ನು ಎಣಿಸಿ. ಒಟ್ಟು ಎಷ್ಟು ಇವೆ?",
        "पेंसिलों को गिनिए। कुल कितनी हैं?",
    ),

    "counting-books": (
        "ಪುಸ್ತಕಗಳನ್ನು ಎಣಿಸಿ.",
        "किताबों को गिनिए।",
    ),

    "counting-coins": (
        "ನಾಣ್ಯಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಎಣಿಸಿ.",
        "सिक्कों को एक-एक करके गिनिए।",
    ),

    "more-and-less": (
        "ಎರಡು ಗುಂಪುಗಳನ್ನು ಹೋಲಿಸಿ. ಯಾವ ಗುಂಪಿನಲ್ಲಿ ಹೆಚ್ಚು ವಸ್ತುಗಳಿವೆ?",
        "दो समूहों की तुलना कीजिए। किस समूह में अधिक वस्तुएँ हैं?",
    ),

    "equal-groups": (
        "ಎರಡೂ ಗುಂಪುಗಳಲ್ಲಿ ಸಮಾನ ಸಂಖ್ಯೆಯ ವಸ್ತುಗಳಿವೆ.",
        "दोनों समूहों में वस्तुओं की संख्या बराबर है।",
    ),

    "bigger-numbers": (
        "ಸಂಖ್ಯೆಗಳನ್ನು ಹೋಲಿಸಿ. ದೊಡ್ಡ ಸಂಖ್ಯೆಯನ್ನು ಗುರುತಿಸಿ.",
        "संख्याओं की तुलना करके बड़ी संख्या पहचानिए।",
    ),

    "smaller-numbers": (
        "ಸಂಖ್ಯೆಗಳನ್ನು ಹೋಲಿಸಿ. ಚಿಕ್ಕ ಸಂಖ್ಯೆಯನ್ನು ಗುರುತಿಸಿ.",
        "संख्याओं की तुलना करके छोटी संख्या पहचानिए।",
    ),

    "ascending-order": (
        "ಸಂಖ್ಯೆಗಳನ್ನು ಚಿಕ್ಕದರಿಂದ ದೊಡ್ಡದಕ್ಕೆ ಜೋಡಿಸಿ.",
        "संख्याओं को छोटे से बड़े क्रम में लगाइए।",
    ),

    "descending-order": (
        "ಸಂಖ್ಯೆಗಳನ್ನು ದೊಡ್ಡದರಿಂದ ಚಿಕ್ಕದಕ್ಕೆ ಜೋಡಿಸಿ.",
        "संख्याओं को बड़े से छोटे क्रम में लगाइए।",
    ),

    "missing-numbers": (
        "ಸಂಖ್ಯೆಗಳ ಕ್ರಮದಲ್ಲಿ ಕಾಣೆಯಾಗಿರುವ ಸಂಖ್ಯೆಯನ್ನು ಹುಡುಕಿ.",
        "संख्या क्रम में छूटी हुई संख्या खोजिए।",
    ),

    "odd-numbers": (
        "ಎರಡರಿಂದ ಸಂಪೂರ್ಣವಾಗಿ ಭಾಗಿಸಲಾಗದ ಪೂರ್ಣಾಂಕಗಳನ್ನು ಬೆಸ ಸಂಖ್ಯೆಗಳು ಎನ್ನುತ್ತೇವೆ. ಉದಾಹರಣೆ: 1, 3, 5, 7.",
        "जो पूर्णांक दो से पूरी तरह विभाजित नहीं होते, वे विषम संख्याएँ हैं। उदाहरण: 1, 3, 5, 7।",
    ),

    "even-numbers": (
        "ಎರಡರಿಂದ ಸಂಪೂರ್ಣವಾಗಿ ಭಾಗಿಸಬಹುದಾದ ಪೂರ್ಣಾಂಕಗಳನ್ನು ಸಮ ಸಂಖ್ಯೆಗಳು ಎನ್ನುತ್ತೇವೆ. ಉದಾಹರಣೆ: 2, 4, 6, 8.",
        "जो पूर्णांक दो से पूरी तरह विभाजित होते हैं, वे सम संख्याएँ हैं। उदाहरण: 2, 4, 6, 8।",
    ),

    "number-sequence": (
        "ಸಂಖ್ಯೆಗಳ ಕ್ರಮವನ್ನು ಗಮನಿಸಿ. ಮುಂದಿನ ಸಂಖ್ಯೆಯನ್ನು ಗುರುತಿಸಿ.",
        "संख्याओं का क्रम देखिए और अगली संख्या पहचानिए।",
    ),

    # HIGHER LEVEL

    "one-rupee": (
        "ಇದು ಒಂದು ರೂಪಾಯಿಯ ನಾಣ್ಯ.",
        "यह एक रुपये का सिक्का है।",
    ),

    "two-rupees": (
        "ಇದು ಎರಡು ರೂಪಾಯಿಯ ನಾಣ್ಯ.",
        "यह दो रुपये का सिक्का है।",
    ),

    "five-rupees": (
        "ಇದು ಐದು ರೂಪಾಯಿಯ ನಾಣ್ಯ.",
        "यह पाँच रुपये का सिक्का है।",
    ),

    "ten-rupees": (
        "ಇದು ಹತ್ತು ರೂಪಾಯಿಯ ನಾಣ್ಯ.",
        "यह दस रुपये का सिक्का है।",
    ),

    "ten-rupee-note": (
        "ಇದು ಹತ್ತು ರೂಪಾಯಿಯ ನೋಟು.",
        "यह दस रुपये का नोट है।",
    ),

    "twenty-rupees": (
        "ಇದು ಇಪ್ಪತ್ತು ರೂಪಾಯಿಯ ನೋಟು.",
        "यह बीस रुपये का नोट है।",
    ),

    "fifty-rupees": (
        "ಇದು ಐವತ್ತು ರೂಪಾಯಿಯ ನೋಟು.",
        "यह पचास रुपये का नोट है।",
    ),

    "hundred-rupees": (
        "ಇದು ನೂರು ರೂಪಾಯಿಯ ನೋಟು.",
        "यह सौ रुपये का नोट है।",
    ),

    "counting-money": (
        "ನಾಣ್ಯಗಳು ಮತ್ತು ನೋಟುಗಳ ಮೌಲ್ಯವನ್ನು ಸೇರಿಸಿ.",
        "सिक्कों और नोटों के मूल्य को जोड़िए।",
    ),

    "reading-a-clock": (
        "ಗಡಿಯಾರವನ್ನು ಗಮನಿಸಿ. ಗಂಟೆ ಮತ್ತು ನಿಮಿಷದ ಮುಳ್ಳುಗಳನ್ನು ಗುರುತಿಸಿ.",
        "घड़ी को देखिए। घंटे और मिनट की सुइयों को पहचानिए।",
    ),

    "hours": (
        "ಒಂದು ದಿನದಲ್ಲಿ ಇಪ್ಪತ್ತನಾಲ್ಕು ಗಂಟೆಗಳಿವೆ.",
        "एक दिन में चौबीस घंटे होते हैं।",
    ),

    "minutes": (
        "ಒಂದು ಗಂಟೆಯಲ್ಲಿ ಅರವತ್ತು ನಿಮಿಷಗಳಿವೆ.",
        "एक घंटे में साठ मिनट होते हैं।",
    ),

    "seconds": (
        "ಒಂದು ನಿಮಿಷದಲ್ಲಿ ಅರವತ್ತು ಸೆಕೆಂಡುಗಳಿವೆ.",
        "एक मिनट में साठ सेकंड होते हैं।",
    ),

    "days": (
        "ಒಂದು ವಾರದಲ್ಲಿ ಏಳು ದಿನಗಳಿವೆ.",
        "एक सप्ताह में सात दिन होते हैं।",
    ),

    "months": (
        "ಒಂದು ವರ್ಷದಲ್ಲಿ ಹನ್ನೆರಡು ತಿಂಗಳುಗಳಿವೆ.",
        "एक वर्ष में बारह महीने होते हैं।",
    ),

    "calendar": (
        "ದಿನಾಂಕ, ದಿನ ಮತ್ತು ತಿಂಗಳನ್ನು ತಿಳಿಯಲು ಕ್ಯಾಲೆಂಡರ್ ಬಳಸುತ್ತೇವೆ.",
        "तारीख, दिन और महीना जानने के लिए कैलेंडर का उपयोग करते हैं।",
    ),

    "length": (
        "ವಸ್ತುವಿನ ಉದ್ದವನ್ನು ಅಳತೆಪಟ್ಟಿಯಿಂದ ಅಳೆಯಬಹುದು.",
        "किसी वस्तु की लंबाई को पैमाने से माप सकते हैं।",
    ),

    "centimetres": (
        "ಚಿಕ್ಕ ವಸ್ತುಗಳ ಉದ್ದವನ್ನು ಸೆಂಟಿಮೀಟರ್‌ಗಳಲ್ಲಿ ಅಳೆಯಬಹುದು.",
        "छोटी वस्तुओं की लंबाई सेंटीमीटर में माप सकते हैं।",
    ),

    "metres": (
        "ಒಂದು ಮೀಟರ್ ಎಂದರೆ ನೂರು ಸೆಂಟಿಮೀಟರ್.",
        "एक मीटर में सौ सेंटीमीटर होते हैं।",
    ),

    "weight": (
        "ವಸ್ತುವಿನ ತೂಕವನ್ನು ತೂಕದ ಯಂತ್ರದಿಂದ ಅಳೆಯಬಹುದು.",
        "किसी वस्तु का वजन तराजू से माप सकते हैं।",
    ),

    "grams": (
        "ಕಡಿಮೆ ದ್ರವ್ಯರಾಶಿಯನ್ನು ಗ್ರಾಂಗಳಲ್ಲಿ ಅಳೆಯಬಹುದು.",
        "कम द्रव्यमान को ग्राम में माप सकते हैं।",
    ),

    "kilograms": (
        "ಒಂದು ಕಿಲೋಗ್ರಾಂ ಎಂದರೆ ಸಾವಿರ ಗ್ರಾಂ.",
        "एक किलोग्राम में एक हजार ग्राम होते हैं।",
    ),

    "capacity": (
        "ಪಾತ್ರೆಯಲ್ಲಿ ಎಷ್ಟು ದ್ರವವನ್ನು ತುಂಬಬಹುದು ಎಂಬುದನ್ನು ಅದರ ಸಾಮರ್ಥ್ಯ ಎನ್ನುತ್ತೇವೆ.",
        "किसी बर्तन में कितना तरल आ सकता है, इसे उसकी धारिता कहते हैं।",
    ),

    "litres": (
        "ನೀರು ಮತ್ತು ಹಾಲಿನ ಪ್ರಮಾಣವನ್ನು ಲೀಟರ್‌ಗಳಲ್ಲಿ ಅಳೆಯಬಹುದು.",
        "पानी और दूध की मात्रा लीटर में माप सकते हैं।",
    ),

    "temperature": (
        "ತಾಪಮಾನವನ್ನು ಥರ್ಮಾಮೀಟರ್‌ನಿಂದ ಅಳೆಯುತ್ತೇವೆ.",
        "तापमान को थर्मामीटर से मापते हैं।",
    ),

    # EXPERT LEVEL

    "fruit-shopping": (
        "ಹಣ್ಣುಗಳ ಬೆಲೆಯನ್ನು ಗಮನಿಸಿ. ಒಟ್ಟು ಬೆಲೆಯನ್ನು ಲೆಕ್ಕ ಮಾಡಿ.",
        "फलों की कीमत देखिए और कुल कीमत जोड़िए।",
    ),

    "vegetable-shopping": (
        "ತರಕಾರಿಗಳ ಬೆಲೆಯನ್ನು ಸೇರಿಸಿ.",
        "सब्जियों की कीमतों को जोड़िए।",
    ),

    "finding-change": (
        "ಕೊಟ್ಟ ಹಣದಿಂದ ವಸ್ತುವಿನ ಬೆಲೆಯನ್ನು ಕಳೆದರೆ ಉಳಿದ ಹಣ ಸಿಗುತ್ತದೆ.",
        "दिए गए पैसे में से वस्तु की कीमत घटाने पर बाकी पैसे मिलते हैं।",
    ),

    "school-supplies": (
        "ಪುಸ್ತಕ ಮತ್ತು ಪೆನ್ಸಿಲ್‌ಗಳ ಒಟ್ಟು ಬೆಲೆಯನ್ನು ಲೆಕ್ಕ ಮಾಡಿ.",
        "किताबों और पेंसिलों की कुल कीमत निकालिए।",
    ),

    "sharing-food": (
        "ಆಹಾರವನ್ನು ಸಮಾನ ಭಾಗಗಳಾಗಿ ಹಂಚಿಕೊಳ್ಳಿ.",
        "भोजन को बराबर भागों में बाँटिए।",
    ),

    "half": (
        "ಒಂದು ವಸ್ತುವನ್ನು ಎರಡು ಸಮಾನ ಭಾಗಗಳಾಗಿ ಮಾಡಿದಾಗ ಪ್ರತಿಯೊಂದು ಭಾಗ ಅರ್ಧವಾಗಿರುತ್ತದೆ.",
        "किसी वस्तु को दो बराबर भागों में बाँटने पर प्रत्येक भाग आधा होता है।",
    ),

    "quarter": (
        "ಒಂದು ವಸ್ತುವನ್ನು ನಾಲ್ಕು ಸಮಾನ ಭಾಗಗಳಾಗಿ ಮಾಡಿದಾಗ ಪ್ರತಿಯೊಂದು ಭಾಗ ಕಾಲು ಭಾಗವಾಗಿರುತ್ತದೆ.",
        "किसी वस्तु को चार बराबर भागों में बाँटने पर प्रत्येक भाग एक चौथाई होता है।",
    ),

    "fractions": (
        "ಭಿನ್ನರಾಶಿಯು ಒಂದು ಪೂರ್ಣ ವಸ್ತುವಿನ ಭಾಗವನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
        "भिन्न किसी पूरी वस्तु के एक भाग को दर्शाता है।",
    ),

    "bus-fare": (
        "ಬಸ್ ಪ್ರಯಾಣದ ದರವನ್ನು ಗಮನಿಸಿ. ಅಗತ್ಯವಿರುವ ಹಣವನ್ನು ಲೆಕ್ಕ ಮಾಡಿ.",
        "बस का किराया देखिए और आवश्यक पैसे गिनिए।",
    ),

    "daily-schedule": (
        "ದಿನದ ಚಟುವಟಿಕೆಗಳಿಗೆ ಸರಿಯಾದ ಸಮಯವನ್ನು ನಿಗದಿಪಡಿಸಿ.",
        "दिन की गतिविधियों के लिए उचित समय तय कीजिए।",
    ),

    "measuring-water": (
        "ಅಳತೆಯ ಪಾತ್ರೆಯನ್ನು ಬಳಸಿ ನೀರಿನ ಪ್ರಮಾಣವನ್ನು ಅಳೆಯಿರಿ.",
        "मापने वाले बर्तन से पानी की मात्रा मापिए।",
    ),

    "measuring-objects": (
        "ಅಳತೆಪಟ್ಟಿಯನ್ನು ಬಳಸಿ ವಸ್ತುಗಳ ಉದ್ದವನ್ನು ಅಳೆಯಿರಿ.",
        "पैमाने का उपयोग करके वस्तुओं की लंबाई मापिए।",
    ),

    "saving-money": (
        "ಭವಿಷ್ಯದ ಅಗತ್ಯಗಳಿಗಾಗಿ ಸ್ವಲ್ಪ ಹಣವನ್ನು ಉಳಿಸಿ.",
        "भविष्य की जरूरतों के लिए कुछ पैसे बचाइए।",
    ),

    "simple-budget": (
        "ನಿಮ್ಮ ಬಳಿ ಇರುವ ಹಣ ಮತ್ತು ಖರ್ಚನ್ನು ಹೋಲಿಸಿ.",
        "अपने पास उपलब्ध पैसे और खर्च की तुलना कीजिए।",
    ),

    "everyday-mathematics": (
        "ಎಣಿಕೆ, ಹಣ, ಸಮಯ ಮತ್ತು ಅಳತೆಗಳಲ್ಲಿ ಗಣಿತವನ್ನು ಬಳಸುತ್ತೇವೆ.",
        "गिनती, पैसे, समय और माप में गणित का उपयोग करते हैं।",
    ),
}


def get_translation(slug):

    if slug in TRANSLATIONS:
        return TRANSLATIONS[slug]

    match = re.fullmatch(r"number-(\d+)", slug)

    if match:

        n = int(match.group(1))

        if 0 <= n <= 100:

            return (
                f"ಇದು ಸಂಖ್ಯೆ {n}. "
                f"ಈ ಸಂಖ್ಯೆಯನ್ನು ಓದಿ ಮತ್ತು ಬರೆಯಿರಿ.",

                f"यह संख्या {n} है। "
                f"इस संख्या को पढ़िए और लिखिए।",
            )

    match = re.fullmatch(
        r"addition-practice-(\d+)", slug
    )

    if match:

        n = int(match.group(1))

        return (
            f"{n} ಮತ್ತು {n} ಸೇರಿಸಿದರೆ {n * 2}. "
            f"ಎರಡೂ ಗುಂಪುಗಳ ವಸ್ತುಗಳನ್ನು ಒಟ್ಟಿಗೆ ಎಣಿಸಿ.",

            f"{n} और {n} जोड़ने पर {n * 2} होते हैं। "
            f"दोनों समूहों की वस्तुओं को मिलाकर गिनिए।",
        )

    match = re.fullmatch(
        r"subtraction-practice-(\d+)", slug
    )

    if match:

        n = int(match.group(1))

        return (
            f"{n * 2} ರಿಂದ {n} ಕಳೆದರೆ {n} ಉಳಿಯುತ್ತದೆ. "
            f"ಉಳಿದ ವಸ್ತುಗಳನ್ನು ಎಣಿಸಿ.",

            f"{n * 2} में से {n} घटाने पर {n} बचते हैं। "
            f"बची हुई वस्तुओं को गिनिए।",
        )

    match = re.fullmatch(r"table-(\d+)", slug)

    if match:

        n = int(match.group(1))

        kannada = "\n".join(
            f"{n} ಗುಣಿಸು {i} ಸಮ {n * i}."
            for i in range(1, 11)
        )

        hindi = "\n".join(
            f"{n} गुणा {i} बराबर {n * i}।"
            for i in range(1, 11)
        )

        return kannada, hindi

    match = re.fullmatch(
        r"division-practice-(\d+)", slug
    )

    if match:

        n = int(match.group(1))

        return (
            f"{n * 2} ಸೇಬುಗಳನ್ನು ಇಬ್ಬರಿಗೆ ಸಮಾನವಾಗಿ ಹಂಚಿ. "
            f"ಪ್ರತಿಯೊಬ್ಬರಿಗೆ {n} ಸೇಬುಗಳು ಸಿಗುತ್ತವೆ.",

            f"{n * 2} सेबों को दो लोगों में बराबर बाँटिए। "
            f"प्रत्येक व्यक्ति को {n} सेब मिलेंगे।",
        )

    return None


class Command(BaseCommand):

    help = "Add Kannada and Hindi Mathematics content"

    @transaction.atomic
    def handle(self, *args, **options):

        updated = 0
        unchanged = 0
        missing = []

        contents = (
            LessonContent.objects
            .filter(
                lesson__chapter__subject__slug="mathematics",
                lesson__chapter__is_published=True,
                lesson__is_published=True,
                content_type="text",
                order=1,
            )
            .select_related("lesson")
            .order_by("id")
        )

        for content in contents:

            lesson = content.lesson

            translation = get_translation(
                lesson.slug
            )

            if translation is None:

                if (
                    content.text_kannada.strip()
                    and content.text_hindi.strip()
                ):
                    unchanged += 1
                else:
                    missing.append(
                        f"{lesson.title} [{lesson.slug}]"
                    )

                continue

            kannada, hindi = translation

            fields = []

            # Preserve existing translations.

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
                        f"TRANSLATED: {lesson.title}"
                    )
                )

            else:

                unchanged += 1

        self.stdout.write("\n" + "=" * 50)
        self.stdout.write("MATHEMATICS TRANSLATION REPORT")
        self.stdout.write("=" * 50)

        self.stdout.write(
            f"Total content blocks: {contents.count()}"
        )

        self.stdout.write(
            f"Updated: {updated}"
        )

        self.stdout.write(
            f"Already translated: {unchanged}"
        )

        self.stdout.write(
            f"Missing translations: {len(missing)}"
        )

        if missing:

            self.stdout.write(
                self.style.WARNING(
                    "\nRemaining lessons:"
                )
            )

            for item in missing:
                self.stdout.write(item)

        else:

            self.stdout.write(
                self.style.SUCCESS(
                    "\nAll selected Mathematics content translated."
                )
            )
