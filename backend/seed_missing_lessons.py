import os
import django
from pathlib import Path

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from django.db import transaction
from django.db.models import Max
from django.utils.text import slugify

from apps.curriculum.models import (
    Subject,
    Chapter,
    Lesson,
    LessonContent,
    LearningLevel,
)

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"

# ==========================================
# MINDVERSE ADDITIONAL LEARNING CURRICULUM
# ==========================================

CURRICULUM = {

    # 1. COLOURS

    "colours": [
        (
            "Primary Colours",
            "Red, yellow and blue are primary colours "
            "in traditional painting. Look at coloured "
            "objects around you and identify their colours."
        ),
        (
            "Secondary Colours",
            "Mix red and yellow to make orange. "
            "Mix blue and yellow to make green. "
            "Mix red and blue to make purple."
        ),
        (
            "Colours Around Us",
            "Leaves are often green. The sky can be blue. "
            "A banana can be yellow. Identify the colours "
            "of five familiar objects."
        ),
        (
            "Light and Dark Colours",
            "Adding white paint makes a colour lighter. "
            "Adding black paint makes it darker."
        ),
    ],

    # 2. SHAPES

    "shapes": [
        (
            "Circle",
            "A circle is round and has no corners. "
            "A coin and a clock face can be circular."
        ),
        (
            "Square",
            "A square has four equal sides and four "
            "right-angle corners."
        ),
        (
            "Triangle",
            "A triangle has three sides and three corners. "
            "Some road signs are triangular."
        ),
        (
            "Rectangle",
            "A rectangle has four sides and four right "
            "angles. A book cover is often rectangular."
        ),
    ],

    # 3. ANIMALS

    "animals": [
        (
            "Domestic Animals",
            "Dogs, cats and cows are examples of domestic "
            "animals. People care for them."
        ),
        (
            "Wild Animals",
            "Lions, elephants and tigers are wild animals. "
            "Observe wild animals from safe places."
        ),
        (
            "Farm Animals",
            "Cows, goats, sheep and hens are common "
            "farm animals."
        ),
        (
            "Animal Homes",
            "Birds build nests. Rabbits may live in burrows. "
            "Animals need suitable places to live."
        ),
    ],

    # 4. BIRDS

    "birds": [
        (
            "Common Birds",
            "Crow, pigeon, sparrow and parrot are "
            "examples of birds."
        ),
        (
            "Parts of a Bird",
            "Birds have feathers, wings, beaks and legs. "
            "Not all birds can fly."
        ),
        (
            "Bird Sounds",
            "A crow caws. A pigeon coos. "
            "Different birds make different sounds."
        ),
        (
            "Bird Nests",
            "Many birds build nests to protect their eggs "
            "and young ones."
        ),
    ],

    # 5. FRUITS

    "fruits": [
        (
            "Common Fruits",
            "Apple, banana, mango, orange and grapes "
            "are familiar fruits."
        ),
        (
            "Fruit Colours",
            "Fruits come in many colours. Bananas can be "
            "yellow and grapes can be green or purple."
        ),
        (
            "Fruit Seeds",
            "Many fruits contain seeds. Seeds can grow "
            "into new plants under suitable conditions."
        ),
        (
            "Washing Fruits",
            "Wash fresh fruits with clean running water "
            "before eating them."
        ),
    ],

    # 6. VEGETABLES

    "vegetables": [
        (
            "Common Vegetables",
            "Carrot, potato, cabbage, cucumber and beans "
            "are familiar vegetables."
        ),
        (
            "Root Vegetables",
            "Carrots, radishes and beetroot grow "
            "mainly below the ground."
        ),
        (
            "Leafy Vegetables",
            "Spinach and cabbage have edible leaves."
        ),
        (
            "Vegetable Identification",
            "Look at vegetables and identify their names, "
            "colours, shapes and sizes."
        ),
    ],

    # 7. HUMAN BODY

    "human-body": [
        (
            "External Body Parts",
            "Our body includes the head, shoulders, "
            "arms, hands, legs and feet."
        ),
        (
            "Hands and Fingers",
            "We use our hands to hold objects, "
            "write, draw and perform daily activities."
        ),
        (
            "Legs and Feet",
            "Legs and feet help many people stand, "
            "walk and move. People can also use mobility aids."
        ),
        (
            "Internal Organs",
            "The heart pumps blood. The lungs help us "
            "breathe. The brain helps control the body."
        ),
    ],

    # 8. FIVE SENSES

    "five-senses": [
        (
            "Sense of Sight",
            "Eyes help us see colours, shapes and objects."
        ),
        (
            "Sense of Hearing",
            "Ears help us hear sounds, music and speech."
        ),
        (
            "Smell and Taste",
            "The nose helps us smell. "
            "The tongue helps us recognise tastes."
        ),
        (
            "Sense of Touch",
            "Our skin helps us notice textures, pressure "
            "and temperature. Avoid touching hot objects."
        ),
    ],

    # 9. PERSONAL HYGIENE

    "personal-hygiene": [
        (
            "Handwashing",
            "Wet your hands with clean water. Apply soap. "
            "Scrub for at least 20 seconds. Rinse and dry."
        ),
        (
            "Brushing Teeth",
            "Brush your teeth gently with fluoride "
            "toothpaste twice a day for about two minutes."
        ),
        (
            "Bathing and Clean Clothes",
            "Wash your body regularly and wear clean clothes. "
            "Ask for help when needed."
        ),
        (
            "Coughing and Sneezing",
            "Cover your mouth and nose with a tissue "
            "or your elbow when coughing or sneezing."
        ),
    ],

    # 10. DAILY ROUTINES

    "daily-routines": [
        (
            "Morning Routine",
            "Wake up, brush your teeth, wash, get dressed "
            "and eat breakfast."
        ),
        (
            "School Routine",
            "Prepare your school bag, attend lessons, "
            "take breaks and complete learning activities."
        ),
        (
            "Evening Routine",
            "Organise your belongings, spend time "
            "with family and prepare for tomorrow."
        ),
        (
            "Bedtime Routine",
            "Prepare for sleep, brush your teeth "
            "and follow a comfortable bedtime routine."
        ),
    ],

    # 11. ROAD SAFETY

    "road-safety": [
        (
            "Traffic Lights",
            "Red means stop. Yellow means prepare to stop "
            "when safe. Green allows movement when safe."
        ),
        (
            "Zebra Crossing",
            "Use a pedestrian crossing where available. "
            "Check that vehicles have stopped before crossing."
        ),
        (
            "Walking Safely",
            "Use footpaths where available. Stay alert "
            "and ask a trusted adult for help when needed."
        ),
        (
            "School Bus Safety",
            "Wait in a safe place. Board after the bus "
            "has stopped and remain seated during travel."
        ),
    ],

    # 12. EMOTION RECOGNITION

    "emotion-recognition": [
        (
            "Understanding Happiness",
            "Happiness is a feeling of joy or pleasure. "
            "People express happiness in different ways."
        ),
        (
            "Understanding Sadness",
            "Everyone can feel sad sometimes. "
            "You can talk to someone you trust."
        ),
        (
            "Understanding Anger",
            "Anger is a normal emotion. You can ask "
            "for space, rest or support."
        ),
        (
            "Expressing Feelings",
            "Use words, pictures or gestures to explain "
            "how you feel and what support you need."
        ),
    ],

    # 13. SOCIAL MANNERS

    "social-manners": [
        (
            "Greeting Others",
            "You can greet someone by saying hello, "
            "waving or using another comfortable greeting."
        ),
        (
            "Please and Thank You",
            "Please is a polite way to make a request. "
            "Thank you expresses appreciation."
        ),
        (
            "Taking Turns",
            "Taking turns helps everyone participate "
            "in shared games and activities."
        ),
        (
            "Respecting Personal Space",
            "Give others comfortable space and ask "
            "before touching their belongings."
        ),
    ],

    # 14. COMMUNICATION SKILLS

    "communication-skills": [
        (
            "Asking for Help",
            "You can say, please help me, or use a picture "
            "or gesture to ask for support."
        ),
        (
            "Making Choices",
            "Choose between available options using "
            "words, pictures or gestures."
        ),
        (
            "Listening and Responding",
            "Pay attention in a way that works for you. "
            "Respond when you are ready."
        ),
        (
            "Saying Yes and No",
            "Yes expresses agreement. No expresses refusal. "
            "Your choices and boundaries matter."
        ),
    ],

    # 15. PLANTS AND TREES

    "plants-and-trees": [
        (
            "Parts of a Plant",
            "Many plants have roots, stems and leaves. "
            "Some plants also produce flowers and fruits."
        ),
        (
            "Plant Growth",
            "Plants generally need suitable light, water, "
            "air and nutrients to grow."
        ),
        (
            "Importance of Trees",
            "Trees provide shade, habitats and many "
            "useful materials. They support ecosystems."
        ),
        (
            "Caring for Plants",
            "Give plants suitable water and light. "
            "Observe how they grow over time."
        ),
    ],

    # 16. SOLAR SYSTEM

    "solar-system": [
        (
            "The Sun",
            "The Sun is a star. It provides light "
            "and energy to Earth."
        ),
        (
            "Planet Earth",
            "Earth is our home planet. It has land, "
            "water, air and living organisms."
        ),
        (
            "The Moon",
            "The Moon travels around Earth and reflects "
            "light from the Sun."
        ),
        (
            "Eight Planets",
            "Mercury, Venus, Earth, Mars, Jupiter, Saturn, "
            "Uranus and Neptune orbit the Sun."
        ),
    ],

    # 17. COMPUTER BASICS

    "computer-basics": [
        (
            "Parts of a Computer",
            "A computer can include a screen, keyboard, "
            "mouse and processing components."
        ),
        (
            "Using a Mouse",
            "A mouse helps move the pointer, select "
            "items and open applications."
        ),
        (
            "Using a Keyboard",
            "A keyboard helps enter letters, numbers "
            "and commands."
        ),
        (
            "Opening and Closing Applications",
            "Select an application to open it. "
            "Save your work before closing it."
        ),
    ],

    # 18. DIGITAL SAFETY

    "digital-safety": [
        (
            "Private Information",
            "Keep passwords, home addresses and private "
            "account information safe."
        ),
        (
            "Safe Passwords",
            "Use a strong and unique password. "
            "Ask a trusted adult for help when needed."
        ),
        (
            "Unknown Messages",
            "Avoid opening suspicious links or sharing "
            "information with unknown people."
        ),
        (
            "Reporting Online Problems",
            "Tell a trusted adult if something online "
            "makes you uncomfortable or worried."
        ),
    ],

    # 19. MONEY MANAGEMENT

    "money-management": [
        (
            "Indian Coins",
            "Indian rupee coins have different values. "
            "Practise identifying their printed numbers."
        ),
        (
            "Indian Currency Notes",
            "Currency notes represent different amounts "
            "of money. Read the value printed on each note."
        ),
        (
            "Buying an Item",
            "Check the price of an item and work out "
            "how much money is needed."
        ),
        (
            "Understanding Change",
            "If an item costs 20 rupees and you pay "
            "50 rupees, your change is 30 rupees."
        ),
    ],

    # 20. TIME MANAGEMENT

    "time-management": [
        (
            "Reading a Clock",
            "An analogue clock has hands that show time. "
            "A digital clock displays numbers."
        ),
        (
            "Hours and Minutes",
            "One hour contains 60 minutes."
        ),
        (
            "Days of the Week",
            "Monday, Tuesday, Wednesday, Thursday, "
            "Friday, Saturday and Sunday."
        ),
        (
            "Using a Daily Schedule",
            "A daily schedule helps organise learning, "
            "meals, rest and other activities."
        ),
    ],

    # 21. INDEPENDENT LIVING

    "independent-living": [
        (
            "Organising Personal Belongings",
            "Keep your books, clothes and other belongings "
            "in familiar places."
        ),
        (
            "Preparing a School Bag",
            "Check your timetable and pack the "
            "books and materials you need."
        ),
        (
            "Making a Shopping List",
            "Write or draw the items you need before "
            "going shopping."
        ),
        (
            "Asking for Daily Support",
            "Independent living includes knowing when "
            "and how to ask someone for assistance."
        ),
    ],

    # 22. MEMORY TRAINING

    "memory-training": [
        (
            "Picture Memory",
            "Look at a picture. Name its objects. "
            "Try remembering them after hiding the picture."
        ),
        (
            "Remembering Sequences",
            "Look at a sequence of three pictures "
            "and arrange them in the same order."
        ),
        (
            "Matching Pairs",
            "Find two pictures showing the same object."
        ),
        (
            "Missing Object",
            "Look at several objects. Identify which "
            "object is missing when one is removed."
        ),
    ],

    # 23. LOGICAL THINKING

    "logical-thinking": [
        (
            "Odd One Out",
            "Apple, mango, banana and chair. "
            "The chair is different because it is not a fruit."
        ),
        (
            "Cause and Effect",
            "When rain falls, uncovered ground may become wet."
        ),
        (
            "Sorting Objects",
            "Group objects according to colour, "
            "shape, size or purpose."
        ),
        (
            "Completing Patterns",
            "Red, blue, red, blue. "
            "The next colour in this pattern is red."
        ),
    ],

    # 24. ENVIRONMENTAL STUDIES

    "environmental-studies": [
        (
            "Water Around Us",
            "Water is found in rivers, lakes, rain "
            "and many other places."
        ),
        (
            "Clean Surroundings",
            "Place waste in suitable bins and keep "
            "shared spaces clean."
        ),
        (
            "Weather and Seasons",
            "Weather can be sunny, rainy, cloudy or windy. "
            "Weather conditions change over time."
        ),
        (
            "Saving Water",
            "Close taps when they are not needed "
            "and report leaking taps to an adult."
        ),
    ],

    # 25. BASIC PHYSICS

    "basic-physics": [
        (
            "Light and Shadows",
            "Light helps us see. A shadow forms "
            "when an object blocks light."
        ),
        (
            "Sound",
            "Sound is produced by vibrations. "
            "Different objects produce different sounds."
        ),
        (
            "Push and Pull",
            "A push or pull is a force that can change "
            "the motion of an object."
        ),
        (
            "Floating and Sinking",
            "Some objects float in water and others sink. "
            "This depends on their properties and shape."
        ),
    ],

    # 26. BASIC CHEMISTRY

    "basic-chemistry": [
        (
            "Solids",
            "A solid generally keeps its own shape. "
            "A book and a stone are examples."
        ),
        (
            "Liquids",
            "Liquids flow and take the shape of "
            "their containers."
        ),
        (
            "Gases",
            "Gases spread to fill available space. "
            "Air is a mixture of gases."
        ),
        (
            "Changes in Water",
            "Ice can melt into liquid water. "
            "Water can freeze into ice."
        ),
    ],

    # 27. GENERAL KNOWLEDGE

    "general-knowledge": [
        (
            "National Flag of India",
            "The Indian national flag has saffron, "
            "white and green bands with a blue Ashoka Chakra."
        ),
        (
            "National Symbols",
            "The tiger is India's national animal. "
            "The Indian peacock is its national bird."
        ),
        (
            "Common Occupations",
            "Teachers support learning. Doctors provide "
            "medical care. Farmers grow food."
        ),
        (
            "Types of Transport",
            "Buses, trains, bicycles, ships and aeroplanes "
            "help people travel."
        ),
    ],

    # 28. DRAWING AND PAINTING

    "drawing-and-painting": [
        (
            "Drawing Straight Lines",
            "Practise drawing horizontal, vertical "
            "and diagonal lines."
        ),
        (
            "Drawing Basic Shapes",
            "Draw circles, squares, triangles "
            "and rectangles."
        ),
        (
            "Colouring Pictures",
            "Choose colours and fill different "
            "parts of a picture."
        ),
        (
            "Creative Drawing",
            "Draw a familiar object, a garden "
            "or something from your imagination."
        ),
    ],

    # 29. KEYBOARD AND TYPING

    "keyboard-and-typing": [
        (
            "Alphabet Keys",
            "Find the letters A to Z on the keyboard."
        ),
        (
            "Number Keys",
            "Find the number keys from zero to nine."
        ),
        (
            "Space and Backspace",
            "The space bar inserts a space. Backspace "
            "usually removes the character before the cursor."
        ),
        (
            "Typing Simple Words",
            "Practise typing familiar words such as "
            "apple, book, school and your name."
        ),
    ],

    # 30. BASIC CODING

    "basic-coding": [
        (
            "What Is Coding",
            "Coding means writing instructions "
            "that a computer can follow."
        ),
        (
            "Sequence of Instructions",
            "A sequence is a set of instructions "
            "arranged in a particular order."
        ),
        (
            "Understanding Repetition",
            "A loop repeats instructions. "
            "For example, repeat a drawing action three times."
        ),
        (
            "Understanding Conditions",
            "A condition helps a program make a choice. "
            "For example, if an answer is correct, "
            "display a congratulatory message."
        ),
    ],
}


