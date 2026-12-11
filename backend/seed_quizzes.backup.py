
import os
import re
import html
import random
import django

from pathlib import Path

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from django.db import transaction

from apps.curriculum.models import (
    Quiz,
    QuizQuestion,
)


SOURCE = Path(__file__).parent / "quiz_questions.md"

text = SOURCE.read_text(encoding="utf-8-sig")

text = html.unescape(text)
text = text.replace("\\.", ".")
text = text.replace("\\_", "_")
text = text.replace("\u00a0", " ")


# ==========================================
# QUIZ IMPORT FUNCTIONS
# ==========================================

def make_question(
    question,
    options,
    correct_index,
    passage="",
    image="",
    explanation=""
):

    if not 0 <= correct_index < len(options):
        raise ValueError("Invalid correct answer")

    return {
        "question": question,
        "options": options,
        "correct_index": correct_index,
        "passage": passage,
        "image": image,
        "explanation": explanation or (
            f"Correct answer: {options[correct_index]}"
        )
    }


def parse_mcqs(section):

    pattern = re.compile(
        r"^\s*(\d+)\.\s+(.+?)$",
        re.MULTILINE
    )

    matches = list(pattern.finditer(section))

    questions = []

    for i, match in enumerate(matches):

        end = (
            matches[i + 1].start()
            if i + 1 < len(matches)
            else len(section)
        )

        block = section[match.end():end]

        options = re.findall(
            r"^\s*[•*-]?\s*([A-D])\)\s*(.+)$",
            block,
            re.MULTILINE
        )

        if len(options) < 3:
            continue

        questions.append({
            "number": int(match.group(1)),
            "question": match.group(2).strip(),
            "options": [
                value.strip()
                for letter, value in options
            ]
        })

    return questions


def store_quiz(slug, title, icon, questions):

    quiz, created = Quiz.objects.get_or_create(
        slug=slug,
        defaults={
            "title": title,
            "icon": icon,
            "description":
                "Explore, practise and learn at your own pace.",
            "is_published": True,
        }
    )

    if not created and quiz.questions.exists():

        print(
            f"Preserved existing quiz: {title} "
            f"({quiz.questions.count()} questions)"
        )

        return

    for order, question in enumerate(
        questions,
        start=1
    ):

        QuizQuestion.objects.create(
            quiz=quiz,
            order=order,
            **question
        )

    quiz.is_published = True
    quiz.save(update_fields=["is_published"])

    print(
        f"Created: {title} - "
        f"{len(questions)} questions"
    )


# ==========================================
# IMPORT ORIGINAL 85 ACADEMIC QUESTIONS
# ==========================================

academic_text = text.split("Answer Key", 1)[0]

academic = parse_mcqs(academic_text)

if len(academic) != 85:

    raise ValueError(
        f"Expected 85 academic questions. "
        f"Found {len(academic)}."
    )


# Explicit answer keys

english_key = [
    "B", "C", "C", "B", "A",
    "B", "C", "B", "B", "C",
    "B", "C", "B", "A", "B",
    "C", "B", "A", "A", "B"
]

kannada_key = [
    "A", "B", "B", "B", "A",
    "C", "C", "A", "B", "A",
    "B", "C", "B", "A", "B",
    "A", "B", "B", "B", "B"
]

hindi_key = [
    "B", "B", "A", "B", "A",
    "C", "B", "B", "B", "C",
    "C", "C", "B", "C", "B",
    "B", "B", "B", "A", "B"
]

math_key = [
    "B", "B", "B", "C", "A",
    "C", "B", "B", "B", "C",
    "B", "B", "B", "B", "C",
    "B", "B", "B", "B", "B"
]

mixed_key = [
    "A", "B", "B", "A", "B"
]

answer_key = (
    english_key
    + kannada_key
    + hindi_key
    + math_key
    + mixed_key
)


# ==========================================
# CORRECT AMBIGUOUS SOURCE QUESTIONS
# ==========================================

# Question 2: Y can act as a vowel.

academic[1]["question"] = (
    "Which of these is one of the five "
    "standard English vowel letters?"
)

# Question 8: Y and W can both represent glides.

academic[7]["question"] = (
    "Which letter acts as a vowel "
    "in the English word 'my'?"
)

# Question 21: specify the counting convention.

academic[20]["question"] = (
    "How many Kannada letters are counted "
    "when using 13 vowels, 34 consonants "
    "and 2 Yogavahagalu?"
)

# Question 36: 25 consonants, not 25 groups.

academic[35]["question"] = (
    "How many structured consonants "
    "(Vargiya Vyanjanagalu) are there?"
)

# Question 39: replace Kannada zero with Anusvara.

