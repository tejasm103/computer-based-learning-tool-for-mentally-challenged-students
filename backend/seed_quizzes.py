
import os
import random
import django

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


# ==========================================
# CONFIGURATION
# ==========================================

rng = random.Random(42)

QUIZ_BANK = {}


# ==========================================
# QUESTION ENGINE
# ==========================================

def make_question(
    question,
    correct,
    wrong_answers,
    passage="",
    image=""
):

    options = [correct] + list(wrong_answers)

    if len(options) != len(set(options)):
        raise ValueError(
            f"Duplicate options: {question}"
        )

    rng.shuffle(options)

    return {
        "question": question,
        "options": options,
        "correct_index": options.index(correct),
        "passage": passage,
        "image": image,
        "explanation": f"Correct answer: {correct}"
    }


def add_quiz(slug, title, icon, data):

    questions = []

    for line in data.strip().splitlines():

        if not line.strip():
            continue

        parts = [
            item.strip()
            for item in line.split("|")
        ]

        if len(parts) < 4:
            raise ValueError(
                f"Invalid question: {line}"
            )

        question = parts[0]
        correct = parts[1]
        wrong_answers = parts[2:]

        questions.append(
            make_question(
                question,
                correct,
                wrong_answers
            )
        )

    QUIZ_BANK[slug] = {
        "title": title,
        "icon": icon,
        "questions": questions
    }


# ==========================================
# 1. ENGLISH ALPHABET
# 20 QUESTIONS
# ==========================================

add_quiz(
    "english-alphabet",
    "English Alphabet",
    "🔤",
    """
How many letters are there in the English alphabet?|26|24|28|21
Which is a standard English vowel?|E|B|G|T
How many consonant letters are there in English?|21|5|19|26
What is the tenth English letter?|J|I|K|L
Which letter comes between G and I?|H|F|J|K
Which letter comes before W?|V|X|U|T
Which letter comes last in the English alphabet?|Z|A|M|Y
Which letter acts as a vowel in the word my?|Y|M|X|W
What is the fifth consonant letter in alphabetical order?|G|F|H|J
Which is the last standard vowel alphabetically?|U|O|I|E
What is the position of P in the alphabet?|16|15|17|14
Which letter is in position 25?|Y|X|Z|W
How many letters are between M and Q?|3|2|4|5
Which pair contains two vowels?|A and E|B and C|X and Z|M and N
What is the twentieth English letter?|T|S|U|V
Which letter follows Q?|R|P|S|T
How many letters are in the word ALPHABET?|8|7|9|6
Complete A, E, __, O, U.|I|Y|H|J
What is the third letter from the end?|X|Y|Z|W
Which letter comes immediately before N?|M|L|O|K
"""
)


# ==========================================
# 2. KANNADA VARNAMALA
# 20 QUESTIONS
# ==========================================

add_quiz(
    "kannada-varnamala",
    "Kannada Varnamala",
    "ಅ",
    """
How many letters are counted using 13 vowels, 34 consonants and 2 Yogavahagalu?|49|52|46|50
What are Kannada vowels called?|Swaragalu|Vyanjanagalu|Sandhi|Nama
Which is a Kannada vowel?|ಅ|ಕ|ಗ|ಮ
What are Kannada consonants called?|Vyanjanagalu|Swaragalu|Sandhi|Nama
Which is a Kannada consonant?|ಕ|ಅ|ಆ|ಇ
What are ಅಂ and ಅಃ called?|Yogavahagalu|Vyanjanagalu|Dirgha Swara|Sandhi
Which is the first Kannada letter?|ಅ|ಆ|ಕ|ಇ
What type of vowel is ಅ?|Hrasva Swara|Dirgha Swara|Vyanjana|Mahaprana
What type of vowel is ಆ?|Dirgha Swara|Hrasva Swara|Vyanjana|Yogavaha
Which letter comes after ಅ?|ಆ|ಇ|ಉ|ಊ
Which letter comes after ಇ?|ಈ|ಅ|ಆ|ಎ
Which is the first Kannada consonant?|ಕ|ಖ|ಗ|ಚ
What are aspirated consonants such as ಖ and ಘ called?|Mahapranagalu|Alpapranagalu|Swaragalu|Yogavahagalu
What are unaspirated consonants such as ಕ and ಗ called?|Alpapranagalu|Mahapranagalu|Swaragalu|Yogavahagalu
Which is a nasal consonant?|ಙ|ಕ|ತ|ಪ
How many structured consonants are there in the five Kannada consonant groups?|25|9|13|34
How many consonants are in the group ಕ ಖ ಗ ಘ ಙ?|5|4|6|7
Which Kannada letter comes after ಕ?|ಖ|ಚ|ಮ|ತ
What is the Kannada symbol ಂ called?|Anusvara|Visarga|Halanta|Matra
What is the Kannada symbol ಃ called?|Visarga|Anusvara|Halanta|Matra
"""
)


