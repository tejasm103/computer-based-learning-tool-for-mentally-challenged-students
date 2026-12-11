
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

IMAGE_ROOT = "assets/images/lessons/kannada"


# ==========================================
# KANNADA VOWELS AND CONSONANTS
# ==========================================

VOWELS = [
    ("ಅ", "ಅರಸ", "King", "king"),
    ("ಆ", "ಆನೆ", "Elephant", "elephant"),
    ("ಇ", "ಇಲಿ", "Mouse", "mouse"),
    ("ಈ", "ಈಜು", "Swimming", "swimming"),
    ("ಉ", "ಉಂಗುರ", "Ring", "ring"),
    ("ಊ", "ಊಟ", "Meal", "meal"),
    ("ಋ", "ಋಷಿ", "Sage", "sage"),
    ("ಎ", "ಎಲೆ", "Leaf", "leaf"),
    ("ಏ", "ಏಣಿ", "Ladder", "ladder"),
    ("ಐ", "ಐದು", "Five", "five"),
    ("ಒ", "ಒಂಟೆ", "Camel", "camel"),
    ("ಓ", "ಓದು", "Reading", "reading"),
    ("ಔ", "ಔಷಧ", "Medicine", "medicine"),
    ("ಅಂ", "ಅಂಗಡಿ", "Shop", "shop"),
    ("ಅಃ", "", "", ""),
]


CONSONANTS = [
    ("ಕ", "ಕಮಲ", "Lotus", "lotus"),
    ("ಖ", "ಖಡ್ಗಮೃಗ", "Rhinoceros", "rhinoceros"),
    ("ಗ", "ಗಡಿಯಾರ", "Clock", "clock"),
    ("ಘ", "ಘಂಟೆ", "Bell", "bell"),
    ("ಙ", "", "", ""),
    ("ಚ", "ಚಮಚ", "Spoon", "spoon"),
    ("ಛ", "ಛತ್ರಿ", "Umbrella", "umbrella"),
    ("ಜ", "ಜಿಂಕೆ", "Deer", "deer"),
    ("ಝ", "ಝರಿ", "Waterfall", "waterfall"),
    ("ಞ", "", "", ""),
    ("ಟ", "ಟೊಮೇಟೊ", "Tomato", "tomato"),
    ("ಠ", "ಠಾಣೆ", "Police station", "police-station"),
    ("ಡ", "ಡಬ್ಬಿ", "Box", "box"),
    ("ಢ", "", "", ""),
    ("ಣ", "", "", ""),
    ("ತ", "ತರಕಾರಿ", "Vegetables", "vegetables"),
    ("ಥ", "", "", ""),
    ("ದ", "ದೋಣಿ", "Boat", "boat"),
    ("ಧ", "ಧ್ವಜ", "Flag", "flag"),
    ("ನ", "ನಾಯಿ", "Dog", "dog"),
    ("ಪ", "ಪಾರಿವಾಳ", "Pigeon", "pigeon"),
    ("ಫ", "ಫಲ", "Fruit", "fruit"),
    ("ಬ", "ಬಾಳೆಹಣ್ಣು", "Banana", "banana"),
    ("ಭ", "ಭೂಮಿ", "Earth", "earth"),
    ("ಮ", "ಮನೆ", "House", "house"),
    ("ಯ", "ಯಂತ್ರ", "Machine", "machine"),
    ("ರ", "ರಥ", "Chariot", "chariot"),
    ("ಲ", "ಲೋಟ", "Tumbler", "tumbler"),
    ("ವ", "ವಿಮಾನ", "Aeroplane", "aeroplane"),
    ("ಶ", "ಶಾಲೆ", "School", "school"),
    ("ಷ", "", "", ""),
    ("ಸ", "ಸೇಬು", "Apple", "apple"),
    ("ಹ", "ಹಸು", "Cow", "cow"),
    ("ಳ", "", "", ""),
]


# ==========================================
# KAGUNITA
# ==========================================

KAGUNITA_BASES = [
    "ಕ", "ಗ", "ಚ", "ಜ", "ಟ",
    "ಡ", "ತ", "ದ", "ನ", "ಪ",
    "ಬ", "ಮ", "ಯ", "ರ", "ಲ",
    "ವ", "ಶ", "ಸ", "ಹ",
]