academic[38]["question"] = (
    "What is the symbol 'ಂ' known as in Kannada?"
)

# Question 49: specify the four taught combinations.

academic[48]["question"] = (
    "How many joint consonants are in "
    "this list: क्ष, त्र, ज्ञ, श्र?"
)

# Question 61: remove ambiguity involving zero.

academic[60]["question"] = (
    "Which positive integer is neither "
    "prime nor composite?"
)

# Question 60 is numbered 59 twice in the source.
# Position-based importing fixes the numbering.


academic_questions = []

for item, key in zip(academic, answer_key):

    academic_questions.append(
        make_question(
            item["question"],
            item["options"],
            ord(key) - ord("A")
        )
    )


# ==========================================
# IMPORT ROAD SAFETY QUESTIONS
# ==========================================

traffic_text = text.split(
    "Traffic Rules Quiz for Kids",
    1
)[1].split(
    "Key Answers",
    1
)[0]

traffic = parse_mcqs(traffic_text)

if len(traffic) != 30:

    raise ValueError(
        f"Expected 30 traffic questions. "
        f"Found {len(traffic)}."
    )

traffic_key = [
    "B", "A", "C", "C", "B",
    "B", "A", "B", "B", "A",
    "B", "A", "B", "A", "B",
    "B", "B", "B", "A", "A",
    "B", "B", "C", "A", "B",
    "B", "A", "B", "B", "A"
]

traffic[6]["options"][0] = (
    "Stop, look both ways, listen, "
    "and cross only when safe"
)

traffic[1]["options"][0] = (
    "Stop if you can do so safely"
)

traffic[2]["options"][2] = (
    "Go only when the way is clear and safe"
)

traffic[21]["options"][1] = (
    "In a safe, permitted cycling area "
    "with adult supervision"
)

traffic[28]["options"][1] = (
    "A trusted adult can help you check "
    "traffic and cross safely"
)

traffic_questions = [

    make_question(
        item["question"],
        item["options"],
        ord(key) - ord("A")
    )

    for item, key in zip(
        traffic,
        traffic_key
    )

]


# ==========================================
# READING COMPREHENSION
# ==========================================

# Original short passages based on the topics
# in the supplied rhyme section.

READING = [

    (
        "A little cat rests on a rug. "
        "She purrs before going to sleep.",
        [
            ("Where is the cat?", "On a rug", "On a roof", "In a tree"),
            ("What sound does the cat make?", "Purring", "Barking", "Mooing"),
        ]
    ),

    (
        "A bright star shines in the night sky. "
        "It looks like a sparkling diamond.",
        [
            ("What does the star look like?", "A diamond", "A leaf", "A shoe"),
            ("When does the star shine in this story?", "At night", "At lunchtime", "At breakfast"),
        ]
    ),

    (
        "Timmy plays with a red ball. "
        "It bounces against a wall and rolls into the grass.",
        [
            ("What colour is the ball?", "Red", "Blue", "Green"),
            ("Where does the ball roll?", "Into the grass", "Into a cupboard", "Into a bag"),
        ]
    ),

    (
        "A busy bee flies around an apple tree. "
        "It collects nectar from flowers.",
        [
            ("Which tree is nearby?", "Apple tree", "Coconut tree", "Banana plant"),
            ("What does the bee collect?", "Nectar", "Stones", "Paper"),
        ]
    ),

    (
        "Johnny waits for the rain to stop. "
        "He wants to play in the park.",
        [
            ("Who wants to play?", "Johnny", "Timmy", "Benny"),
            ("Where does he want to play?", "The park", "The kitchen", "The library"),
        ]
    ),

    (
        "A green frog sits on a log. "
        "It jumps into a clear lake.",
        [
            ("What colour is the frog?", "Green", "Purple", "Pink"),
            ("Where does it jump?", "Into a lake", "Into a box", "Onto a roof"),
        ]
    ),

    (
        "Five apples hang on a tree. "
        "One apple falls, leaving four.",
        [
            ("How many apples were there at first?", "Five", "Two", "Seven"),
            ("How many apples remain?", "Four", "Three", "Six"),
        ]
    ),

    (
        "Benny is a rabbit who loves hopping. "
        "He eats orange carrots.",
        [
            ("What does Benny like doing?", "Hopping", "Flying", "Reading"),
            ("What colour are the carrots?", "Orange", "Blue", "Black"),
        ]
    ),

    (
        "A paper boat floats along a stream. "
        "Birds sing nearby.",
        [
            ("What is the boat made from?", "Paper", "Stone", "Glass"),
            ("What are the birds doing?", "Singing", "Swimming", "Sleeping"),
        ]
    ),

    (
        "A monkey lives in a zoo. "
        "It climbs and eats bananas.",
        [
            ("Where does the monkey live?", "A zoo", "A classroom", "A shop"),
            ("What does it eat?", "Bananas", "Pencils", "Books"),
        ]
    ),

    (
        "A clock makes a ticking sound. "
        "It helps us know when to sleep and play.",
        [
            ("What sound does the clock make?", "Tick-tock", "Meow", "Moo"),
            ("What does the clock tell us?", "Time", "Weight", "Colour"),
        ]
    ),

    (
        "A fish swims in the sea. "
        "Coral grows beneath the waves.",
        [
            ("Where does the fish swim?", "The sea", "A road", "A tree"),
            ("What grows beneath the waves?", "Coral", "Grass", "Wheat"),
        ]
    ),

    (
        "A cow stands in a grassy field. "
        "Its milk can be used to make butter.",
        [
            ("What sound does a cow make?", "Moo", "Meow", "Buzz"),
            ("What can be made from milk?", "Butter", "Paper", "Plastic"),
        ]
    ),

    (
        "A kite flies high above the birds. "
        "A string holds the kite.",
        [
            ("Where is the kite compared with the birds?", "Higher", "Lower", "Underground"),
            ("What holds the kite?", "A string", "A spoon", "A book"),
        ]
    ),

    (
        "A red truck travels down a hill. "
        "It carries toys for children.",
        [
            ("What colour is the truck?", "Red", "Green", "Yellow"),
            ("What is the truck carrying?", "Toys", "Trees", "Clouds"),
        ]
    ),

]