# ==========================================
# 3. HINDI VARNAMALA
# 20 QUESTIONS
# ==========================================

add_quiz(
    "hindi-varnamala",
    "Hindi Varnamala",
    "अ",
    """
Which script is used for Hindi?|Devanagari|Roman|Kannada|Gurmukhi
What are Hindi vowels called?|Swar|Vyanjan|Matra|Sandhi
Which is a Hindi vowel?|अ|क|ग|म
What are Hindi consonants called?|Vyanjan|Swar|Matra|Anusvar
Which is a Hindi consonant?|क|अ|आ|इ
Which is the first Hindi letter?|अ|आ|क|इ
What type of vowel is ऊ?|Deergha Swar|Hrasva Swar|Vyanjan|Joint consonant
Which is a joint consonant?|क्ष|क|म|ल
How many combinations are listed here: क्ष, त्र, ज्ञ, श्र?|4|3|5|2
Which Hindi letter comes after अ?|आ|इ|उ|ए
Which is the first Hindi consonant?|क|ख|अ|च
What is the dot below ड़ called?|Nuqta|Anusvar|Visarg|Chandrabindu
What is a vowel sign attached to a consonant called?|Matra|Vyanjan|Halant|Varn
Which vowel has no separate matra?|अ|आ|इ|ई
What is the symbol ँ called?|Chandrabindu|Anusvar|Visarg|Halant
What are श, ष, स and ह called?|Ushma Vyanjan|Antastha Vyanjan|Sparsh Vyanjan|Swar
What are य, र, ल and व called?|Antastha Vyanjan|Ushma Vyanjan|Sparsh Vyanjan|Swar
How many groups of Sparsh Vyanjan are commonly taught?|5|4|6|7
Which letter follows ट?|ठ|ड|ढ|ण
Which is the last basic Hindi consonant before joint consonants in the usual teaching order?|ह|स|क|म
"""
)


# ==========================================
# 4. MATHEMATICS AND NUMBERS
# 20 QUESTIONS
# ==========================================

add_quiz(
    "mathematics-numbers",
    "Mathematics and Numbers",
    "🔢",
    """
Which positive integer is neither prime nor composite?|1|2|3|4
What is the smallest prime number?|2|1|3|0
How many decimal digits are there?|10|9|11|8
What is the Roman numeral for 50?|L|C|D|M
What is the Roman numeral for 100?|C|L|X|M
What is a five-sided polygon called?|Pentagon|Square|Hexagon|Octagon
What is 2 to the power of 3?|8|6|9|4
Which is an even prime number?|2|4|6|8
What is the square root of 144?|12|11|14|16
Complete the sequence 0, 1, 1, 2, 3, 5, 8, __.|13|11|12|15
What is 15 multiplied by 4?|60|50|55|65
What is Pi rounded to two decimal places?|3.14|3.12|3.16|3.20
How many degrees are in a right angle?|90°|45°|180°|360°
What is the smallest positive two-digit number?|10|11|99|9
What is any number multiplied by zero?|0|1|The original number|Infinity
How many years are in a millennium?|1000|100|10|500
What is the additive identity?|0|1|-1|2
What is the multiplicative identity?|1|0|-1|2
What are real numbers that cannot be expressed as a ratio of integers called?|Irrational numbers|Rational numbers|Integers|Natural numbers
What is the sum of the interior angles of a plane triangle?|180°|90°|270°|360°
"""
)


# ==========================================
# 5. MIXED LEARNING
# 5 QUESTIONS
# ==========================================

add_quiz(
    "mixed-learning",
    "Mixed Language and Numbers",
    "🧠",
    """
Which language uses the Roman alphabet in its standard writing system?|English|Kannada|Hindi
What is 5 multiplied by 11?|55|45|50|65
Which language uses the Kannada script?|Kannada|English|Hindi
Which Kannada numeral represents zero?|೦|೧|೨|೩
What do A, अ and ಅ have in common?|They are first letters of their respective alphabets|They are numbers|They are punctuation marks
"""
)


