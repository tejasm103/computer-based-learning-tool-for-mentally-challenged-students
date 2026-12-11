
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import (
    Subject,
    Chapter,
    Lesson,
    LessonContent,
    LearningLevel,
)


FRONTEND = Path(__file__).resolve().parents[5] / "frontend"

IMAGE_ROOT = FRONTEND / "assets/images/lessons"


VOWELS = [
    ("अ", "अनार", "Pomegranate", "pomegranate"),
    ("आ", "आम", "Mango", "mango"),
    ("इ", "इमली", "Tamarind", "tamarind"),
    ("ई", "ईख", "Sugarcane", "sugarcane"),
    ("उ", "उल्लू", "Owl", "owl"),
    ("ऊ", "ऊन", "Wool", "wool"),
    ("ऋ", "ऋषि", "Sage", "sage"),
    ("ए", "एड़ी", "Heel", "heel"),
    ("ऐ", "ऐनक", "Spectacles", "spectacles"),
    ("ओ", "ओखली", "Mortar", "mortar"),
    ("औ", "औरत", "Woman", "woman"),
    ("अं", "अंगूर", "Grapes", "grapes"),
    ("अः", "", "", ""),
]


CONSONANTS = [
    ("क", "कमल", "Lotus", "lotus"),
    ("ख", "खरगोश", "Rabbit", "rabbit"),
    ("ग", "गमला", "Flower pot", "flower-pot"),
    ("घ", "घर", "House", "house"),
    ("ङ", "", "", ""),
    ("च", "चम्मच", "Spoon", "spoon"),
    ("छ", "छाता", "Umbrella", "umbrella"),
    ("ज", "जहाज", "Ship", "ship"),
    ("झ", "झरना", "Waterfall", "waterfall"),
    ("ञ", "", "", ""),
    ("ट", "टमाटर", "Tomato", "tomato"),
    ("ठ", "ठेला", "Cart", "cart"),
    ("ड", "डमरू", "Drum", "drum"),
    ("ढ", "ढोल", "Drum", "drum"),
    ("ण", "", "", ""),
    ("त", "तरबूज", "Watermelon", "watermelon"),
    ("थ", "थाली", "Plate", "plate"),
    ("द", "दरवाजा", "Door", "door"),
    ("ध", "धनुष", "Bow", ""),
    ("न", "नल", "Tap", "tap"),
    ("प", "पतंग", "Kite", "kite"),
    ("फ", "फल", "Fruit", "fruit"),
    ("ब", "बकरी", "Goat", "goat"),
    ("भ", "भालू", "Bear", "bear"),
    ("म", "मछली", "Fish", "fish"),
    ("य", "योग", "Yoga", "yoga"),
    ("र", "रथ", "Chariot", "chariot"),
    ("ल", "लड्डू", "Laddu", "laddu"),
    ("व", "वन", "Forest", "forest"),
    ("श", "शेर", "Lion", "lion"),
    ("ष", "", "", ""),
    ("स", "सेब", "Apple", "apple"),
    ("ह", "हाथी", "Elephant", "elephant"),
    ("ड़", "", "", ""),
    ("ढ़", "", "", ""),
    ("क्ष", "क्षमा", "Forgiveness", ""),
    ("त्र", "त्रिकोण", "Triangle", "triangle"),
    ("ज्ञ", "ज्ञान", "Knowledge", "book"),
]


MATRAS = [
    ("अ", "", "कमल"),
    ("आ", "ा", "माला"),
    ("इ", "ि", "किताब"),
    ("ई", "ी", "मछली"),
    ("उ", "ु", "गुलाब"),
    ("ऊ", "ू", "फूल"),
    ("ऋ", "ृ", "वृक्ष"),
    ("ए", "े", "सेब"),
    ("ऐ", "ै", "मैना"),
    ("ओ", "ो", "मोर"),
    ("औ", "ौ", "कौआ"),
    ("अं", "ं", "अंगूर"),
]


WORDS = [
    (
        "Fruits", "फल",
        "सेब, आम, केला, अंगूर।",
        "Apple, mango, banana and grapes.",
        "apple"
    ),
    (
        "Animals", "जानवर",
        "कुत्ता, बिल्ली, हाथी, गाय।",
        "Dog, cat, elephant and cow.",
        "elephant"
    ),
    (
        "Birds", "पक्षी",
        "तोता, मोर, कबूतर, कौआ।",
        "Parrot, peacock, pigeon and crow.",
        "parrot"
    ),
    (
        "Vegetables", "सब्जियाँ",
        "गाजर, आलू, टमाटर।",
        "Carrot, potato and tomato.",
        "tomato"
    ),
    (
        "Colours", "रंग",
        "लाल, नीला, हरा, पीला।",
        "Red, blue, green and yellow.",
        "colours"
    ),
    (
        "Numbers", "संख्याएँ",
        "एक, दो, तीन, चार, पाँच।",
        "One, two, three, four and five.",
        "five"
    ),
    (
        "Family", "परिवार",
        "माता, पिता, भाई, बहन।",
        "Mother, father, brother and sister.",
        "family"
    ),
    (
        "Body Parts", "शरीर के अंग",
        "आँख, कान, नाक, हाथ, पैर।",
        "Eye, ear, nose, hand and leg.",
        "human-body"
    ),
    (
        "School Objects", "विद्यालय की वस्तुएँ",
        "किताब, कलम, पेंसिल, बस्ता।",
        "Book, pen, pencil and school bag.",
        "book"
    ),
    (
        "Flowers", "फूल",
        "कमल, गुलाब, चमेली।",
        "Lotus, rose and jasmine.",
        "lotus"
    ),
    (
        "Transport", "यातायात",
        "बस, कार, रेलगाड़ी, विमान।",
        "Bus, car, train and aeroplane.",
        "aeroplane"
    ),
    (
        "Action Words", "क्रिया",
        "पढ़ना, लिखना, चलना, खाना।",
        "Read, write, walk and eat.",
        "reading"
    ),
]