VOWEL_SIGNS = [
    "", "ಾ", "ಿ", "ೀ", "ು", "ೂ",
    "ೃ", "ೆ", "ೇ", "ೈ", "ೊ",
    "ೋ", "ೌ", "ಂ", "ಃ",
]


# ==========================================
# WORD BUILDING
# ==========================================

WORDS = [
    ("Fruits", "ಹಣ್ಣುಗಳು",
     "ಸೇಬು, ಮಾವಿನಹಣ್ಣು, ಬಾಳೆಹಣ್ಣು.",
     "Apple, mango and banana.", "apple"),

    ("Animals", "ಪ್ರಾಣಿಗಳು",
     "ನಾಯಿ, ಬೆಕ್ಕು, ಆನೆ, ಹಸು.",
     "Dog, cat, elephant and cow.", "elephant"),

    ("Birds", "ಪಕ್ಷಿಗಳು",
     "ಗಿಳಿ, ಕಾಗೆ, ನವಿಲು.",
     "Parrot, crow and peacock.", "parrot"),

    ("Vegetables", "ತರಕಾರಿಗಳು",
     "ಕ್ಯಾರೆಟ್, ಆಲೂಗಡ್ಡೆ, ಟೊಮೇಟೊ.",
     "Carrot, potato and tomato.", "tomato"),

    ("Colours", "ಬಣ್ಣಗಳು",
     "ಕೆಂಪು, ಹಸಿರು, ನೀಲಿ, ಹಳದಿ.",
     "Red, green, blue and yellow.", "colours"),

    ("Numbers", "ಸಂಖ್ಯೆಗಳು",
     "ಒಂದು, ಎರಡು, ಮೂರು, ನಾಲ್ಕು, ಐದು.",
     "One, two, three, four and five.", "five"),

    ("Family", "ಕುಟುಂಬ",
     "ಅಮ್ಮ, ಅಪ್ಪ, ಅಣ್ಣ, ಅಕ್ಕ.",
     "Mother, father, elder brother and elder sister.",
     "family"),

    ("Body Parts", "ದೇಹದ ಭಾಗಗಳು",
     "ತಲೆ, ಕೈ, ಕಾಲು, ಕಣ್ಣು, ಕಿವಿ.",
     "Head, hand, leg, eye and ear.", "human-body"),

    ("School Objects", "ಶಾಲೆಯ ವಸ್ತುಗಳು",
     "ಪುಸ್ತಕ, ಪೆನ್ನು, ಪೆನ್ಸಿಲ್, ಚೀಲ.",
     "Book, pen, pencil and bag.", "book"),

    ("Action Words", "ಕ್ರಿಯಾಪದಗಳು",
     "ಓದು, ಬರೆ, ನಡೆ, ಕುಡಿ.",
     "Read, write, walk and drink.", "reading"),

    ("Flowers", "ಹೂವುಗಳು",
     "ಗುಲಾಬಿ, ಕಮಲ, ಮಲ್ಲಿಗೆ.",
     "Rose, lotus and jasmine.", "lotus"),

    ("Transport", "ಸಾರಿಗೆ",
     "ಬಸ್ಸು, ಕಾರು, ರೈಲು, ವಿಮಾನ.",
     "Bus, car, train and aeroplane.", "aeroplane"),

    ("Opposite Words", "ವಿರುದ್ಧಾರ್ಥಕ ಪದಗಳು",
     "ದೊಡ್ಡ - ಚಿಕ್ಕ. ಬಿಸಿ - ತಣ್ಣಗೆ.",
     "Big and small. Hot and cold.", ""),

    ("Days", "ವಾರದ ದಿನಗಳು",
     "ಸೋಮವಾರ, ಮಂಗಳವಾರ, ಬುಧವಾರ, ಗುರುವಾರ, "
     "ಶುಕ್ರವಾರ, ಶನಿವಾರ, ಭಾನುವಾರ.",
     "Learn the seven days of the week.", "calendar"),

    ("Word Revision", "ಪದಗಳ ಪುನರಾವರ್ತನೆ",
     "ಚಿತ್ರ ನೋಡಿ. ವಸ್ತುವಿನ ಹೆಸರನ್ನು ಹೇಳಿ.",
     "Look at a picture and name the object.", ""),
]


