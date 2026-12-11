
import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from apps.curriculum.models import (
    Subject,
    Assignment,
    AssignmentQuestion,
)


DATA = {

    "english": (
        "Alphabet and Words",
        [
            ("Write the first five English letters.", "Start with A."),
            ("Write a word beginning with B.", "Think of a ball."),
            ("Write the name of a fruit.", "Apple is a fruit."),
            ("Write a simple greeting.", "Think of saying hello."),
            ("Write one simple sentence.", "I like apples."),
        ]
    ),

    "mathematics": (
        "Numbers and Counting",
        [
            ("Write numbers from 1 to 10.", "Start with 1."),
            ("What is 2 + 3?", "Count two and three objects."),
            ("What is 5 - 2?", "Take away two from five."),
            ("Which is bigger: 4 or 8?", "Compare the numbers."),
            ("How many days are in a week?", "Count Monday to Sunday."),
        ]
    ),

    "animals": (
        "Animals Around Us",
        [
            ("Name a domestic animal.", "Think of a dog."),
            ("Name a wild animal.", "Think of a lion."),
            ("Which animal has a long trunk?", "It is a large animal."),
            ("Which animal says meow?", "It is a common pet."),
            ("Name an animal that gives us milk.", "Think of a farm."),
        ]
    ),

    "fruits": (
        "Learn About Fruits",
        [
            ("Name a yellow fruit.", "Think of a banana."),
            ("Name a red fruit.", "Think of an apple."),
            ("Name a fruit with many small seeds.", "Think of a strawberry."),
            ("Write your favourite fruit.", "Choose any fruit."),
            ("Why should we wash fruits?", "Think about cleanliness."),
        ]
    ),

    "colours": (
        "Colours Around Us",
        [
            ("What colour is a ripe banana?", "Think of yellow."),
            ("What colour is fresh grass?", "Think of a garden."),
            ("Name a red object.", "Think of an apple."),
            ("Name a white object.", "Think of paper."),
            ("Write your favourite colour.", "Choose any colour."),
        ]
    ),

    "personal-hygiene": (
        "Healthy Hygiene Habits",
        [
            ("When should we wash our hands?", "Think of meals."),
            ("What do we use to brush our teeth?", "Think of a toothbrush."),
            ("Why should we wear clean clothes?", "Think about hygiene."),
            ("What should we use to wash our hands?", "Soap and water."),
            ("Where should we put rubbish?", "Think of a dustbin."),
        ]
    ),

}


for slug, (title, questions) in DATA.items():

    subject = Subject.objects.filter(
        slug=slug,
        is_published=True
    ).first()

    if not subject:

        print(f"Skipped: {slug}")

        continue

    assignment, created = (
        Assignment.objects.get_or_create(
            subject=subject,
            title=title,
            defaults={
                "description":
                    "Practise important everyday learning skills.",
                "is_published": True,
            }
        )
    )

    if not created:

        print(f"Already exists: {title}")

        continue

    for order, (question, hint) in enumerate(
        questions,
        start=1
    ):

        AssignmentQuestion.objects.create(
            assignment=assignment,
            question=question,
            hint=hint,
            marks=1,
            order=order
        )

    print(f"Created: {title}")

print("Sample assignments ready.")