READING = [
    (
        "My Home", "मेरा घर",
        "यह मेरा घर है। मैं अपने घर में रहता हूँ। "
        "मैं अपनी चीजें व्यवस्थित रखता हूँ।",
        "This is my home. I keep my belongings organised.",
        "house"
    ),
    (
        "My School", "मेरा विद्यालय",
        "मैं विद्यालय जाता हूँ। "
        "मैं अपने दोस्तों के साथ पढ़ता हूँ।",
        "I go to school and learn with my friends.",
        "school"
    ),
    (
        "Elephant", "हाथी",
        "हाथी एक बड़ा जानवर है। "
        "उसकी सूँड लंबी होती है।",
        "An elephant is a large animal with a long trunk.",
        "elephant"
    ),
    (
        "Garden", "बगीचा",
        "बगीचे में फूल और पेड़ हैं। "
        "पक्षी बगीचे में आते हैं।",
        "A garden has flowers, trees and visiting birds.",
        "garden"
    ),
    (
        "Healthy Habits", "अच्छी आदतें",
        "खाना खाने से पहले हाथ धोएँ। "
        "साफ पानी पिएँ।",
        "Wash your hands before meals and drink clean water.",
        "handwashing"
    ),
    (
        "Fruit Shop", "फलों की दुकान",
        "दुकान में सेब और आम हैं। "
        "मैं एक सेब चुनता हूँ।",
        "The shop has apples and mangoes. I choose an apple.",
        "shop"
    ),
    (
        "Rain", "बारिश",
        "बारिश हो रही है। "
        "मैं छाते का उपयोग करता हूँ।",
        "It is raining. I use an umbrella.",
        "umbrella"
    ),
    (
        "My Friend", "मेरा दोस्त",
        "हम साथ पढ़ते हैं। "
        "हम एक दूसरे की मदद करते हैं।",
        "We learn together and help each other.",
        "friends"
    ),
]


COMMUNICATION = [
    (
        "Greetings", "नमस्ते",
        "नमस्ते। आप कैसे हैं?",
        "Hello. How are you?",
        "greeting"
    ),
    (
        "Introduction", "परिचय",
        "मेरा नाम ____ है।",
        "My name is ____.",
        "student"
    ),
    (
        "Thank You", "धन्यवाद",
        "आपकी मदद के लिए धन्यवाद।",
        "Thank you for your help.",
        ""
    ),
    (
        "Asking for Help", "मदद माँगना",
        "कृपया मेरी मदद कीजिए। "
        "मुझे फिर से दिखाइए।",
        "Please help me. Please show me again.",
        "teacher"
    ),
    (
        "Expressing Needs", "जरूरत बताना",
        "मुझे पानी चाहिए। मुझे आराम चाहिए।",
        "I need water. I need a break.",
        "water"
    ),
    (
        "Feelings", "भावनाएँ",
        "मैं खुश हूँ। मैं उदास हूँ।",
        "I am happy. I am sad.",
        "emotions"
    ),
    (
        "Shopping", "खरीदारी",
        "इसकी कीमत कितनी है? मुझे एक सेब चाहिए।",
        "How much does this cost? I want an apple.",
        "shop"
    ),
    (
        "Classroom", "कक्षा",
        "कृपया मुझे किताब दीजिए। धन्यवाद।",
        "Please give me the book. Thank you.",
        "book"
    ),
]