# ==========================================
# SENTENCE BUILDING
# ==========================================

SENTENCES = [
    ("I Am", "ನಾನು",
     "ನಾನು ವಿದ್ಯಾರ್ಥಿ. ನಾನು ಕನ್ನಡ ಕಲಿಯುತ್ತಿದ್ದೇನೆ.",
     "I am a student. I am learning Kannada.", "student"),

    ("My Name", "ನನ್ನ ಹೆಸರು",
     "ನನ್ನ ಹೆಸರು ____. ನಿಮ್ಮ ಹೆಸರು ಏನು?",
     "My name is ____. What is your name?", ""),

    ("This Is", "ಇದು",
     "ಇದು ಒಂದು ಪುಸ್ತಕ. ಇದು ಒಂದು ಪೆನ್ನು.",
     "This is a book. This is a pen.", "book"),

    ("That Is", "ಅದು",
     "ಅದು ಒಂದು ಮನೆ. ಅದು ಒಂದು ಮರ.",
     "That is a house. That is a tree.", "house"),

    ("My Family", "ನನ್ನ ಕುಟುಂಬ",
     "ನಾನು ನನ್ನ ಕುಟುಂಬದೊಂದಿಗೆ ಸಮಯ ಕಳೆಯುತ್ತೇನೆ.",
     "I spend time with my family.", "family"),

    ("My School", "ನನ್ನ ಶಾಲೆ",
     "ನಾನು ಶಾಲೆಯಲ್ಲಿ ಕಲಿಯುತ್ತೇನೆ.",
     "I learn at school.", "school"),

    ("I Like", "ನನಗೆ ಇಷ್ಟ",
     "ನನಗೆ ಹಣ್ಣುಗಳು ಇಷ್ಟ. ನನಗೆ ಓದುವುದು ಇಷ್ಟ.",
     "I like fruits. I like reading.", "apple"),

    ("Action Sentences", "ಕ್ರಿಯೆಯ ವಾಕ್ಯಗಳು",
     "ನಾಯಿ ಓಡುತ್ತದೆ. ಹಕ್ಕಿ ಹಾರುತ್ತದೆ.",
     "The dog runs. The bird flies.", "dog"),

    ("Questions", "ಪ್ರಶ್ನೆಗಳು",
     "ಇದು ಏನು? ನಿಮ್ಮ ಮನೆ ಎಲ್ಲಿದೆ?",
     "What is this? Where is your house?", "house"),

    ("Answers", "ಉತ್ತರಗಳು",
     "ಇದು ಏನು? ಇದು ಒಂದು ಸೇಬು.",
     "What is this? This is an apple.", "apple"),

    ("Description", "ವಿವರಣೆ",
     "ಆನೆ ದೊಡ್ಡದಾಗಿದೆ. ಎಲೆ ಹಸಿರಾಗಿದೆ.",
     "The elephant is big. The leaf is green.", "elephant"),

    ("Sentence Practice", "ವಾಕ್ಯ ಅಭ್ಯಾಸ",
     "ಚಿತ್ರವನ್ನು ನೋಡಿ ಒಂದು ವಾಕ್ಯ ಹೇಳಿ.",
     "Look at the picture and say a sentence.", ""),
]


# ==========================================
# READING
# ==========================================