# ==========================================
# FIND EXISTING LESSON
# ==========================================

def find_existing_lesson(subject, title):

    lesson = Lesson.objects.filter(
        chapter__subject=subject,
        title__iexact=title
    ).first()

    if lesson:
        return lesson

    return Lesson.objects.filter(
        chapter__subject=subject,
        slug=slugify(title)
    ).first()


# ==========================================
# FIND EXISTING LOCAL IMAGE
# ==========================================

def find_image(subject_slug, title):

    folder = (
        FRONTEND
        / "assets"
        / "images"
        / "lessons"
        / subject_slug
    )

    if not folder.exists():
        return ""

    filename = slugify(title)

    for extension in [
        ".jpg",
        ".jpeg",
        ".png",
        ".webp"
    ]:

        image = folder / (
            filename + extension
        )

        if image.is_file():

            return image.relative_to(
                FRONTEND
            ).as_posix()

    return ""


# ==========================================
# CREATE OR REPAIR LESSON CONTENT
# ==========================================

def ensure_content(lesson, title, text, image):

    content = lesson.contents.order_by(
        "order", "id"
    ).first()

    if content is None:

        LessonContent.objects.create(
            lesson=lesson,
            content_type="text",
            title=title,
            text_english=text,
            image=image,
            image_alt=title if image else "",
            order=1
        )

        return True

    # Preserve existing translations and audio.
    # Repair only missing English text.

    if not lesson.contents.exclude(
        text_english=""
    ).exists():

        content.text_english = text

        content.save(
            update_fields=["text_english"]
        )

        return True

    return False