class Command(BaseCommand):

    help = "Create Hindi Learning Lab"

    @transaction.atomic
    def handle(self, *args, **options):

        self.created = 0
        self.updated = 0
        self.missing = set()

        subject = Subject.objects.get(slug="hindi")

        definitions = [
            ("Foundation", "varnamala", "Varnamala"),
            ("Basic", "matras", "Matras"),
            ("Intermediate", "barakhadi", "Barakhadi"),
            ("Advanced", "word-building", "Word Building"),
            ("Higher", "reading", "Reading"),
            ("Expert", "communication", "Communication"),
        ]

        chapters = {}

        for index, (level_name, slug, title) in enumerate(
            definitions, 1
        ):

            level = LearningLevel.objects.get(
                name__iexact=level_name
            )

            chapter, _ = Chapter.objects.get_or_create(
                subject=subject,
                slug=slug,
                defaults={
                    "title": title,
                    "level": level,
                    "description": f"Learn Hindi {title}",
                    "icon": "अ",
                    "order": index,
                }
            )

            chapters[slug] = chapter

        # Hindi alphabet

        for index, item in enumerate(
            VOWELS + CONSONANTS, 1
        ):

            letter, word, meaning, image = item

            title = (
                f"{letter} — {word}" if word else letter
            )

            if word:

                hindi = (
                    f"यह {letter} अक्षर है। "
                    f"{letter} से {word}। "
                    f"{word} बोलिए।"
                )

                english = (
                    f"Learn the Hindi letter {letter}. "
                    f"{word} means {meaning}. "
                    "Listen and repeat."
                )

            else:

                hindi = (
                    f"इस चिह्न को पहचानिए: {letter}। "
                    "शिक्षक के साथ अभ्यास कीजिए।"
                )

                english = (
                    f"Recognise {letter}. "
                    "Practise with your teacher."
                )

            self.add_lesson(
                chapters["varnamala"],
                f"letter-{index:02d}",
                title,
                hindi,
                english,
                image,
                index
            )

        # Matras

        for index, (letter, sign, example) in enumerate(
            MATRAS, 1
        ):

            self.add_lesson(
                chapters["matras"],
                f"matra-{index:02d}",
                f"{letter} — {example}",
                f"स्वर {letter}। मात्रा {sign}। "
                f"उदाहरण: {example}।",
                f"Learn the vowel sign for {letter}. "
                f"Example: {example}.",
                "",
                index
            )

        # Barakhadi

        bases = [
            "क", "ख", "ग", "घ", "च", "छ",
            "ज", "झ", "ट", "ठ", "ड", "ढ",
            "त", "थ", "द", "ध", "न", "प",
            "फ", "ब", "भ", "म", "य", "र",
            "ल", "व", "श", "स", "ह",
        ]

        signs = [
            "", "ा", "ि", "ी", "ु", "ू",
            "े", "ै", "ो", "ौ", "ं", "ः",
        ]

        for index, base in enumerate(bases, 1):

            forms = " ".join(
                base + sign for sign in signs
            )

            self.add_lesson(
                chapters["barakhadi"],
                f"barakhadi-{index:02d}",
                f"{base} — बारहखड़ी",
                f"{forms}। धीरे धीरे पढ़िए।",
                f"Practise the vowel combinations: {forms}",
                "",
                index
            )

        # Vocabulary, reading and communication

        datasets = {
            "word-building": WORDS,
            "reading": READING,
            "communication": COMMUNICATION,
        }

        for slug, dataset in datasets.items():

            for index, item in enumerate(dataset, 1):

                title, native, hindi, english, image = item

                self.add_lesson(
                    chapters[slug],
                    f"lesson-{index:02d}",
                    f"{native} — {title}",
                    hindi,
                    english,
                    image,
                    index
                )

        for chapter in chapters.values():

            if chapter.lessons.filter(
                is_published=True
            ).exists():

                chapter.is_published = True

                chapter.save(
                    update_fields=["is_published"]
                )

        self.stdout.write(
            self.style.SUCCESS(
                "\nHINDI LEARNING LAB REPORT"
            )
        )

        self.stdout.write(
            f"Created: {self.created}"
        )

        self.stdout.write(
            f"Existing lessons updated: {self.updated}"
        )

        self.stdout.write(
            f"Missing images: {len(self.missing)}"
        )

        for image in sorted(self.missing):

            self.stdout.write(image + ".jpg")

    def find_image(self, name):

        if not name:
            return ""

        folders = [
            "hindi",
            "english",
            "kannada",
            "animals",
            "fruits",
            "colours",
        ]

        for folder in folders:

            path = IMAGE_ROOT / folder / f"{name}.jpg"

            if path.is_file():

                return path.relative_to(
                    FRONTEND
                ).as_posix()

        self.missing.add(name)

        return ""

    def add_lesson(
        self,
        chapter,
        slug,
        title,
        hindi,
        english,
        image,
        order
    ):

        image_path = self.find_image(image)

        lesson, created = Lesson.objects.get_or_create(
            chapter=chapter,
            slug=slug,
            defaults={
                "title": title,
                "description": english,
                "learning_objective": english,
                "estimated_minutes": 5,
                "order": order,
                "is_published": True,
            }
        )

        lesson.title = title
        lesson.is_published = True

        if image_path:

            lesson.thumbnail = image_path

        lesson.save()

        content, _ = LessonContent.objects.get_or_create(
            lesson=lesson,
            content_type="text",
            order=1,
            defaults={
                "title": title,
            }
        )

        content.title = title
        content.text_hindi = hindi
        content.text_english = english

        if image_path:

            content.image = image_path
            content.image_alt = title

        content.save()

        if created:

            self.created += 1

        else:

            self.updated += 1

        self.stdout.write(
            f"Ready: {title}"
        )