READING = [
    ("My Home", "ನನ್ನ ಮನೆ",
     "ನನ್ನ ಮನೆ ನನಗೆ ಇಷ್ಟ. ನಾನು ಮನೆಯಲ್ಲಿ ವಿಶ್ರಾಂತಿ "
     "ಪಡೆಯುತ್ತೇನೆ. ನನ್ನ ವಸ್ತುಗಳನ್ನು ಜೋಡಿಸುತ್ತೇನೆ.",
     "I like my home. I rest at home and organise "
     "my belongings.", "house"),

    ("My School", "ನನ್ನ ಶಾಲೆ",
     "ನಾನು ಶಾಲೆಗೆ ಹೋಗುತ್ತೇನೆ. ಶಾಲೆಯಲ್ಲಿ ಓದುತ್ತೇನೆ. "
     "ನನ್ನ ಸ್ನೇಹಿತರೊಂದಿಗೆ ಕಲಿಯುತ್ತೇನೆ.",
     "I go to school. I read and learn with my friends.",
     "school"),

    ("The Elephant", "ಆನೆ",
     "ಆನೆ ದೊಡ್ಡ ಪ್ರಾಣಿ. ಅದಕ್ಕೆ ಉದ್ದವಾದ ಸೊಂಡಿಲಿದೆ. "
     "ಆನೆ ಸಸ್ಯಗಳನ್ನು ತಿನ್ನುತ್ತದೆ.",
     "An elephant is a large animal with a long trunk. "
     "It eats plants.", "elephant"),

    ("The Garden", "ತೋಟ",
     "ತೋಟದಲ್ಲಿ ಹೂವುಗಳು ಮತ್ತು ಮರಗಳಿವೆ. "
     "ಹಕ್ಕಿಗಳು ತೋಟಕ್ಕೆ ಬರುತ್ತವೆ.",
     "There are flowers and trees in the garden. "
     "Birds visit the garden.", "garden"),

    ("The Dog", "ನಾಯಿ",
     "ನಾಯಿ ಒಂದು ಪ್ರಾಣಿ. ಅದಕ್ಕೆ ಆಹಾರ ಮತ್ತು ನೀರು ಬೇಕು. "
     "ನಾವು ಪ್ರಾಣಿಗಳನ್ನು ಪ್ರೀತಿಯಿಂದ ನೋಡಿಕೊಳ್ಳಬೇಕು.",
     "A dog needs food and water. "
     "We should treat animals kindly.", "dog"),

    ("The Rain", "ಮಳೆ",
     "ಮಳೆ ಬರುತ್ತಿದೆ. ನಾನು ಛತ್ರಿಯನ್ನು ಬಳಸುತ್ತೇನೆ.",
     "It is raining. I use an umbrella.", "umbrella"),

    ("The Fruit Shop", "ಹಣ್ಣಿನ ಅಂಗಡಿ",
     "ಅಂಗಡಿಯಲ್ಲಿ ಸೇಬು ಮತ್ತು ಮಾವಿನಹಣ್ಣುಗಳಿವೆ. "
     "ನಾನು ಒಂದು ಸೇಬನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತೇನೆ.",
     "The shop has apples and mangoes. "
     "I choose an apple.", "shop"),

    ("Healthy Habits", "ಒಳ್ಳೆಯ ಅಭ್ಯಾಸಗಳು",
     "ಊಟದ ಮೊದಲು ಕೈ ತೊಳೆಯುತ್ತೇನೆ. "
     "ಶುದ್ಧ ನೀರನ್ನು ಕುಡಿಯುತ್ತೇನೆ.",
     "I wash my hands before meals and drink clean water.",
     "handwashing"),

    ("My Friend", "ನನ್ನ ಸ್ನೇಹಿತ",
     "ನಾವು ಒಟ್ಟಿಗೆ ಕಲಿಯುತ್ತೇವೆ. "
     "ಒಬ್ಬರಿಗೊಬ್ಬರು ಸಹಾಯ ಮಾಡುತ್ತೇವೆ.",
     "We learn together and help each other.", "friends"),

    ("Reading Practice", "ಓದುವ ಅಭ್ಯಾಸ",
     "ಒಂದು ಚಿತ್ರವನ್ನು ನೋಡಿ. ಅದರ ಬಗ್ಗೆ ಎರಡು ವಾಕ್ಯ ಹೇಳಿ.",
     "Look at a picture and say two sentences about it.",
     ""),
]


# ==========================================
# COMMUNICATION
# ==========================================

