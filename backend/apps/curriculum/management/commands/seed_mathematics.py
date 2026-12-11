
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from apps.curriculum.models import (
    Subject,
    LearningLevel,
    Chapter,
    Lesson,
    LessonContent,
)


ROOT = Path(__file__).resolve().parents[5]

FRONTEND = ROOT / "frontend"

IMAGE_ROOT = FRONTEND / "assets/images/lessons"

LEVELS = [
    "Foundation",
    "Basic",
    "Intermediate",
    "Advanced",
    "Higher",
    "Expert",
]


def find_image(name):

    if not name:
        return ""

    for folder in [
        "mathematics",
        "english",
        "fruits",
        "animals",
        "kannada",
        "hindi",
    ]:

        path = IMAGE_ROOT / folder / f"{name}.jpg"

        if path.is_file():
            return path.relative_to(
                FRONTEND
            ).as_posix()

    return ""


def number_word(n):

    small = [
        "zero", "one", "two", "three",
        "four", "five", "six", "seven",
        "eight", "nine", "ten", "eleven",
        "twelve", "thirteen", "fourteen",
        "fifteen", "sixteen", "seventeen",
        "eighteen", "nineteen",
    ]

    tens = [
        "", "", "twenty", "thirty",
        "forty", "fifty", "sixty",
        "seventy", "eighty", "ninety",
    ]

    if n < 20:
        return small[n]

    if n == 100:
        return "one hundred"

    return tens[n // 10] + (
        "-" + small[n % 10]
        if n % 10 else ""
    )