# ==========================================
# 6. TRAFFIC RULES AND ROAD SAFETY
# 30 QUESTIONS
# ==========================================

add_quiz(
    "road-safety",
    "Traffic Rules and Road Safety",
    "🚦",
    """
What does a red traffic light mean?|Stop|Go|Walk fast
What does a yellow traffic light mean to drivers?|Stop if it is safe to do so|Drive faster|Ignore the signal
What does a green traffic light mean to drivers?|Proceed only when the way is clear and safe|Stop forever|Ignore other road users
What shape is a standard stop sign?|Octagon|Circle|Triangle
What does a pedestrian crossing sign indicate?|Pedestrian crossing|Playground|Restaurant
Where should pedestrians cross a busy street?|Designated pedestrian crossing|Anywhere|Between parked vehicles
What should you do before crossing a road?|Stop, look both ways, listen and cross only when safe|Run without looking|Look at a phone
What are the white pedestrian crossing stripes called?|Zebra crossing|Tiger crossing|Lion crossing
What should you do when the pedestrian signal is red?|Wait safely|Cross quickly|Ignore it
What does a green pedestrian signal mean?|Cross after checking that traffic has stopped or the way is safe|Run backwards|Ignore vehicles
Where should pedestrians walk when a footpath is available?|Footpath|Middle of road|Traffic lane
What should you do if a road has no safe walking space?|Ask a trusted adult to help find a safe route|Walk in the middle of traffic|Ignore the danger
Is a busy road a safe place to play?|No|Yes|Always
Why should you avoid crossing behind a large vehicle?|Drivers may not see you|It makes noise|It is boring
What clothing helps drivers see pedestrians in low light?|Bright or reflective clothing|Dark clothing only|Invisible clothing
What should passengers wear in a car?|Seatbelt|Crown|Scarf only
Where should young children travel in a car?|Back seat with an appropriate child restraint|Car boot|On the dashboard
Should passengers put their heads outside moving car windows?|No|Yes|Always
Which side is generally safer when leaving a parked car?|The footpath side when safe|The moving traffic side|The roof
Why should rubbish not be thrown from vehicles?|It pollutes and creates hazards|It makes music|It cleans the road
What protects your head during cycling?|Properly fitted helmet|Crown|Ordinary cap
Where should beginners practise cycling?|Safe permitted area with adult supervision|Busy highway|Building roof
What helps others see a bicycle in low light?|Lights and reflectors|Stickers only|Bell only
How many people should use a bicycle seat designed for one?|One|Two|Three
What should a cyclist do near driveways?|Slow down and check for vehicles|Close their eyes|Ignore traffic
Who helps direct road traffic?|Traffic police officer|Doctor|Teacher
What warning sound does an ambulance commonly use?|Siren|Music|Doorbell
What should drivers do when an emergency vehicle needs to pass?|Give way safely|Block the road|Race the vehicle
Why should young children cross roads with a trusted adult?|To receive help crossing safely|To play on the road|To run faster
What is an important road safety rule?|Stay alert and careful|Ignore signs|Run everywhere
"""
)


# ==========================================
# 7. READING COMPREHENSION
# 30 QUESTIONS
# ==========================================