COMMUNICATION = [
    ("Greetings", "ನಮಸ್ಕಾರ",
     "ನಮಸ್ಕಾರ. ಶುಭೋದಯ. ನೀವು ಹೇಗಿದ್ದೀರಿ?",
     "Hello. Good morning. How are you?", "greeting"),

    ("Introduction", "ಪರಿಚಯ",
     "ನನ್ನ ಹೆಸರು ____. ನನಗೆ ಕನ್ನಡ ಕಲಿಯಲು ಇಷ್ಟ.",
     "My name is ____. I like learning Kannada.", "student"),

    ("Thank You", "ಧನ್ಯವಾದಗಳು",
     "ನಿಮ್ಮ ಸಹಾಯಕ್ಕೆ ಧನ್ಯವಾದಗಳು.",
     "Thank you for your help.", ""),

    ("Asking for Help", "ಸಹಾಯ ಕೇಳುವುದು",
     "ದಯವಿಟ್ಟು ನನಗೆ ಸಹಾಯ ಮಾಡಿ. "
     "ಮತ್ತೊಮ್ಮೆ ತೋರಿಸಿ.",
     "Please help me. Please show me again.", "teacher"),

    ("Expressing Needs", "ಅಗತ್ಯಗಳನ್ನು ತಿಳಿಸುವುದು",
     "ನನಗೆ ನೀರು ಬೇಕು. ನನಗೆ ವಿಶ್ರಾಂತಿ ಬೇಕು.",
     "I need water. I need a break.", "water"),

    ("Expressing Feelings", "ಭಾವನೆಗಳನ್ನು ತಿಳಿಸುವುದು",
     "ನನಗೆ ಸಂತೋಷವಾಗಿದೆ. ನನಗೆ ಬೇಸರವಾಗಿದೆ.",
     "I feel happy. I feel sad.", "emotions"),

    ("Making Choices", "ಆಯ್ಕೆ ಮಾಡುವುದು",
     "ನನಗೆ ಸೇಬು ಬೇಕು. ನನಗೆ ಇದು ಇಷ್ಟ.",
     "I want an apple. I like this.", "apple"),

    ("Classroom Conversation", "ತರಗತಿಯ ಸಂಭಾಷಣೆ",
     "ದಯವಿಟ್ಟು ಪುಸ್ತಕ ಕೊಡಿ. ಧನ್ಯವಾದಗಳು.",
     "Please give me the book. Thank you.", "book"),

    ("Shopping Conversation", "ಅಂಗಡಿಯ ಸಂಭಾಷಣೆ",
     "ಇದರ ಬೆಲೆ ಎಷ್ಟು? ನನಗೆ ಒಂದು ಸೇಬು ಬೇಕು.",
     "How much does this cost? I want one apple.",
     "shop"),

    ("Communication Practice", "ಸಂವಹನ ಅಭ್ಯಾಸ",
     "ನಮಸ್ಕಾರ ಹೇಳಿ. ನಿಮ್ಮ ಅಗತ್ಯವನ್ನು ತಿಳಿಸಿ. "
     "ಧನ್ಯವಾದಗಳನ್ನು ಹೇಳಿ.",
     "Greet someone, express a need and say thank you.",
     ""),
]


# ==========================================
# MANAGEMENT COMMAND
# ==========================================

