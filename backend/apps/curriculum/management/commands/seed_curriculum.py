
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.text import slugify

from apps.curriculum.models import (
    Subject,
    LearningLevel,
    Chapter,
    Lesson,
    LessonContent,
)


LEVELS = [
    "Foundation",
    "Basic",
    "Intermediate",
    "Advanced",
    "Higher",
    "Expert",
]


# Each lesson contains:
# title, learning objective, educational explanation.

CURRICULUM = {

    "english": [

        (
            "Foundation",
            "Alphabet Recognition",
            "🔤",
            [
                (
                    f"Letter {letter}",
                    f"Recognise the letter {letter}.",
                    f"This is the letter {letter}. "
                    f"Its small letter is {letter.lower()}. "
                    f"{letter} is for {word}. "
                    f"Say {letter} and then say {word}."
                )
                for letter, word in zip(
                    "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                    [
                        "Apple", "Ball", "Cat", "Dog",
                        "Elephant", "Fish", "Grapes",
                        "House", "Ice", "Jug", "Kite",
                        "Lion", "Mango", "Nest",
                        "Orange", "Parrot", "Queen",
                        "Rabbit", "Sun", "Tree",
                        "Umbrella", "Van", "Water",
                        "Xylophone", "Yak", "Zebra"
                    ]
                )
            ]
        ),

        (
            "Basic",
            "Letters and Sounds",
            "🔊",
            [
                (
                    "Capital and Small Letters",
                    "Match uppercase and lowercase letters.",
                    "A and a are the same letter. "
                    "A is uppercase and a is lowercase. "
                    "Try matching B with b and C with c."
                ),
                (
                    "Vowels",
                    "Recognise the five main vowel letters.",
                    "A, E, I, O and U are vowel letters. "
                    "Apple begins with A. Egg begins with E."
                ),
                (
                    "Beginning Sounds",
                    "Recognise the first sound of a word.",
                    "Ball begins with the sound /b/. "
                    "Cat begins with the sound /k/."
                ),
            ]
        ),

        (
            "Intermediate",
            "Word Building",
            "🧩",
            [
                (
                    "Three Letter Words",
                    "Read simple three-letter words.",
                    "C, A and T form the word CAT. "
                    "D, O and G form the word DOG."
                ),
                (
                    "Rhyming Words",
                    "Recognise words with similar ending sounds.",
                    "Cat, hat and mat rhyme. "
                    "Dog and log also rhyme."
                ),
                (
                    "Naming Objects",
                    "Use words to name familiar objects.",
                    "A chair is something we sit on. "
                    "A cup is something we drink from."
                ),
            ]
        ),

        (
            "Advanced",
            "Sentence Building",
            "✏️",
            [
                (
                    "Simple Sentences",
                    "Read and construct simple sentences.",
                    "I see a cat. The cat is small. "
                    "A sentence expresses a complete thought."
                ),
                (
                    "Action Words",
                    "Recognise verbs in sentences.",
                    "Run, walk, read and eat are action words. "
                    "In 'I read a book', read is the verb."
                ),
            ]
        ),

        (
            "Higher",
            "Reading Comprehension",
            "📖",
            [
                (
                    "Understanding a Short Story",
                    "Identify information in a short passage.",
                    "Ravi planted a seed. He watered it "
                    "every day. A small plant grew. "
                    "What did Ravi plant?"
                ),
            ]
        ),

        (
            "Expert",
            "Creative Communication",
            "💬",
            [
                (
                    "Writing a Paragraph",
                    "Organise related sentences.",
                    "Choose a topic. Write an opening sentence, "
                    "two supporting sentences and a closing "
                    "sentence. Try describing your favourite fruit."
                ),
            ]
        ),
    ],


    "mathematics": [

        (
            "Foundation",
            "Number Recognition",
            "🔢",
            [
                (
                    f"Number {number}",
                    f"Recognise the number {number}.",
                    f"This is the number {number}. "
                    + (
                        "Zero means none."
                        if number == 0 else
                        f"Count {number} objects slowly."
                    )
                )
                for number in range(11)
            ]
        ),

        (
            "Basic",
            "Counting and Comparing",
            "🧮",
            [
                (
                    "Counting Objects",
                    "Count objects one at a time.",
                    "Point to each object once while counting. "
                    "The last number tells how many objects there are."
                ),
                (
                    "Greater and Smaller",
                    "Compare two numbers.",
                    "Five is greater than three. "
                    "Two is smaller than four."
                ),
            ]
        ),

        (
            "Intermediate",
            "Addition and Subtraction",
            "➕",
            [
                (
                    "Simple Addition",
                    "Combine two groups.",
                    "Two apples plus three apples make "
                    "five apples. 2 + 3 = 5."
                ),
                (
                    "Simple Subtraction",
                    "Find how many objects remain.",
                    "Start with five apples. Remove two. "
                    "Three apples remain. 5 - 2 = 3."
                ),
            ]
        ),

        (
            "Advanced",
            "Multiplication and Division",
            "✖️",
            [
                (
                    "Multiplication",
                    "Understand equal groups.",
                    "Three groups of two objects make "
                    "six objects. 3 x 2 = 6."
                ),
                (
                    "Division",
                    "Share objects equally.",
                    "Share six objects equally among "
                    "three people. Each receives two."
                ),
            ]
        ),

        (
            "Higher",
            "Money and Measurement",
            "📏",
            [
                (
                    "Understanding Money",
                    "Calculate simple purchases.",
                    "A pencil costs five rupees and an "
                    "eraser costs three rupees. "
                    "Together they cost eight rupees."
                ),
                (
                    "Measuring Length",
                    "Recognise centimetres and metres.",
                    "A ruler measures small lengths. "
                    "One metre equals 100 centimetres."
                ),
            ]
        ),

        (
            "Expert",
            "Practical Problem Solving",
            "🧠",
            [
                (
                    "Shopping Mathematics",
                    "Solve a simple shopping problem.",
                    "You have 50 rupees. A notebook costs "
                    "30 rupees. After buying it, "
                    "you have 20 rupees remaining."
                ),
            ]
        ),
    ],


    "colours": [

        (
            "Foundation",
            "Recognise Basic Colours",
            "🎨",
            [
                (
                    name,
                    f"Recognise the colour {name.lower()}.",
                    description
                )
                for name, description in [
                    ("Red", "A ripe strawberry is often red."),
                    ("Blue", "A clear daytime sky often looks blue."),
                    ("Yellow", "A ripe banana is often yellow."),
                    ("Green", "Many healthy leaves are green."),
                    ("Orange", "An orange fruit often has orange skin."),
                    ("Purple", "Some grapes are purple."),
                    ("Pink", "Some roses are pink."),
                    ("White", "Milk usually looks white."),
                    ("Black", "Some school shoes are black."),
                    ("Brown", "Many tree trunks are brown."),
                ]
            ]
        ),

        (
            "Basic",
            "Colours Around Us",
            "🌈",
            [
                (
                    "Find Red Objects",
                    "Identify familiar red objects.",
                    "Look for red objects in a picture, "
                    "such as a strawberry or a red ball."
                ),
                (
                    "Find Green Objects",
                    "Identify familiar green objects.",
                    "Leaves and some vegetables are green. "
                    "Find another green object."
                ),
            ]
        ),

        (
            "Intermediate",
            "Colour Matching",
            "🧩",
            [
                (
                    "Match the Same Colours",
                    "Group objects by colour.",
                    "A red ball and a red pencil have "
                    "different shapes but the same colour."
                ),
            ]
        ),

        (
            "Advanced",
            "Mixing Paint Colours",
            "🖌️",
            [
                (
                    "Mixing Yellow and Blue",
                    "Explore basic paint mixing.",
                    "Mixing yellow and blue paint commonly "
                    "produces green. The shade depends on "
                    "the paints and their proportions."
                ),
                (
                    "Mixing Red and Yellow",
                    "Explore orange paint mixtures.",
                    "Mixing red and yellow paint commonly "
                    "produces orange."
                ),
            ]
        ),

        (
            "Higher",
            "Light and Dark Colours",
            "🌗",
            [
                (
                    "Colour Shades",
                    "Distinguish lighter and darker colours.",
                    "Light blue and dark blue belong to "
                    "the same colour family."
                ),
            ]
        ),

        (
            "Expert",
            "Creative Colour Patterns",
            "🎨",
            [
                (
                    "Create a Colour Pattern",
                    "Recognise and extend repeating patterns.",
                    "Red, blue, red, blue is a repeating "
                    "pattern. The next colour is red."
                ),
            ]
        ),
    ],


    "animals": [

        (
            "Foundation",
            "Animal Recognition",
            "🐘",
            [
                (
                    name,
                    f"Recognise a {name.lower()}.",
                    description
                )
                for name, description in [
                    ("Dog", "A dog has four legs and often barks."),
                    ("Cat", "A cat has whiskers and often meows."),
                    ("Cow", "A cow is a farm animal that eats grass."),
                    ("Elephant", "An elephant has a long trunk."),
                    ("Lion", "A lion is a large wild cat."),
                    ("Tiger", "A tiger has distinctive dark stripes."),
                    ("Rabbit", "A rabbit has long ears."),
                    ("Horse", "A horse has four legs and hooves."),
                    ("Monkey", "Many monkeys can climb trees."),
                    ("Giraffe", "A giraffe has a very long neck."),
                ]
            ]
        ),

        (
            "Basic",
            "Domestic and Wild Animals",
            "🐄",
            [
                (
                    "Domestic Animals",
                    "Recognise familiar domesticated animals.",
                    "Dogs, cows and horses are examples "
                    "of domesticated animals."
                ),
                (
                    "Wild Animals",
                    "Recognise animals living in the wild.",
                    "Tigers, lions and elephants are wild "
                    "animals. Observe them from safe places."
                ),
            ]
        ),

        (
            "Intermediate",
            "Animal Sounds",
            "🔊",
            [
                (
                    "Recognising Sounds",
                    "Associate animals with familiar sounds.",
                    "Dogs bark, cats meow and cows moo."
                ),
            ]
        ),

        (
            "Advanced",
            "Animal Habitats",
            "🌳",
            [
                (
                    "Habitats",
                    "Understand where animals live.",
                    "A habitat provides food, water and "
                    "shelter. Forests, grasslands and oceans "
                    "are examples of habitats."
                ),
            ]
        ),

        (
            "Higher",
            "Animal Food Groups",
            "🌿",
            [
                (
                    "Herbivores and Carnivores",
                    "Recognise different animal diets.",
                    "Herbivores mainly eat plants. "
                    "Carnivores mainly eat other animals. "
                    "Omnivores eat both plant and animal foods."
                ),
            ]
        ),

        (
            "Expert",
            "Animal Conservation",
            "🌍",
            [
                (
                    "Protecting Animals",
                    "Understand the importance of wildlife.",
                    "Animals need healthy habitats. "
                    "Protecting forests and reducing pollution "
                    "can help wildlife survive."
                ),
            ]
        ),
    ],


    "fruits": [

        (
            "Foundation",
            "Fruit Recognition",
            "🍎",
            [
                (
                    name,
                    f"Recognise a {name.lower()}.",
                    description
                )
                for name, description in [
                    ("Apple", "An apple is often round and may be red or green."),
                    ("Banana", "A banana is curved and often yellow when ripe."),
                    ("Mango", "A mango has sweet flesh and a large seed."),
                    ("Orange", "An orange is a citrus fruit."),
                    ("Grapes", "Grapes grow in bunches."),
                    ("Watermelon", "A watermelon has a thick outer rind."),
                    ("Pineapple", "A pineapple has rough skin and a leafy crown."),
                    ("Papaya", "A ripe papaya often has orange flesh."),
                    ("Guava", "A guava may have green or yellow skin."),
                    ("Strawberry", "A ripe strawberry is usually red."),
                ]
            ]
        ),

        (
            "Basic",
            "Fruit Colours and Shapes",
            "🎨",
            [
                (
                    "Fruit Colours",
                    "Recognise common fruit colours.",
                    "Bananas are often yellow when ripe. "
                    "Apples may be red, green or yellow."
                ),
                (
                    "Fruit Shapes",
                    "Compare the shapes of fruits.",
                    "An orange is roughly round. "
                    "A banana is long and curved."
                ),
            ]
        ),

        (
            "Intermediate",
            "Fruit Matching",
            "🧩",
            [
                (
                    "Match Fruit and Name",
                    "Associate fruit names with objects.",
                    "Read the word apple. Find the matching "
                    "apple picture. Repeat with banana and mango."
                ),
            ]
        ),

        (
            "Advanced",
            "Fruit Seeds",
            "🌱",
            [
                (
                    "Recognising Seeds",
                    "Understand that many fruits contain seeds.",
                    "A mango has a large seed. "
                    "A papaya contains many small seeds."
                ),
            ]
        ),

        (
            "Higher",
            "Fruits in Everyday Life",
            "🧺",
            [
                (
                    "Washing Fruits",
                    "Learn a basic food hygiene habit.",
                    "Wash fresh fruits with clean running "
                    "water before eating or preparing them."
                ),
            ]
        ),

        (
            "Expert",
            "Fruit Shopping",
            "🛒",
            [
                (
                    "Choosing and Counting Fruits",
                    "Practise everyday shopping skills.",
                    "A shopping list contains two apples "
                    "and three bananas. Count the fruits. "
                    "There are five fruits altogether."
                ),
            ]
        ),
    ],
}


