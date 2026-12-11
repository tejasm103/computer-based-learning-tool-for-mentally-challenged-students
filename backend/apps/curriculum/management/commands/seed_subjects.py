
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from apps.curriculum.models import (
    Category,
    Subject,
    LearningLevel,
    LearningClass
)


CURRICULUM = [

    (
        "Academic Education",
        "📚",
        "#FAAA8D",
        [
            "English",
            "Kannada",
            "Hindi",
            "Mathematics",
            "Environmental Studies",
            "Social Studies",
            "General Knowledge",
            "History",
            "Geography",
            "Grammar"
        ]
    ),

    (
        "Science and Discovery",
        "🔬",
        "#50B2C0",
        [
            "Animals",
            "Birds",
            "Fruits",
            "Vegetables",
            "Plants and Trees",
            "Human Body",
            "Five Senses",
            "Solar System",
            "Basic Physics",
            "Basic Chemistry"
        ]
    ),

    (
        "Cognitive Development",
        "🧩",
        "#FAAA8D",
        [
            "Memory Training",
            "Attention and Focus",
            "Logical Thinking",
            "Problem Solving",
            "Pattern Recognition",
            "Object Recognition",
            "Visual Matching",
            "Decision Making"
        ]
    ),

    (
        "Daily Living Skills",
        "🏡",
        "#50B2C0",
        [
            "Personal Hygiene",
            "Daily Routines",
            "Healthy Habits",
            "Food and Nutrition",
            "Money Management",
            "Time Management",
            "Household Skills",
            "Independent Living"
        ]
    ),

    (
        "Creative Education",
        "🎨",
        "#FAAA8D",
        [
            "Colours",
            "Shapes",
            "Drawing and Painting",
            "Arts and Crafts",
            "Music and Sounds",
            "Storytelling",
            "Creative Thinking"
        ]
    ),

    (
        "Social and Emotional Learning",
        "🤝",
        "#50B2C0",
        [
            "Emotion Recognition",
            "Communication Skills",
            "Social Manners",
            "Friendship and Teamwork",
            "Self-expression",
            "Emotional Regulation"
        ]
    ),

    (
        "Digital and Technical Education",
        "💻",
        "#FAAA8D",
        [
            "Computer Basics",
            "Keyboard and Typing",
            "Digital Safety",
            "Basic Coding",
            "Digital Creativity",
            "Assistive Technology"
        ]
    ),

    (
        "Safety and Community Skills",
        "🚦",
        "#50B2C0",
        [
            "Road Safety",
            "Personal Safety",
            "Community Awareness",
            "Emergency Awareness",
            "Vocational Skills"
        ]
    )
]


ICONS = {
    "English": "🔤",
    "Kannada": "ಅ",
    "Hindi": "अ",
    "Mathematics": "🔢",
    "Animals": "🐘",
    "Birds": "🦜",
    "Fruits": "🍎",
    "Vegetables": "🥕",
    "Plants and Trees": "🌱",
    "Human Body": "🧍",
    "Solar System": "🪐",
    "Colours": "🎨",
    "Shapes": "🔷",
    "Personal Hygiene": "🧼",
    "Money Management": "💰",
    "Time Management": "🕒",
    "Computer Basics": "💻",
    "Basic Coding": "⌨️",
    "Road Safety": "🚦"
}


class Command(BaseCommand):

    help = "Create MindVerse learning curriculum"

    @transaction.atomic
    def handle(self, *args, **options):

        total = 0

        for category_order, item in enumerate(CURRICULUM):

            name, icon, color, subjects = item

            category, _ = Category.objects.get_or_create(
                slug=slugify(name),
                defaults={
                    "name": name,
                    "icon": icon,
                    "color": color,
                    "order": category_order
                }
            )

            for subject_order, subject_name in enumerate(subjects):

                slug = slugify(subject_name)

                Subject.objects.get_or_create(
                    slug=slug,
                    defaults={
                        "name": subject_name,
                        "category": category,
                        "description": (
                            f"Explore {subject_name} "
                            "at your own pace."
                        ),
                        "image": (
                            f"assets/images/subjects/{slug}.jpg"
                        ),
                        "icon": ICONS.get(subject_name, icon),
                        "order": subject_order,
                        "is_published": True
                    }
                )

                total += 1

        levels = [
            (
                "Foundation",
                "Recognition and exploration"
            ),
            (
                "Basic",
                "Simple concepts and guided practice"
            ),
            (
                "Intermediate",
                "Understanding and independent practice"
            ),
            (
                "Advanced",
                "Application and problem solving"
            ),
            (
                "Expert",
                "Extended learning and complex activities"
            )
        ]

        for order, item in enumerate(levels, start=1):

            name, description = item

            LearningLevel.objects.get_or_create(
                order=order,
                defaults={
                    "name": name,
                    "description": description
                }
            )

        for order in range(1, 13):

            LearningClass.objects.get_or_create(
                name=f"Class {order}",
                defaults={"order": order}
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Curriculum seeded: {total} subjects, "
                "8 categories, 5 levels and 12 classes."
            )
        )
