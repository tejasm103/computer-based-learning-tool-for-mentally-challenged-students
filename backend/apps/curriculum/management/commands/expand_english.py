
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from apps.curriculum.models import (
    Subject,
    Chapter,
    Lesson,
    LessonContent,
)


FRONTEND = Path(r"D:\student\frontend")

IMAGE_ROOT = "assets/images/lessons/english"


CURRICULUM = {

    # =====================================
    # BASIC - LETTERS AND SOUNDS
    # =====================================

    "letters-and-sounds": [

        (
            "Vowels",
            "A, E, I, O and U are vowels. "
            "Say each vowel slowly.",
            "apple"
        ),

        (
            "Consonants",
            "B, C, D and F are examples of consonants. "
            "Listen to each letter sound.",
            "ball"
        ),

        (
            "Short A Sound",
            "Cat, hat and mat have the short A sound. "
            "Say cat, hat and mat.",
            "cat"
        ),

        (
            "Short E Sound",
            "Pen, hen and ten have the short E sound.",
            "pen"
        ),

        (
            "Short I Sound",
            "Pin, sit and fish have the short I sound.",
            "fish"
        ),

        (
            "Short O Sound",
            "Dog, pot and box have the short O sound.",
            "dog"
        ),

        (
            "Short U Sound",
            "Cup, sun and bus have the short U sound.",
            "sun"
        ),

        (
            "Long A Sound",
            "Cake, name and rain have the long A sound.",
            "cake"
        ),

        (
            "Long E Sound",
            "Tree, bee and see have the long E sound.",
            "tree"
        ),

        (
            "Long I Sound",
            "Kite, time and five have the long I sound.",
            "kite"
        ),

        (
            "Long O Sound",
            "Goat, boat and home have the long O sound.",
            "goat"
        ),

        (
            "Long U Sound",
            "Cube and cute have the long U sound.",
            "cube"
        ),

        (
            "Beginning Sounds",
            "Ball begins with B. Cat begins with C. "
            "Dog begins with D.",
            "ball"
        ),

        (
            "Ending Sounds",
            "Cat ends with the T sound. "
            "Dog ends with the G sound.",
            "cat"
        ),

        (
            "Sound Blending",
            "Listen to the sounds in C, A and T. "
            "Blend the sounds to say cat.",
            "cat"
        ),

    ],


    # =====================================
    # INTERMEDIATE - WORD BUILDING
    # =====================================

    "word-building": [

        (
            "Two Letter Words",
            "Learn these words: am, is, in, on, up and go.",
            "book"
        ),

        (
            "Three Letter Words",
            "C A T makes CAT. D O G makes DOG. "
            "P E N makes PEN.",
            "cat"
        ),

        (
            "Four Letter Words",
            "B A L L makes BALL. "
            "F I S H makes FISH.",
            "ball"
        ),

        (
            "AT Word Family",
            "Cat, bat, hat and mat end with AT.",
            "cat"
        ),

        (
            "AN Word Family",
            "Fan, man, pan and van end with AN.",
            "van"
        ),

        (
            "IN Word Family",
            "Pin, tin, fin and win end with IN.",
            "pin"
        ),

        (
            "Missing Letters",
            "Complete C blank T to make CAT. "
            "Complete D blank G to make DOG.",
            "dog"
        ),

        (
            "Fruit Words",
            "Apple, mango, orange and grapes "
            "are names of fruits.",
            "mango"
        ),

        (
            "Animal Words",
            "Dog, cat, lion, elephant and rabbit "
            "are names of animals.",
            "elephant"
        ),

        (
            "Bird Words",
            "Parrot, crow, pigeon and sparrow "
            "are names of birds.",
            "parrot"
        ),

        (
            "Vegetable Words",
            "Carrot, potato, tomato and cabbage "
            "are vegetable names.",
            "carrot"
        ),

        (
            "Colour Words",
            "Red, blue, yellow, green and orange "
            "are names of colours.",
            "orange"
        ),

        (
            "Classroom Words",
            "Book, pen, pencil, chair and table "
            "are classroom objects.",
            "book"
        ),

        (
            "Action Words",
            "Run, walk, jump, eat, read and write "
            "are action words.",
            "running"
        ),

        (
            "Naming Words",
            "A naming word names a person, place, "
            "animal or thing. Apple and dog are examples.",
            "apple"
        ),

        (
            "Describing Words",
            "Big, small, tall, short and red "
            "are describing words.",
            "elephant"
        ),

        (
            "Opposite Words",
            "Big and small are opposites. "
            "Hot and cold are opposites.",
            "ice"
        ),

        (
            "Singular and Plural",
            "One apple. Two apples. "
            "One book. Three books.",
            "apple"
        ),

        (
            "Compound Words",
            "Sun and flower make sunflower. "
            "Rain and bow make rainbow.",
            "sunflower"
        ),

        (
            "Word Building Revision",
            "Read these words: cat, dog, ball, "
            "fish, tree, mango and apple.",
            "fish"
        ),

    ],


    # =====================================
    # ADVANCED - SENTENCE BUILDING
    # =====================================

    "sentence-building": [

        (
            "Simple Sentences",
            "A sentence expresses a complete thought. "
            "Example: The dog runs.",
            "dog"
        ),

        (
            "I Am",
            "I am a student. I am happy. "
            "I am learning English.",
            "student"
        ),

        (
            "I Have",
            "I have a book. I have a pen. "
            "I have a school bag.",
            "book"
        ),

        (
            "I Like",
            "I like apples. I like reading. "
            "I like playing.",
            "apple"
        ),

        (
            "This Is",
            "This is a ball. This is a cat. "
            "This is a book.",
            "ball"
        ),

        (
            "That Is",
            "That is a tree. That is a house. "
            "That is a bird.",
            "house"
        ),

        (
            "He and She",
            "He is reading. She is writing. "
            "Both students are learning.",
            "classroom"
        ),

        (
            "We and They",
            "We are students. We learn together. "
            "They are playing.",
            "classroom"
        ),

        (
            "Action Sentences",
            "The bird flies. The fish swims. "
            "The rabbit jumps.",
            "rabbit"
        ),

        (
            "Describing Objects",
            "The apple is red. The ball is round. "
            "The elephant is big.",
            "apple"
        ),

        (
            "Asking Questions",
            "What is this? Where is my book? "
            "What colour is the ball?",
            "book"
        ),

        (
            "Answering Questions",
            "What is this? This is a mango. "
            "What colour is it? It is yellow.",
            "mango"
        ),

        (
            "Negative Sentences",
            "This is not a cat. It is a dog. "
            "The fish is not a bird.",
            "dog"
        ),

        (
            "Punctuation",
            "Use a capital letter at the beginning "
            "of a sentence. Use a full stop at the end. "
            "Use a question mark after a question.",
            "book"
        ),

        (
            "Sentence Practice",
            "Look at a picture. Name the object. "
            "Say one complete sentence about it.",
            "parrot"
        ),

    ],


    # =====================================
    # HIGHER - READING COMPREHENSION
    # =====================================

    "reading-comprehension": [

        (
            "My Family",
            "I live with my family. We help each other. "
            "We enjoy spending time together. "
            "Question: How do family members help each other?",
            "family"
        ),

        (
            "My School",
            "I go to school to learn. I read books "
            "and meet my friends. "
            "Question: Why do I go to school?",
            "school"
        ),

        (
            "My Friend",
            "My friend and I play together. "
            "We share our books. "
            "Question: What do we share?",
            "friends"
        ),

        (
            "My Pet",
            "I have a pet dog. I give it food "
            "and clean water. "
            "Question: What does the dog need?",
            "dog"
        ),

        (
            "The Garden",
            "There are trees and flowers in the garden. "
            "Birds visit the garden. "
            "Question: What grows in the garden?",
            "garden"
        ),

        (
            "The Little Rabbit",
            "A little rabbit lives near a tree. "
            "It eats grass and hops around. "
            "Question: Where does the rabbit live?",
            "rabbit"
        ),

        (
            "The Thirsty Crow",
            "A crow finds a pot with a little water. "
            "It drops small stones into the pot. "
            "The water rises and the crow drinks. "
            "Question: What did the crow put into the pot?",
            "crow"
        ),

        (
            "A Rainy Day",
            "It is raining outside. I carry an umbrella. "
            "My umbrella helps keep me dry. "
            "Question: What do I carry?",
            "umbrella"
        ),

        (
            "The Fruit Shop",
            "The fruit shop has apples, bananas and mangoes. "
            "I choose a mango. "
            "Question: Which fruit did I choose?",
            "fruit-shop"
        ),

        (
            "My Daily Routine",
            "I wake up, brush my teeth and eat breakfast. "
            "Then I get ready for school. "
            "Question: What do I do after waking up?",
            "daily-routine"
        ),

        (
            "Healthy Habits",
            "I wash my hands before eating. "
            "I drink clean water and get enough sleep. "
            "Question: When should I wash my hands?",
            "handwashing"
        ),

        (
            "Helping Others",
            "My friend drops a pencil. "
            "I help pick it up. My friend says thank you. "
            "Question: How did I help my friend?",
            "pencil"
        ),

        (
            "A Bus Journey",
            "I wait for the bus at the bus stop. "
            "I travel safely with my caregiver. "
            "Question: Where do I wait for the bus?",
            "bus"
        ),

        (
            "Picture Reading",
            "Look at the picture carefully. "
            "Name what you see. Describe its colour "
            "and say one sentence.",
            "garden"
        ),

        (
            "Reading Revision",
            "A bird sits on a tree. It sings a song. "
            "Question: Where is the bird? "
            "What does the bird do?",
            "tree"
        ),

    ],


    # =====================================
    # EXPERT - CREATIVE COMMUNICATION
    # =====================================

    "creative-communication": [

        (
            "Greetings",
            "Say hello when you meet someone. "
            "Say good morning in the morning.",
            "greeting"
        ),

        (
            "Introducing Yourself",
            "Hello. My name is ____. "
            "I am a student. I like learning.",
            "student"
        ),

        (
            "Expressing Needs",
            "I need water. I need a break. "
            "I need my book.",
            "water"
        ),

        (
            "Asking for Help",
            "Can you help me, please? "
            "I do not understand. Please show me again.",
            "teacher"
        ),

        (
            "Expressing Feelings",
            "I feel happy. I feel sad. "
            "I feel worried. I need some help.",
            "emotions"
        ),

        (
            "Polite Words",
            "Please, thank you, sorry and excuse me "
            "are useful polite expressions.",
            "greeting"
        ),

        (
            "Making Choices",
            "Would you like an apple or a mango? "
            "I would like an apple, please.",
            "apple"
        ),

        (
            "Describing Pictures",
            "Look at the picture. "
            "Name the object. Describe its size and colour.",
            "elephant"
        ),

        (
            "Classroom Conversation",
            "May I come in? "
            "May I borrow a pencil? Thank you.",
            "classroom"
        ),

        (
            "Shopping Conversation",
            "How much does this apple cost? "
            "I would like one apple, please.",
            "fruit-shop"
        ),

        (
            "Talking About Family",
            "Tell someone about your family "
            "or the people who care for you.",
            "family"
        ),

        (
            "Talking About Daily Routines",
            "I wake up in the morning. "
            "I eat breakfast. I get ready for the day.",
            "daily-routine"
        ),

        (
            "Storytelling",
            "Once there was a little rabbit. "
            "It found a carrot. "
            "Think of what happens next.",
            "rabbit"
        ),

        (
            "Creative Writing",
            "Choose a picture. Write or say "
            "three simple sentences about it.",
            "book"
        ),

        (
            "Communication Practice",
            "Introduce yourself. Ask a question. "
            "Express a need and say thank you.",
            "friends"
        ),

    ],

}