READING = [

    (
        "A little cat rests on a rug. "
        "She purrs before going to sleep.",
        [
            ("Where is the cat?", "On a rug",
             "On a roof", "In a tree"),

            ("What sound does the cat make?", "Purring",
             "Barking", "Mooing")
        ]
    ),

    (
        "A bright star shines in the night sky. "
        "It looks like a sparkling diamond.",
        [
            ("What does the star look like?", "A diamond",
             "A leaf", "A shoe"),

            ("When does the star shine in this story?",
             "At night", "At lunchtime", "At breakfast")
        ]
    ),

    (
        "Timmy plays with a red ball. "
        "It bounces against a wall and rolls into the grass.",
        [
            ("What colour is the ball?", "Red",
             "Blue", "Green"),

            ("Where does the ball roll?", "Into the grass",
             "Into a cupboard", "Into a bag")
        ]
    ),

    (
        "A busy bee flies around an apple tree. "
        "It collects nectar from flowers.",
        [
            ("Which tree is nearby?", "Apple tree",
             "Coconut tree", "Banana plant"),

            ("What does the bee collect?", "Nectar",
             "Stones", "Paper")
        ]
    ),

    (
        "Johnny waits for the rain to stop. "
        "He wants to play in the park.",
        [
            ("Who wants to play?", "Johnny",
             "Timmy", "Benny"),

            ("Where does he want to play?", "The park",
             "The kitchen", "The library")
        ]
    ),

    (
        "A green frog sits on a log. "
        "It jumps into a clear lake.",
        [
            ("What colour is the frog?", "Green",
             "Purple", "Pink"),

            ("Where does it jump?", "Into a lake",
             "Into a box", "Onto a roof")
        ]
    ),

    (
        "Five apples hang on a tree. "
        "One apple falls, leaving four.",
        [
            ("How many apples were there at first?", "Five",
             "Two", "Seven"),

            ("How many apples remain?", "Four",
             "Three", "Six")
        ]
    ),

    (
        "Benny is a rabbit who loves hopping. "
        "He eats orange carrots.",
        [
            ("What does Benny like doing?", "Hopping",
             "Flying", "Reading"),

            ("What colour are the carrots?", "Orange",
             "Blue", "Black")
        ]
    ),

    (
        "A paper boat floats along a stream. "
        "Birds sing nearby.",
        [
            ("What is the boat made from?", "Paper",
             "Stone", "Glass"),

            ("What are the birds doing?", "Singing",
             "Swimming", "Sleeping")
        ]
    ),

    (
        "A monkey lives in a zoo. "
        "It climbs and eats bananas.",
        [
            ("Where does the monkey live?", "A zoo",
             "A classroom", "A shop"),

            ("What does it eat?", "Bananas",
             "Pencils", "Books")
        ]
    ),

    (
        "A clock makes a ticking sound. "
        "It helps us know when to sleep and play.",
        [
            ("What sound does the clock make?", "Tick-tock",
             "Meow", "Moo"),

            ("What does the clock tell us?", "Time",
             "Weight", "Colour")
        ]
    ),

    (
        "A fish swims in the sea. "
        "Coral grows beneath the waves.",
        [
            ("Where does the fish swim?", "The sea",
             "A road", "A tree"),

            ("What grows beneath the waves?", "Coral",
             "Grass", "Wheat")
        ]
    ),

    (
        "A cow stands in a grassy field and makes a mooing sound. "
        "Its milk can be used to make butter.",
        [
            ("What sound does the cow make?", "Moo",
             "Meow", "Buzz"),

            ("What can be made from milk?", "Butter",
             "Paper", "Plastic")
        ]
    ),

    (
        "A kite flies high in the sky. "
        "A string holds the kite.",
        [
            ("Where is the kite?", "In the sky",
             "Underground", "Inside a cupboard"),

            ("What holds the kite?", "A string",
             "A spoon", "A book")
        ]
    ),

    (
        "A red truck travels down a hill. "
        "It carries toys for children.",
        [
            ("What colour is the truck?", "Red",
             "Green", "Yellow"),

            ("What is the truck carrying?", "Toys",
             "Trees", "Clouds")
        ]
    ),

]


reading_questions = []

for passage, questions in READING:

    for question, correct, wrong1, wrong2 in questions:

        reading_questions.append(

            make_question(
                question,
                correct,
                [wrong1, wrong2],
                passage=passage
            )

        )


QUIZ_BANK["reading-comprehension"] = {

    "title": "Rhymes and Reading Comprehension",

    "icon": "📖",

    "questions": reading_questions

}


# ==========================================
# 8. COLOURS AND SHAPES
# 10 QUESTIONS
# ==========================================

add_quiz(
    "colours-shapes",
    "Colours and Shapes",
    "🎨",
    """
What colour is fresh grass?|Green|Red|Blue
What colour is a typical ripe banana?|Yellow|Purple|Black
What colour is a clear daytime sky?|Blue|Brown|Pink
Which shape has three sides?|Triangle|Circle|Square
Which shape has four equal sides and four right angles?|Square|Circle|Oval
Which shape resembles a typical wheel?|Circle|Triangle|Rectangle
What colour is milk usually?|White|Green|Purple
What colour is charcoal usually?|Black|Pink|Yellow
Which shape resembles a typical door?|Rectangle|Circle|Triangle
What colour do red and yellow paint usually make?|Orange|Blue|Green
"""
)