class Command(BaseCommand):

    help = "Create complete Kannada learning lessons"

    @transaction.atomic
    def handle(self, *args, **options):

        self.created = 0
        self.updated = 0
        self.missing_images = set()

        subject = Subject.objects.get(slug="kannada")

        chapters = [
            ("Foundation", "varnamala", "Varnamala"),
            ("Basic", "kagunita", "Kagunita"),
            ("Intermediate", "word-building", "Word Building"),
            ("Advanced", "sentence-building", "Sentence Building"),
            ("Higher", "reading", "Reading"),
            ("Expert", "communication", "Communication"),
        ]

        chapter_map = {}

        for index, (level_name, slug, title) in enumerate(
            chapters, 1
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
                    "description": f"Learn Kannada {title}.",
                    "icon": "ಅ",
                    "order": index,
                },
            )

            chapter_map[slug] = chapter

        # Alphabet lessons

        for index, item in enumerate(
            VOWELS + CONSONANTS, 1
        ):

            letter, word, meaning, image = item

            if word:
                kannada = (
                    f"ಇದು {letter} ಅಕ್ಷರ. "
                    f"{letter} — {word}. "
                    f"{letter} ಎಂದು ಹೇಳಿ. "
                    f"{word} ಎಂದು ಹೇಳಿ."
                )

                english = (
                    f"Learn the Kannada letter {letter}. "
                    f"{word} means {meaning}. "
                    "Listen and repeat."
                )

            elif letter == "ಅಃ":
                kannada = "ಇದು ವಿಸರ್ಗ. ಇದರ ಚಿಹ್ನೆ ಃ."
                english = "This is the visarga sign."

            else:
                kannada = (
                    f"ಇದು {letter} ಅಕ್ಷರ. "
                    "ಅಕ್ಷರವನ್ನು ನೋಡಿ. ಧ್ವನಿಯನ್ನು ಅಭ್ಯಾಸ ಮಾಡಿ."
                )
                english = (
                    f"Recognise the Kannada letter {letter}. "
                    "Practise its sound with your teacher."
                )

            self.add_lesson(
                chapter_map["varnamala"],
                f"letter-{index:02d}",
                f"{letter} — {word}" if word else letter,
                kannada,
                english,
                image,
                index,
            )

        # Kagunita lessons

        for index, base in enumerate(KAGUNITA_BASES, 1):

            forms = " ".join(
                base + sign for sign in VOWEL_SIGNS
            )

            self.add_lesson(
                chapter_map["kagunita"],
                f"kagunita-{index:02d}",
                f"{base} — ಕಾಗುಣಿತ",
                f"{base} ಅಕ್ಷರದ ಕಾಗುಣಿತ: {forms}. "
                "ನಿಧಾನವಾಗಿ ಓದಿ ಮತ್ತು ಅಭ್ಯಾಸ ಮಾಡಿ.",
                f"Practise the vowel combinations of {base}: "
                f"{forms}",
                "",
                index,
            )

        # Remaining chapters

        datasets = {
            "word-building": WORDS,
            "sentence-building": SENTENCES,
            "reading": READING,
            "communication": COMMUNICATION,
        }

        for chapter_slug, lessons in datasets.items():

            for index, item in enumerate(lessons, 1):

                title, kannada_title, kannada, english, image = item

                self.add_lesson(
                    chapter_map[chapter_slug],
                    f"lesson-{index:02d}",
                    f"{kannada_title} — {title}",
                    kannada,
                    english,
                    image,
                    index,
                )

        # Publish chapters containing lessons.

        for chapter in chapter_map.values():

            if chapter.lessons.filter(
                is_published=True
            ).exists():

                chapter.is_published = True
                chapter.save(update_fields=["is_published"])

        self.stdout.write(
            self.style.SUCCESS("\nKANNADA CURRICULUM REPORT")
        )

        self.stdout.write(f"Created: {self.created}")
        self.stdout.write(f"Updated: {self.updated}")

        self.stdout.write(
            f"Total Kannada lessons: "
            f"{Lesson.objects.filter(chapter__subject=subject).count()}"
        )

        self.stdout.write("\nMISSING PHOTOGRAPHS:")

        for name in sorted(self.missing_images):
            self.stdout.write(name + ".jpg")

        self.stdout.write(
            self.style.SUCCESS("\nKannada curriculum ready.")
        )


    def add_lesson(
        self,
        chapter,
        slug,
        title,
        kannada,
        english,
        image_name,
        order,
    ):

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
            },
        )

        lesson.title = title
        lesson.is_published = True

        image_path = ""

        if image_name:

            candidate = f"{IMAGE_ROOT}/{image_name}.jpg"

            if (FRONTEND / candidate).is_file():

                image_path = candidate
                lesson.thumbnail = candidate

            else:

                self.missing_images.add(image_name)

        lesson.save()

        content, _ = LessonContent.objects.get_or_create(
            lesson=lesson,
            content_type="text",
            order=1,
            defaults={"title": title},
        )

        content.title = title
        content.text_english = english
        content.text_kannada = kannada

        if image_path:

            content.image = image_path
            content.image_alt = title

        content.save()

        if created:
            self.created += 1
        else:
            self.updated += 1

        self.stdout.write(f"Ready: {title}")