reading_questions = []

rng = random.Random(42)

for passage, questions in READING:

    for question, correct, wrong1, wrong2 in questions:

        options = [
            correct,
            wrong1,
            wrong2
        ]

        rng.shuffle(options)

        reading_questions.append(
            make_question(
                question,
                options,
                options.index(correct),
                passage=passage
            )
        )


# ==========================================
# 55 EXTRA REAL-WORLD QUESTIONS
# ==========================================

EXTRA = {

    "colours-shapes": (

        "Colours and Shapes", "🎨",

        [
            ("What colour is fresh grass?", "Green", "Red", "Blue"),
            ("What colour is a ripe banana?", "Yellow", "Purple", "Black"),
            ("What colour is a clear daytime sky?", "Blue", "Brown", "Pink"),
            ("Which shape has three sides?", "Triangle", "Circle", "Square"),
            ("Which shape has four equal sides and four right angles?", "Square", "Circle", "Oval"),
            ("Which shape is a typical wheel?", "Circle", "Triangle", "Rectangle"),
            ("What colour is milk?", "White", "Green", "Purple"),
            ("What colour is charcoal usually?", "Black", "Pink", "Yellow"),
            ("Which shape resembles a typical door?", "Rectangle", "Circle", "Triangle"),
            ("What colour do red and yellow paint usually make?", "Orange", "Blue", "Green"),
        ]

    ),

    "animals-birds": (

        "Animals and Birds", "🐘",

        [
            ("Which animal has a long trunk?", "Elephant", "Cat", "Dog"),
            ("Which animal says meow?", "Cat", "Cow", "Horse"),
            ("Which animal barks?", "Dog", "Lion", "Rabbit"),
            ("Which animal has a very long neck?", "Giraffe", "Cat", "Goat"),
            ("Which animal has black stripes on orange fur?", "Tiger", "Elephant", "Cow"),
            ("Which animal hops and has long ears?", "Rabbit", "Fish", "Horse"),
            ("Which bird is India's national bird?", "Peacock", "Crow", "Pigeon"),
            ("Which animal lives in water and has fins?", "Fish", "Dog", "Cow"),
            ("Which animal commonly gives us milk?", "Cow", "Lion", "Tiger"),
            ("Which animal is known for its mane?", "Male lion", "Rabbit", "Elephant"),
        ]

    ),

    "fruits-vegetables": (

        "Fruits and Vegetables", "🍎",

        [
            ("Which fruit is usually long and curved?", "Banana", "Apple", "Orange"),
            ("Which fruit has a rough spiky outer skin?", "Pineapple", "Grape", "Banana"),
            ("Which fruit grows in bunches of small berries?", "Grapes", "Mango", "Papaya"),
            ("Which fruit is commonly green outside and red inside?", "Watermelon", "Banana", "Orange"),
            ("Which vegetable is commonly orange?", "Carrot", "Cabbage", "Spinach"),
            ("Which vegetable is commonly used to make fries?", "Potato", "Peas", "Cucumber"),
            ("Which vegetable has layers and may make your eyes water?", "Onion", "Carrot", "Potato"),
            ("Which leafy vegetable is usually green?", "Spinach", "Potato", "Onion"),
            ("What should we do before eating fresh fruit?", "Wash it", "Drop it", "Hide it"),
            ("Which of these is a fruit?", "Mango", "Pencil", "Chair"),
        ]

    ),

    "personal-hygiene": (

        "Personal Hygiene", "🪥",

        [
            ("What should you use to clean your teeth?", "Toothbrush", "Comb", "Spoon"),
            ("What should you use to wash your hands?", "Soap and water", "Paint", "Glue"),
            ("When should you wash your hands?", "Before eating", "Never", "Only on holidays"),
            ("Where should rubbish go?", "Dustbin", "Floor", "Bed"),
            ("What should you use to comb your hair?", "Comb", "Plate", "Cup"),
            ("What should you use to dry your hands?", "Clean towel", "Dirty shoe", "Pencil"),
            ("What should you do after using the toilet?", "Wash your hands", "Touch food", "Ignore hygiene"),
            ("Where should dirty clothes go?", "Laundry basket", "Dining table", "School desk"),
            ("What should you use when sneezing?", "Tissue or elbow", "Someone's hand", "A book"),
            ("What should you wear after bathing?", "Clean clothes", "Wet dirty clothes", "Muddy shoes"),
        ]

    ),

    "daily-living": (

        "Daily Living Skills", "🏠",

        [
            ("What helps you know the time?", "Clock", "Spoon", "Plate"),
            ("Where should school books be kept for travel?", "School bag", "Sink", "Dustbin"),
            ("What do we use to drink water?", "Cup", "Pencil", "Comb"),
            ("What should you do if you need help?", "Ask a trusted person", "Hide", "Stay confused"),
            ("What helps us remember daily activities?", "Daily schedule", "Broken toy", "Empty box"),
        ]

    ),

    "emotional-social": (

        "Emotional and Social Skills", "😊",

        [
            ("What can you say when someone helps you?", "Thank you", "Go away", "Nothing ever"),
            ("What can you do when you feel worried?", "Talk to a trusted person", "Hide every feeling", "Shout at others"),
            ("What should you do when a friend is speaking?", "Listen", "Interrupt", "Ignore them"),
            ("What can you say if you need a break?", "I need a break", "I must never rest", "Nothing"),
            ("What should you do before borrowing something?", "Ask permission", "Take it secretly", "Hide it"),
        ]

    ),

    "computer-basics": (

        "Computer Basics", "💻",

        [
            ("Which device helps you type letters?", "Keyboard", "Monitor", "Speaker"),
            ("Which device helps you move the pointer?", "Mouse", "Printer", "Speaker"),
            ("Which device displays pictures and text?", "Monitor", "Keyboard", "Microphone"),
            ("What should you do with your password?", "Keep it private", "Post it online", "Tell everyone"),
            ("What should you do if an unfamiliar online message worries you?", "Ask a trusted adult", "Share private details", "Open every link"),
        ]

    ),

}