# ==========================================
# 9. ANIMALS AND BIRDS
# 10 QUESTIONS
# ==========================================

add_quiz(
    "animals-birds",
    "Animals and Birds",
    "🐘",
    """
Which animal has a long trunk?|Elephant|Cat|Dog
Which animal says meow?|Cat|Cow|Horse
Which animal commonly barks?|Dog|Lion|Rabbit
Which animal has a very long neck?|Giraffe|Cat|Goat
Which animal has black stripes on orange fur?|Tiger|Elephant|Cow
Which animal hops and has long ears?|Rabbit|Fish|Horse
Which is India's national bird?|Indian peacock|Crow|Pigeon
Which animal lives in water and has fins?|Fish|Dog|Cow
Which animal commonly provides milk for people?|Cow|Lion|Tiger
Which animal is known for its mane?|Male lion|Rabbit|Elephant
"""
)


# ==========================================
# 10. FRUITS AND VEGETABLES
# 10 QUESTIONS
# ==========================================

add_quiz(
    "fruits-vegetables",
    "Fruits and Vegetables",
    "🍎",
    """
Which fruit is usually long and curved?|Banana|Apple|Orange
Which fruit has a rough spiky outer skin?|Pineapple|Grape|Banana
Which fruit grows in bunches of small berries?|Grapes|Mango|Papaya
Which fruit is commonly green outside and red inside?|Watermelon|Banana|Orange
Which vegetable is commonly orange?|Carrot|Cabbage|Spinach
Which vegetable is commonly used to make fries?|Potato|Peas|Cucumber
Which vegetable has layers and may make your eyes water?|Onion|Carrot|Potato
Which leafy vegetable is usually green?|Spinach|Potato|Onion
What should we do before eating fresh fruit?|Wash it|Drop it|Hide it
Which of these is a fruit?|Mango|Pencil|Chair
"""
)


# ==========================================
# 11. PERSONAL HYGIENE
# 10 QUESTIONS
# ==========================================

add_quiz(
    "personal-hygiene",
    "Personal Hygiene",
    "🪥",
    """
What should you use to clean your teeth?|Toothbrush|Comb|Spoon
What should you use to wash your hands?|Soap and water|Paint|Glue
When should you wash your hands?|Before eating|Never|Only on holidays
Where should rubbish go?|Dustbin|Floor|Bed
What should you use to comb your hair?|Comb|Plate|Cup
What should you use to dry your hands?|Clean towel|Dirty shoe|Pencil
What should you do after using the toilet?|Wash your hands|Touch food immediately|Ignore hygiene
Where should dirty clothes go?|Laundry basket|Dining table|School desk
What should you use when sneezing?|Tissue or elbow|Someone else's hand|A book
What should you wear after bathing?|Clean clothes|Dirty clothes|Muddy shoes
"""
)


# ==========================================
# 12. DAILY LIVING SKILLS
# 5 QUESTIONS
# ==========================================

add_quiz(
    "daily-living",
    "Daily Living Skills",
    "🏠",
    """
What helps you know the time?|Clock|Spoon|Plate
Where should school books be kept for travel?|School bag|Sink|Dustbin
What do we use to drink water?|Cup|Pencil|Comb
What should you do if you need help?|Ask a trusted person|Hide|Stay confused
What helps us remember daily activities?|Daily schedule|Broken toy|Empty box
"""
)


# ==========================================
# 13. EMOTIONAL AND SOCIAL SKILLS
# 5 QUESTIONS
# ==========================================

add_quiz(
    "emotional-social",
    "Emotional and Social Skills",
    "😊",
    """
What can you say when someone helps you?|Thank you|Go away|Stop helping everyone
What can you do when you feel worried?|Talk to a trusted person|Hide every feeling|Shout at others
What can you do when a friend is speaking?|Listen in a comfortable way|Interrupt repeatedly|Mock them
What can you say if you need a break?|I need a break|I must never rest|Breaks are not allowed
What should you do before borrowing something?|Ask permission|Take it secretly|Hide it
"""
)


# ==========================================
# 14. COMPUTER BASICS
# 5 QUESTIONS
# ==========================================

add_quiz(
    "computer-basics",
    "Computer Basics",
    "💻",
    """
Which device helps you type letters?|Keyboard|Monitor|Speaker
Which device helps you move the pointer?|Mouse|Printer|Speaker
Which device displays pictures and text?|Monitor|Keyboard|Microphone
What should you do with your password?|Keep it private|Post it online|Tell everyone
What should you do if an unfamiliar online message worries you?|Ask a trusted adult|Share private details|Open every link
"""
)