class Command(BaseCommand):

    help = "Build the complete Mathematics Learning Lab"

    @transaction.atomic
    def handle(self, *args, **options):

        subject = Subject.objects.get(
            slug="mathematics"
        )

        subject.is_published = True
        subject.save(
            update_fields=["is_published"]
        )

        self.created = 0
        self.updated = 0
        self.missing = set()

        chapters = {}

        chapter_data = [
            (
                "Number Recognition",
                "number-recognition",
                "Learn numbers from zero to one hundred.",
                "🔢",
            ),
            (
                "Counting and Comparing",
                "counting-and-comparing",
                "Count and compare everyday objects.",
                "🍎",
            ),
            (
                "Addition and Subtraction",
                "addition-and-subtraction",
                "Learn to add and subtract.",
                "➕",
            ),
            (
                "Multiplication and Division",
                "multiplication-and-division",
                "Learn grouping, sharing and tables.",
                "✖️",
            ),
            (
                "Money and Measurement",
                "money-and-measurement",
                "Explore money, time and measurements.",
                "🪙",
            ),
            (
                "Practical Problem Solving",
                "practical-problem-solving",
                "Apply mathematics in everyday life.",
                "🛒",
            ),
        ]

        for index, data in enumerate(
            chapter_data, start=1
        ):

            title, slug, description, icon = data

            level = LearningLevel.objects.get(
                name__iexact=LEVELS[index - 1]
            )

            chapter, _ = Chapter.objects.get_or_create(
                subject=subject,
                slug=slug,
                defaults={
                    "title": title,
                    "level": level,
                    "description": description,
                    "icon": icon,
                    "order": index,
                    "is_published": True,
                }
            )

            chapter.is_published = True
            chapter.save(
                update_fields=["is_published"]
            )

            chapters[index] = chapter

        # LEVEL 1: NUMBER RECOGNITION

        for number in range(101):

            word = number_word(number)

            image = (
                f"number-{number}"
                if number <= 10 else ""
            )

            self.add_lesson(
                chapters[1],
                f"Number {number}",
                f"number-{number}",
                (
                    f"This is the number {number}. "
                    f"We say {word}. "
                    f"Practice reading and writing {number}."
                ),
                image,
                number + 1,
            )

        # LEVEL 2: COUNTING AND COMPARING

        basic = [
            (
                "Counting Apples",
                "Count the apples one by one.",
                "apple",
            ),
            (
                "Counting Bananas",
                "Count each banana carefully.",
                "banana",
            ),
            (
                "Counting Pencils",
                "Count the pencils on your desk.",
                "pencils",
            ),
            (
                "Counting Books",
                "Count the books in your school bag.",
                "books",
            ),
            (
                "Counting Coins",
                "Count each coin separately.",
                "coins",
            ),
            (
                "More and Less",
                "Compare two groups of objects.",
                "apple",
            ),
            (
                "Equal Groups",
                "Equal groups have the same number of objects.",
                "cups",
            ),
            (
                "Bigger Numbers",
                "Eight is greater than five.",
                "",
            ),
            (
                "Smaller Numbers",
                "Three is less than seven.",
                "",
            ),
            (
                "Ascending Order",
                "Arrange numbers from smallest to largest.",
                "",
            ),
            (
                "Descending Order",
                "Arrange numbers from largest to smallest.",
                "",
            ),
            (
                "Missing Numbers",
                "One, two, blank, four. The missing number is three.",
                "",
            ),
            (
                "Odd Numbers",
                "One, three, five, seven and nine are odd numbers.",
                "",
            ),
            (
                "Even Numbers",
                "Two, four, six, eight and ten are even numbers.",
                "",
            ),
            (
                "Number Sequence",
                "Practice counting forward and backward.",
                "",
            ),
        ]

        self.add_group(chapters[2], basic)

        # LEVEL 3: ADDITION AND SUBTRACTION

        for n in range(1, 11):

            self.add_lesson(
                chapters[3],
                f"Addition Practice {n}",
                f"addition-practice-{n}",
                (
                    f"{n} plus {n} equals {n + n}. "
                    f"Use two groups of {n} objects. "
                    f"Count all the objects together."
                ),
                "apple",
                n,
            )

            self.add_lesson(
                chapters[3],
                f"Subtraction Practice {n}",
                f"subtraction-practice-{n}",
                (
                    f"{n * 2} minus {n} equals {n}. "
                    f"Start with {n * 2} objects. "
                    f"Remove {n} objects. "
                    f"Count the remaining objects."
                ),
                "pencils",
                n + 10,
            )

        # LEVEL 4: MULTIPLICATION AND DIVISION

        for table in range(1, 21):

            lines = [
                f"{table} times {n} equals {table * n}."
                for n in range(1, 11)
            ]

            self.add_lesson(
                chapters[4],
                f"Multiplication Table of {table}",
                f"table-{table}",
                "\n".join(lines),
                "",
                table,
            )

        for n in range(1, 11):

            self.add_lesson(
                chapters[4],
                f"Division Practice {n}",
                f"division-practice-{n}",
                (
                    f"Share {n * 2} apples equally "
                    f"between two people. "
                    f"Each person receives {n} apples. "
                    f"{n * 2} divided by two equals {n}."
                ),
                "apple",
                20 + n,
            )

        # LEVEL 5: MONEY AND MEASUREMENT

        higher = [
            ("One Rupee", "Recognise a one rupee coin.", "coin-1"),
            ("Two Rupees", "Recognise a two rupee coin.", "coin-2"),
            ("Five Rupees", "Recognise a five rupee coin.", "coin-5"),
            ("Ten Rupees", "Recognise a ten rupee coin.", "coin-10"),
            ("Ten Rupee Note", "Recognise a ten rupee note.", "note-10"),
            ("Twenty Rupees", "Recognise a twenty rupee note.", "note-20"),
            ("Fifty Rupees", "Recognise a fifty rupee note.", "note-50"),
            ("Hundred Rupees", "Recognise a hundred rupee note.", "note-100"),
            ("Counting Money", "Add the values of coins.", "coins"),
            ("Reading a Clock", "A clock helps us know the time.", "clock"),
            ("Hours", "There are twenty-four hours in a day.", "clock"),
            ("Minutes", "Sixty minutes make one hour.", "clock"),
            ("Seconds", "Sixty seconds make one minute.", "clock"),
            ("Days", "There are seven days in a week.", "calendar"),
            ("Months", "There are twelve months in a year.", "calendar"),
            ("Calendar", "A calendar shows days and dates.", "calendar"),
            ("Length", "Use a ruler to measure length.", "ruler"),
            ("Centimetres", "One hundred centimetres make one metre.", "ruler"),
            ("Metres", "Measure longer objects using metres.", "measuring-tape"),
            ("Weight", "A weighing scale measures mass.", "weighing-scale"),
            ("Grams", "Small masses can be measured in grams.", "weighing-scale"),
            ("Kilograms", "One kilogram equals one thousand grams.", "weighing-scale"),
            ("Capacity", "Capacity tells us how much a container can hold.", "measuring-jug"),
            ("Litres", "One litre equals one thousand millilitres.", "measuring-jug"),
            ("Temperature", "A thermometer measures temperature.", "thermometer"),
        ]

        self.add_group(chapters[5], higher)

        # LEVEL 6: PRACTICAL MATHEMATICS

        expert = [
            (
                "Fruit Shopping",
                "An apple costs ten rupees. Two apples cost twenty rupees.",
                "fruit-shop",
            ),
            (
                "Vegetable Shopping",
                "Tomatoes cost twenty rupees. Potatoes cost thirty rupees. The total is fifty rupees.",
                "vegetable-shop",
            ),
            (
                "Finding Change",
                "Pay fifty rupees for an item costing thirty rupees. Your change is twenty rupees.",
                "coins",
            ),
            (
                "School Supplies",
                "Three pencils cost five rupees each. The total cost is fifteen rupees.",
                "pencils",
            ),
            (
                "Sharing Food",
                "Share six oranges equally between three people. Each receives two oranges.",
                "orange",
            ),
            (
                "Half",
                "Divide a whole object into two equal parts. Each part is one half.",
                "half-apple",
            ),
            (
                "Quarter",
                "Divide a whole object into four equal parts. Each part is one quarter.",
                "pizza",
            ),
            (
                "Fractions",
                "Fractions describe equal parts of a whole.",
                "pizza",
            ),
            (
                "Bus Fare",
                "A bus ticket costs twenty rupees. Two tickets cost forty rupees.",
                "bus",
            ),
            (
                "Daily Schedule",
                "School starts at nine in the morning. Use a clock to understand your schedule.",
                "clock",
            ),
            (
                "Measuring Water",
                "Two containers of one litre each hold two litres together.",
                "measuring-jug",
            ),
            (
                "Measuring Objects",
                "Measure a pencil using a ruler.",
                "ruler",
            ),
            (
                "Saving Money",
                "Saving ten rupees each day for five days gives fifty rupees.",
                "piggy-bank",
            ),
            (
                "Simple Budget",
                "You have one hundred rupees. Spend forty rupees and sixty rupees remain.",
                "shopping-basket",
            ),
            (
                "Everyday Mathematics",
                "Use counting, money, time and measurements in daily life.",
                "shopping-basket",
            ),
        ]

        self.add_group(chapters[6], expert)

        self.stdout.write("\n" + "=" * 45)
        self.stdout.write("MATHEMATICS LEARNING LAB REPORT")
        self.stdout.write("=" * 45)

        self.stdout.write(f"Created: {self.created}")
        self.stdout.write(f"Updated: {self.updated}")
        self.stdout.write(
            f"Missing images: {len(self.missing)}"
        )

        for name in sorted(self.missing):
            self.stdout.write(name)

    def add_group(self, chapter, lessons):

        for order, data in enumerate(
            lessons, start=1
        ):

            title, text, image = data

            self.add_lesson(
                chapter,
                title,
                slugify(title),
                text,
                image,
                order,
            )

    def add_lesson(
        self,
        chapter,
        title,
        slug,
        text,
        image_name,
        order,
    ):

        image = find_image(image_name)

        if image_name and not image:
            self.missing.add(f"{image_name}.jpg")

        lesson, created = Lesson.objects.get_or_create(
            chapter=chapter,
            slug=slug,
            defaults={
                "title": title,
                "description": text,
                "learning_objective": text,
                "estimated_minutes": 5,
                "order": order,
                "is_published": True,
            }
        )

        lesson.is_published = True

        if image:
            lesson.thumbnail = image

        lesson.save()

        content, _ = LessonContent.objects.get_or_create(
            lesson=lesson,
            content_type="text",
            order=1,
            defaults={
                "title": title,
                "text_english": text,
            }
        )

        if not content.text_english:
            content.text_english = text

        if image:
            content.image = image
            content.image_alt = title

        content.save()

        if created:
            self.created += 1
        else:
            self.updated += 1

        self.stdout.write(
            self.style.SUCCESS(f"Ready: {title}")
        )