# ==========================================
# SAVE ALL QUIZZES
# ==========================================

with transaction.atomic():

    store_quiz(
        "english-alphabet",
        "English Alphabet",
        "🔤",
        academic_questions[0:20]
    )

    store_quiz(
        "kannada-varnamala",
        "Kannada Varnamala",
        "ಅ",
        academic_questions[20:40]
    )

    store_quiz(
        "hindi-varnamala",
        "Hindi Varnamala",
        "अ",
        academic_questions[40:60]
    )

    store_quiz(
        "mathematics-numbers",
        "Mathematics and Numbers",
        "🔢",
        academic_questions[60:80]
    )

    store_quiz(
        "mixed-learning",
        "Mixed Learning",
        "🧠",
        academic_questions[80:85]
    )

    store_quiz(
        "road-safety",
        "Traffic Rules and Road Safety",
        "🚦",
        traffic_questions
    )

    store_quiz(
        "reading-comprehension",
        "Rhymes and Reading Comprehension",
        "📖",
        reading_questions
    )

    for slug, (title, icon, items) in EXTRA.items():

        questions = []

        for question, correct, wrong1, wrong2 in items:

            options = [
                correct,
                wrong1,
                wrong2
            ]

            rng.shuffle(options)

            questions.append(
                make_question(
                    question,
                    options,
                    options.index(correct)
                )
            )

        store_quiz(
            slug,
            title,
            icon,
            questions
        )


print("\nQUIZ DATABASE READY")

print("Total quizzes:", Quiz.objects.count())

print(
    "Total questions:",
    QuizQuestion.objects.count()
)