# ==========================================
# VALIDATE COMPLETE QUESTION BANK
# ==========================================

EXPECTED_COUNTS = {

    "english-alphabet": 20,

    "kannada-varnamala": 20,

    "hindi-varnamala": 20,

    "mathematics-numbers": 20,

    "mixed-learning": 5,

    "road-safety": 30,

    "reading-comprehension": 30,

    "colours-shapes": 10,

    "animals-birds": 10,

    "fruits-vegetables": 10,

    "personal-hygiene": 10,

    "daily-living": 5,

    "emotional-social": 5,

    "computer-basics": 5,

}


def validate_question_bank():

    if set(QUIZ_BANK) != set(EXPECTED_COUNTS):

        raise ValueError(
            "Quiz categories do not match."
        )

    total_questions = 0

    for slug, data in QUIZ_BANK.items():

        questions = data["questions"]

        expected = EXPECTED_COUNTS[slug]

        actual = len(questions)

        if actual != expected:

            raise ValueError(
                f"{slug}: Expected {expected}, "
                f"found {actual}"
            )

        seen = set()

        for question in questions:

            options = question["options"]

            correct_index = question["correct_index"]

            if not question["question"].strip():

                raise ValueError(
                    "Empty question detected."
                )

            if len(options) < 3:

                raise ValueError(
                    "At least three options required."
                )

            if len(options) != len(set(options)):

                raise ValueError(
                    "Duplicate answer options."
                )

            if not 0 <= correct_index < len(options):

                raise ValueError(
                    "Invalid correct answer index."
                )

            key = question["question"].strip().casefold()

            if key in seen:

                raise ValueError(
                    f"Duplicate question: {key}"
                )

            seen.add(key)

        total_questions += actual

        print(
            f"Validated: {data['title']} "
            f"- {actual} questions"
        )

    if total_questions != 200:

        raise ValueError(
            f"Expected 200 questions, "
            f"found {total_questions}"
        )

    print("\nQuestion bank validation successful.")

    print("Categories:", len(QUIZ_BANK))

    print("Questions:", total_questions)


# ==========================================
# SAVE QUIZZES INTO DATABASE
# ==========================================

def store_quiz(slug, data):

    quiz, created = Quiz.objects.get_or_create(

        slug=slug,

        defaults={

            "title": data["title"],

            "icon": data["icon"],

            "description":
                "Explore, practise and learn at your own pace.",

            "is_published": True,

        }

    )

    # Preserve existing quiz content.
    # Running the script twice will not duplicate questions.

    if quiz.questions.exists():

        print(

            f"Preserved: {quiz.title} "
            f"- {quiz.questions.count()} questions"

        )

        return

    question_objects = []

    for order, question in enumerate(

        data["questions"],

        start=1

    ):

        question_objects.append(

            QuizQuestion(

                quiz=quiz,

                order=order,

                **question

            )

        )

    QuizQuestion.objects.bulk_create(

        question_objects

    )

    quiz.is_published = True

    quiz.save(

        update_fields=["is_published"]

    )

    print(

        f"Created: {quiz.title} "
        f"- {len(question_objects)} questions"

    )


# ==========================================
# MAIN EXECUTION
# ==========================================

def main():

    print("=" * 55)

    print("MINDVERSE INTERACTIVE QUIZ LAB")

    print("=" * 55)

    print("\nValidating question bank...\n")

    validate_question_bank()

    print("\nSaving quizzes to database...\n")

    with transaction.atomic():

        for slug, data in QUIZ_BANK.items():

            store_quiz(slug, data)

    print("\n" + "=" * 55)

    print("QUIZ DATABASE READY")

    print("=" * 55)

    print(

        "Total quizzes:",

        Quiz.objects.count()

    )

    print(

        "Total questions:",

        QuizQuestion.objects.count()

    )

    print(

        "Published quizzes:",

        Quiz.objects.filter(
            is_published=True
        ).count()

    )

    print("\nQuiz category details:\n")

    for quiz in Quiz.objects.all():

        print(

            f"{quiz.title}: "

            f"{quiz.questions.count()} questions"

        )

    print("\nQuiz import completed.")


if __name__ == "__main__":

    main()
