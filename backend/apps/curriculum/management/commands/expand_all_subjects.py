
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from apps.curriculum.models import (
    Subject,
    Chapter,
    LearningLevel,
)


LEVELS = [
    "Foundation",
    "Basic",
    "Intermediate",
    "Advanced",
    "Higher",
    "Expert",
]


CURRICULUM = {

    # ACADEMIC EDUCATION

    "kannada":
        "Varnamala|Kagunita|Word Building|"
        "Sentence Building|Reading|Communication",

    "hindi":
        "Varnamala|Matras|Barakhadi|"
        "Word Building|Reading|Communication",

    "mathematics":
        "Number Recognition|Counting and Comparing|"
        "Addition and Subtraction|Multiplication and Division|"
        "Money and Measurement|Practical Problem Solving",

    "environmental-studies":
        "Our Surroundings|Living Things|Natural Resources|"
        "Weather|Environment Protection|Sustainable Living",

    "social-studies":
        "Family|School|Community|Society|"
        "Citizenship|Social Responsibility",

    "general-knowledge":
        "Days and Months|National Symbols|Occupations|"
        "Countries|Festivals|General Awareness",

    "history":
        "Past and Present|Early Humans|Ancient Civilisations|"
        "Indian History|Independence|Historical Heritage",

    "geography":
        "Earth|Landforms|Water Bodies|Maps|"
        "India|World Geography",

    "grammar":
        "Naming Words|Pronouns|Verbs|Adjectives|"
        "Tenses|Sentence Grammar",


    # SCIENCE AND DISCOVERY

    "animals":
        "Animal Recognition|Domestic and Wild Animals|"
        "Animal Sounds|Animal Habitats|"
        "Animal Food Groups|Animal Conservation",

    "birds":
        "Bird Recognition|Bird Sounds|Bird Body Parts|"
        "Nests|Bird Habitats|Bird Protection",

    "fruits":
        "Fruit Recognition|Fruit Colours and Shapes|"
        "Fruit Matching|Fruit Seeds|"
        "Fruits in Everyday Life|Fruit Shopping",

    "vegetables":
        "Vegetable Recognition|Vegetable Colours|"
        "Plant Parts|Sorting Vegetables|"
        "Food Preparation Awareness|Vegetable Shopping",

    "plants-and-trees":
        "Plant Recognition|Plant Parts|Seeds|"
        "Plant Growth|Uses of Plants|Conservation",

    "human-body":
        "Body Parts|Body Functions|Organs|"
        "Movement|Body Care|Health Awareness",

    "five-senses":
        "Sight|Hearing|Smell|Taste|Touch|Sensory Awareness",

    "solar-system":
        "Sun|Moon|Planets|Day and Night|"
        "Earth and Space|Space Exploration",

    "basic-physics":
        "Movement|Force|Light|Sound|Energy|Everyday Physics",

    "basic-chemistry":
        "Materials|States of Matter|Mixtures|Dissolving|"
        "Physical Changes|Everyday Chemistry",


    # COGNITIVE DEVELOPMENT

    "memory-training":
        "Picture Memory|Object Memory|Sound Memory|"
        "Sequences|Recall|Daily Memory Skills",

    "attention-and-focus":
        "Visual Attention|Listening|Finding Objects|"
        "Following Instructions|Focus Practice|Everyday Attention",

    "logical-thinking":
        "Odd One Out|Sorting|Relationships|"
        "Cause and Effect|Puzzles|Logical Reasoning",

    "problem-solving":
        "Identify Problems|Simple Choices|Matching Solutions|"
        "Planning|Practical Problems|Independent Solutions",

    "pattern-recognition":
        "Colour Patterns|Shape Patterns|Number Patterns|"
        "Repeating Patterns|Missing Patterns|Pattern Creation",

    "object-recognition":
        "Familiar Objects|Household Objects|School Objects|"
        "Outdoor Objects|Object Functions|Everyday Recognition",

    "visual-matching":
        "Identical Pictures|Colour Matching|Shape Matching|"
        "Object Pairs|Related Objects|Matching Challenges",

    "decision-making":
        "Simple Choices|Preferences|Comparing Options|"
        "Safe Choices|Daily Decisions|Independent Decisions",


    # DAILY LIVING SKILLS

    "personal-hygiene":
        "Handwashing|Brushing Teeth|Bathing|"
        "Clean Clothes|Toilet Hygiene|Hygiene Routine",

    "daily-routines":
        "Morning Routine|School Routine|Meals|"
        "Afternoon Routine|Evening Routine|Planning Routines",

    "healthy-habits":
        "Cleanliness|Movement|Sleep|Hydration|"
        "Rest|Healthy Routines",

    "food-and-nutrition":
        "Food Recognition|Food Groups|Balanced Meals|"
        "Clean Food|Food Choices|Meal Planning",

    "money-management":
        "Coins|Notes|Money Values|Counting Money|"
        "Shopping|Budget Awareness",

    "time-management":
        "Clock Recognition|Hours|Minutes|Days|"
        "Schedules|Daily Planning",

    "household-skills":
        "Household Objects|Organising|Cleaning|"
        "Laundry Awareness|Kitchen Safety|Household Routines",

    "independent-living":
        "Personal Belongings|Dressing|Organisation|"
        "Communication|Everyday Choices|Independent Routines",


    # CREATIVE EDUCATION

    "colours":
        "Recognise Basic Colours|Colours Around Us|"
        "Colour Matching|Mixing Paint Colours|"
        "Light and Dark Colours|Creative Colour Patterns",

    "shapes":
        "Basic Shapes|Everyday Shapes|Shape Matching|"
        "Shape Sorting|3D Shapes|Shape Creation",

    "drawing-and-painting":
        "Lines|Shapes|Colouring|Object Drawing|"
        "Painting|Creative Artwork",

    "arts-and-crafts":
        "Paper Art|Folding|Collage|Pattern Art|"
        "Recycled Art|Creative Projects",

    "music-and-sounds":
        "Everyday Sounds|Animal Sounds|Instruments|"
        "Rhythm|Musical Patterns|Creative Music",

    "storytelling":
        "Picture Stories|Characters|Sequences|"
        "Simple Stories|Retelling|Story Creation",

    "creative-thinking":
        "Imagination|Object Ideas|Picture Ideas|"
        "Alternative Solutions|Creative Challenges|Personal Projects",


    # SOCIAL AND EMOTIONAL LEARNING

    "emotion-recognition":
        "Happiness|Sadness|Anger|Fear|"
        "Surprise|Understanding Feelings",

    "communication-skills":
        "Greetings|Listening|Expressing Needs|"
        "Asking Questions|Conversations|Everyday Communication",

    "social-manners":
        "Polite Words|Greetings|Taking Turns|"
        "Personal Space|Respect|Social Situations",

    "friendship-and-teamwork":
        "Friends|Sharing|Cooperation|Helping|"
        "Group Activities|Resolving Disagreements",

    "self-expression":
        "Preferences|Feelings|Choices|Interests|"
        "Creative Expression|Self Advocacy",

    "emotional-regulation":
        "Recognising Feelings|Taking Breaks|Calming Activities|"
        "Asking for Support|Coping Skills|Personal Strategies",


    # DIGITAL AND TECHNICAL EDUCATION

    "computer-basics":
        "Computer Parts|Mouse|Keyboard|Desktop|"
        "Files|Everyday Computer Use",

    "keyboard-and-typing":
        "Letter Keys|Number Keys|Space and Enter|"
        "Simple Words|Sentences|Typing Practice",

    "digital-safety":
        "Personal Information|Passwords|Trusted Websites|"
        "Online Communication|Reporting Problems|Safe Digital Habits",

    "basic-coding":
        "Instructions|Sequences|Patterns|Conditions|"
        "Loops|Simple Projects",

    "digital-creativity":
        "Digital Drawing|Colouring|Text|Pictures|"
        "Presentations|Creative Projects",

    "assistive-technology":
        "Accessibility Tools|Text to Speech|Speech to Text|"
        "Magnification|Communication Tools|Personal Settings",


    # SAFETY AND COMMUNITY SKILLS

    "road-safety":
        "Traffic Lights|Road Signs|Zebra Crossing|"
        "Pedestrian Safety|Bus Safety|Safe Travel",

    "personal-safety":
        "Personal Boundaries|Trusted Adults|Saying No|"
        "Asking for Help|Protecting Information|Safety Awareness",

    "community-awareness":
        "Community Places|Occupations|Public Services|"
        "Transport|Community Behaviour|Participation",

    "emergency-awareness":
        "Recognising Emergencies|Trusted Adults|Emergency Contacts|"
        "Fire Safety Awareness|Medical Help|Emergency Communication",

    "vocational-skills":
        "Everyday Tasks|Organisation|Communication|"
        "Workplace Awareness|Guided Practice|Career Exploration",

}