# ==========================================
# MAIN DATABASE IMPORT
# ==========================================

@transaction.atomic
def seed_lessons():

    created_lessons = 0
    existing_lessons = 0
    repaired_contents = 0
    missing_subjects = []
    images_connected = 0

    foundation = LearningLevel.objects.filter(
        name__iexact="Foundation"
    ).first()

    if foundation is None:

        foundation = LearningLevel.objects.order_by(
            "order"
        ).first()

    if foundation is None:

        raise RuntimeError(
            "No learning levels found. "
            "Run your original curriculum seed first."
        )

    for subject_slug, lessons in CURRICULUM.items():

        subject = Subject.objects.filter(
            slug=subject_slug
        ).first()

        if subject is None:

            missing_subjects.append(
                subject_slug
            )

            print(
                "MISSING SUBJECT:",
                subject_slug
            )

            continue

        print(
            "\nProcessing:",
            subject.name
        )

        chapter = None

        for title, text in lessons:

            image = find_image(
                subject_slug,
                title
            )

            existing = find_existing_lesson(
                subject,
                title
            )

            if existing:

                existing_lessons += 1

                repaired = ensure_content(
                    existing,
                    title,
                    text,
                    image
                )

                if repaired:

                    repaired_contents += 1

                    print(
                        "  Repaired:",
                        title
                    )

                else:

                    print(
                        "  Existing:",
                        title
                    )

                if image and not existing.thumbnail:

                    existing.thumbnail = image

                    existing.save(
                        update_fields=["thumbnail"]
                    )

                    images_connected += 1

                continue

            # Create the extra chapter only when needed.

            if chapter is None:

                chapter_order = (
                    subject.chapters.aggregate(
                        maximum=Max("order")
                    )["maximum"] or 0
                ) + 1

                chapter, _ = Chapter.objects.get_or_create(

                    subject=subject,

                    slug="essential-practical-learning",

                    defaults={

                        "title":
                            "Essential Practical Learning",

                        "description":
                            "Useful lessons for everyday learning.",

                        "level": foundation,

                        "icon": "📚",

                        "order": chapter_order,

                        "is_published": True,

                    }

                )

            lesson_order = (
                chapter.lessons.aggregate(
                    maximum=Max("order")
                )["maximum"] or 0
            ) + 1

            lesson = Lesson.objects.create(

                chapter=chapter,

                title=title,

                slug=slugify(title),

                description=text,

                learning_objective=(
                    "Understand and practise: " + title
                ),

                thumbnail=image,

                estimated_minutes=5,

                order=lesson_order,

                is_published=True,

            )

            LessonContent.objects.create(

                lesson=lesson,

                content_type="text",

                title=title,

                text_english=text,

                image=image,

                image_alt=title if image else "",

                order=1,

            )

            created_lessons += 1

            if image:

                images_connected += 1

            print(
                "  Created:",
                title
            )

    print("\n" + "=" * 50)

    print("MINDVERSE CURRICULUM UPDATE COMPLETE")

    print("=" * 50)

    print(
        "New lessons:",
        created_lessons
    )

    print(
        "Existing lessons preserved:",
        existing_lessons
    )

    print(
        "Missing content repaired:",
        repaired_contents
    )

    print(
        "Local images connected:",
        images_connected
    )

    print(
        "Total subjects:",
        Subject.objects.count()
    )

    print(
        "Total chapters:",
        Chapter.objects.count()
    )

    print(
        "Total lessons:",
        Lesson.objects.count()
    )

    print(
        "Published lessons:",
        Lesson.objects.filter(
            is_published=True
        ).count()
    )

    print(
        "Lessons without content:",
        Lesson.objects.filter(
            contents__isnull=True
        ).count()
    )

    print(
        "Missing subject records:",
        missing_subjects
    )

    print("=" * 50)


if __name__ == "__main__":

    seed_lessons()