class Command(BaseCommand):

    help = "Expand the English learning curriculum"

    @transaction.atomic
    def handle(self, *args, **options):

        subject = Subject.objects.get(
            slug="english"
        )

        created_count = 0
        existing_count = 0
        image_count = 0

        missing_images = set()

        for chapter_slug, lessons in CURRICULUM.items():

            chapter = Chapter.objects.get(
                subject=subject,
                slug=chapter_slug
            )

            for order, item in enumerate(
                lessons,
                start=1
            ):

                title, explanation, image_name = item

                image_path = (
                    f"{IMAGE_ROOT}/{image_name}.jpg"
                )

                image_exists = (
                    FRONTEND / image_path
                ).is_file()

                lesson, created = (
                    Lesson.objects.get_or_create(

                        chapter=chapter,

                        slug=slugify(title),

                        defaults={

                            "title": title,

                            "description": explanation,

                            "learning_objective":
                                f"Learn and practise {title}.",

                            "estimated_minutes": 5,

                            "order": order,

                            "is_published": True,

                        }

                    )
                )

                lesson.is_published = True

                if image_exists:

                    lesson.thumbnail = image_path

                    image_count += 1

                else:

                    missing_images.add(image_name)

                lesson.save()

                content, content_created = (
                    LessonContent.objects.get_or_create(

                        lesson=lesson,

                        content_type="text",

                        order=1,

                        defaults={

                            "title": title,

                            "text_english": explanation,

                        }

                    )
                )

                if not content.text_english:

                    content.text_english = explanation

                if image_exists:

                    content.image = image_path

                    content.image_alt = image_name.replace(
                        "-", " "
                    )

                content.save()

                if created:

                    created_count += 1

                else:

                    existing_count += 1

                self.stdout.write(

                    self.style.SUCCESS(
                        f"Ready: {chapter.title} / {title}"
                    )

                )

        self.stdout.write(
            "\nENGLISH CURRICULUM REPORT"
        )

        self.stdout.write(
            f"New lessons: {created_count}"
        )

        self.stdout.write(
            f"Existing lessons reused: {existing_count}"
        )

        self.stdout.write(
            f"Lessons with assigned images: {image_count}"
        )

        self.stdout.write(
            f"Total English lessons: "
            f"{Lesson.objects.filter(chapter__subject=subject).count()}"
        )

        self.stdout.write(
            "\nIMAGES STILL REQUIRED:"
        )

        for name in sorted(missing_images):

            self.stdout.write(
                f"{name}.jpg"
            )