class Command(BaseCommand):

    help = "Create the MindVerse complete curriculum structure"

    @transaction.atomic
    def handle(self, *args, **options):

        created_count = 0
        existing_count = 0
        missing_subjects = []

        levels = []

        # Find the existing learning levels.

        for name in LEVELS:

            level = LearningLevel.objects.filter(
                name__iexact=name
            ).first()

            if level is None:

                highest = (
                    LearningLevel.objects
                    .order_by("-order")
                    .first()
                )

                next_order = (
                    highest.order + 1
                    if highest else 1
                )

                level = LearningLevel.objects.create(
                    name=name,
                    order=next_order
                )

            levels.append(level)

        # Create chapters without deleting existing content.

        for subject_slug, chapter_string in CURRICULUM.items():

            subject = Subject.objects.filter(
                slug=subject_slug
            ).first()

            if subject is None:

                missing_subjects.append(subject_slug)
                continue

            titles = chapter_string.split("|")

            if len(titles) != 6:

                raise ValueError(
                    f"Expected six chapters: {subject_slug}"
                )

            for index, title in enumerate(titles):

                chapter, created = Chapter.objects.get_or_create(

                    subject=subject,

                    slug=slugify(title),

                    defaults={

                        "title": title,

                        "level": levels[index],

                        "description":
                            f"Learn about {title} "
                            "at your own pace.",

                        "icon": subject.icon,

                        "order": index + 1,

                        # Keep empty chapters unpublished
                        # until genuine lessons are added.

                        "is_published": False,

                    }

                )

                if created:

                    created_count += 1

                else:

                    existing_count += 1

                self.stdout.write(
                    f"{subject.name}: {chapter.title}"
                )

        self.stdout.write(
            self.style.SUCCESS(
                "\nMINDVERSE CURRICULUM REPORT"
            )
        )

        self.stdout.write(
            f"New chapters: {created_count}"
        )

        self.stdout.write(
            f"Existing chapters preserved: {existing_count}"
        )

        self.stdout.write(
            f"Total subjects: {Subject.objects.count()}"
        )

        self.stdout.write(
            f"Total chapters: {Chapter.objects.count()}"
        )

        self.stdout.write(
            f"Published chapters: "
            f"{Chapter.objects.filter(is_published=True).count()}"
        )

        if missing_subjects:

            self.stdout.write(
                self.style.WARNING(
                    "Missing subjects: "
                    + ", ".join(missing_subjects)
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Curriculum structure created successfully."
            )
        )