class Command(BaseCommand):

    help = "Seed the initial MindVerse curriculum safely."

    @transaction.atomic
    def handle(self, *args, **options):

        # Verify required subjects before writing.
        missing = [
            slug for slug in CURRICULUM
            if not Subject.objects.filter(slug=slug).exists()
        ]

        if missing:
            raise CommandError(
                "Missing subjects: " + ", ".join(missing)
            )

        level_map = {}

        # Preserve existing learning levels.
        existing_orders = list(
            LearningLevel.objects.values_list(
                "order", flat=True
            )
        )

        next_order = max(existing_orders, default=0) + 1

        for name in LEVELS:

            level = LearningLevel.objects.filter(
                name__iexact=name
            ).order_by("order").first()

            if level is None:

                level = LearningLevel.objects.create(
                    name=name,
                    order=next_order,
                    description=f"{name} learning material."
                )

                next_order += 1

            level_map[name] = level

        created_chapters = 0
        created_lessons = 0
        created_contents = 0

        for subject_slug, chapter_data in CURRICULUM.items():

            subject = Subject.objects.get(
                slug=subject_slug
            )

            self.stdout.write(
                f"\nProcessing: {subject.name}"
            )

            for chapter_order, entry in enumerate(
                chapter_data, start=1
            ):

                level_name, title, icon, lessons = entry

                chapter, created = Chapter.objects.get_or_create(
                    subject=subject,
                    slug=slugify(title),
                    defaults={
                        "title": title,
                        "level": level_map[level_name],
                        "icon": icon,
                        "description": (
                            f"Explore {title.lower()} "
                            "at your own pace."
                        ),
                        "order": chapter_order,
                        "is_published": True,
                    }
                )

                created_chapters += int(created)

                for lesson_order, lesson_data in enumerate(
                    lessons, start=1
                ):

                    lesson_title, objective, explanation = lesson_data

                    lesson, created = Lesson.objects.get_or_create(
                        chapter=chapter,
                        slug=slugify(lesson_title),
                        defaults={
                            "title": lesson_title,
                            "description": objective,
                            "learning_objective": objective,
                            "estimated_minutes": 5,
                            "order": lesson_order,
                            "is_published": True,
                        }
                    )

                    created_lessons += int(created)

                    content, created = (
                        LessonContent.objects.get_or_create(
                            lesson=lesson,
                            content_type="text",
                            order=1,
                            defaults={
                                "title": lesson_title,
                                "text_english": explanation,
                            }
                        )
                    )

                    created_contents += int(created)

            self.stdout.write(
                self.style.SUCCESS(
                    f"{subject.name}: curriculum ready."
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nCurriculum seeding completed."
            )
        )

        self.stdout.write(
            f"New chapters: {created_chapters}"
        )

        self.stdout.write(
            f"New lessons: {created_lessons}"
        )

        self.stdout.write(
            f"New content blocks: {created_contents}"
        )

        self.stdout.write(
            f"Total subjects: {Subject.objects.count()}"
        )

        self.stdout.write(
            f"Total chapters: {Chapter.objects.count()}"
        )

        self.stdout.write(
            f"Total lessons: {Lesson.objects.count()}"
        )
