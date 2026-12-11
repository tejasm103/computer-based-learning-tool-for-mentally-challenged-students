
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

LEVELS = [
    "Foundation",
    "Basic",
    "Intermediate",
    "Advanced",
    "Higher",
    "Expert",
]


# Each entry contains:
# Lesson title | Educational explanation
#
# Six entries per subject, in learning-level order.

CURRICULUM = {

    # ========================================
    # ACADEMIC EDUCATION
    # ========================================

    "environmental-studies": """
Our Surroundings|Look around your home and school. Identify trees, buildings, roads and people.
Living Things|Plants, animals and people are living things. They need resources to survive.
Natural Resources|Water, air and soil are natural resources that support life.
Weather|Weather can be sunny, cloudy, rainy or windy. Observe today's weather.
Protecting Nature|Keep surroundings clean and put waste in suitable bins.
Sustainable Living|Save water, reuse materials and switch off unused lights.
""",

    "social-studies": """
My Family|A family can include people who care for and support one another.
My School|A school is a place where students learn and practise new skills.
My Community|A community includes people living or working in the same area.
Helping Others|We can help others by listening, sharing and offering appropriate support.
Citizenship|Citizens have rights and responsibilities in their community.
Community Project|Plan a small activity with your teacher to improve your classroom.
""",

    "general-knowledge": """
Days of the Week|There are seven days in a week. Name each day in order.
Months of the Year|There are twelve months in a year. Find your birthday month.
National Symbols|India's national flag has saffron, white and green bands with the Ashoka Chakra.
Occupations|Teachers educate students, farmers grow crops and doctors provide medical care.
Countries|India is a country in Asia. Different countries have different cultures.
General Awareness|Observe your surroundings and discuss something new you learned today.
""",

    "history": """
Past and Present|The past means events that have already happened. The present means now.
Early Humans|Early humans learned to make tools and find food and shelter.
Ancient Civilisations|Ancient communities developed settlements, farming and systems of trade.
Indian History|India has a long history of kingdoms, cultures and traditions.
Independence Day|India became independent on 15 August 1947.
Historical Heritage|Historical buildings and objects help us understand earlier generations.
""",

    "geography": """
Our Earth|Earth is the planet where we live.
Landforms|Mountains, hills and plains are different types of landforms.
Water Bodies|Rivers, lakes, seas and oceans contain water.
Understanding Maps|Maps represent places and help us understand where things are located.
India|India contains states and union territories with diverse landscapes.
World Geography|Explore the seven continents using a world map.
""",

    "grammar": """
Naming Words|A noun names a person, place, animal, thing or idea.
Pronouns|Words such as I, you, he, she and they can replace nouns.
Action Words|Verbs describe actions or states. Run, read and write are action verbs.
Describing Words|Adjectives describe nouns. Red, soft and large are examples.
Tenses|Verbs can show whether something happens in the past, present or future.
Sentence Building|Create a complete sentence using a subject and a verb.
""",

    # ========================================
    # SCIENCE AND NATURE
    # ========================================

    "animals": """
Recognising Animals|Identify familiar animals such as dogs, cats and cows.
Domestic and Wild Animals|Domestic animals live under human care. Wild animals live in natural environments.
Animal Sounds|Dogs bark, cats meow and cows moo.
Animal Habitats|Animals live in different habitats such as forests, grasslands and oceans.
Animal Food|Some animals eat plants, some eat other animals and some eat both.
Animal Conservation|Protect animal habitats and observe wild animals from a safe distance.
""",

    "birds": """
Recognising Birds|Identify familiar birds such as parrots, pigeons and sparrows.
Bird Sounds|Different birds make different calls and songs.
Bird Body Parts|Birds have feathers, beaks, wings and two legs.
Bird Nests|Many birds build nests to protect their eggs and young.
Bird Habitats|Birds live in forests, wetlands, grasslands and urban areas.
Protecting Birds|Keep natural habitats clean and avoid disturbing nests.
""",

    "fruits": """
Recognising Fruits|Identify apples, bananas, mangoes and oranges.
Fruit Colours|Fruits can have different colours depending on their variety and ripeness.
Fruit Shapes|Compare round oranges, long bananas and oval mangoes.
Fruit Seeds|Many fruits contain seeds that can grow into new plants.
Fruit in Daily Life|Wash suitable fruits before eating them.
Fruit Shopping|Practise choosing fruits and calculating their total cost.
""",

    "vegetables": """
Recognising Vegetables|Identify carrots, potatoes, tomatoes and onions.
Vegetable Colours|Vegetables can be green, orange, purple, white and other colours.
Plant Parts|We eat different plant parts, including roots, leaves and stems.
Sorting Vegetables|Group vegetables according to colour, shape or plant part.
Preparing Vegetables|Wash vegetables and ask an adult for help with kitchen tools.
Vegetable Shopping|Make a simple shopping list and compare prices.
""",

    "plants-and-trees": """
Recognising Plants|Plants grow in many shapes and sizes.
Parts of a Plant|Roots, stems and leaves perform different functions.
Seeds|Many plants begin their life as seeds.
Plant Growth|Most plants need water, light and suitable growing conditions.
Uses of Plants|Plants provide food, materials and habitats for animals.
Plant Conservation|Care for plants and protect natural vegetation.
""",

    "human-body": """
Body Parts|Identify the head, hands, arms, legs and feet.
Body Functions|Different body parts help us move, sense and perform activities.
Internal Organs|The heart pumps blood and the lungs help us breathe.
Body Movement|Muscles, bones and joints work together to help us move.
Body Care|Regular hygiene, suitable food, sleep and rest support health.
Health Awareness|Tell a trusted adult when you feel unwell or uncomfortable.
""",

    "five-senses": """
Sight|Our eyes help us see colours, shapes and objects.
Hearing|Our ears help us hear sounds.
Smell|Our nose helps us recognise different smells.
Taste|Our tongue helps us experience different tastes.
Touch|Our skin helps us sense textures, pressure and temperature.
Sensory Awareness|Different people experience sensory information differently. Ask for support when needed.
""",

    "solar-system": """
The Sun|The Sun is a star that provides Earth with light and energy.
The Moon|The Moon is Earth's natural satellite.
Planets|Eight planets orbit the Sun.
Day and Night|Earth's rotation causes day and night.
Earth in Space|Earth travels around the Sun approximately once every year.
Space Exploration|Scientists use telescopes and spacecraft to study space.
""",

    "basic-physics": """
Movement|An object moves when its position changes.
Force|A force is a push or a pull.
Light|Light allows us to see objects.
Sound|Sound is produced by vibrations.
Energy|Energy enables changes and activities to occur.
Everyday Physics|Observe how a rolling ball changes speed on different surfaces.
""",

    "basic-chemistry": """
Materials|Objects can be made from wood, metal, glass, plastic and other materials.
States of Matter|Solid, liquid and gas are common states of matter.
Mixtures|A mixture contains two or more substances combined physically.
Dissolving|Some substances, such as sugar, dissolve in water.
Physical Changes|Melting ice changes its state without creating a different substance.
Everyday Chemistry|Observe safe examples of materials changing during everyday activities with a teacher.
""",

    # ========================================
    # COGNITIVE DEVELOPMENT
    # ========================================

    "memory-training": """
Picture Memory|Look at three pictures and try to remember them.
Object Memory|Observe familiar objects and identify which one is missing.
Sound Memory|Listen to familiar sounds and remember their order.
Sequence Memory|Remember a short sequence of colours.
Recall Practice|Describe something you learned earlier today.
Daily Memory Skills|Use a checklist to remember everyday tasks.
""",

    "attention-and-focus": """
Visual Attention|Find a selected picture among several pictures.
Listening Practice|Listen to one short instruction at a time.
Finding Objects|Locate a familiar object in a picture.
Following Instructions|Complete two simple instructions in order.
Focus Practice|Work on a short activity and take breaks when needed.
Everyday Attention|Choose a comfortable place to complete a learning task.
""",

    "logical-thinking": """
Odd One Out|Find the object that belongs to a different category.
Sorting|Arrange objects according to their shared features.
Relationships|Match objects that are commonly used together.
Cause and Effect|Discuss how one event can lead to another event.
Simple Puzzles|Arrange puzzle pieces to complete a picture.
Logical Reasoning|Explain why you selected a particular answer.
""",

    "problem-solving": """
Recognising Problems|Identify what is making a task difficult.
Simple Choices|Choose between two suitable solutions.
Matching Solutions|Match a familiar problem with a helpful solution.
Planning Steps|Break a task into small steps.
Practical Problems|Practise finding a missing classroom object.
Independent Solutions|Try a suitable solution and ask for help when needed.
""",

    "pattern-recognition": """
Colour Patterns|Continue a repeating red and blue pattern.
Shape Patterns|Continue a circle and square pattern.
Number Patterns|Identify the next number in a simple sequence.
Repeating Patterns|Find the part of a pattern that repeats.
Missing Patterns|Identify the missing item in a sequence.
Pattern Creation|Create your own pattern using colours or shapes.
""",

    "object-recognition": """
Familiar Objects|Identify a cup, chair, bag and book.
Household Objects|Recognise objects commonly found at home.
School Objects|Identify pencils, notebooks and school bags.
Outdoor Objects|Recognise trees, benches and road signs.
Object Functions|Match an object with its purpose.
Everyday Recognition|Choose the appropriate object for a familiar task.
""",

    "visual-matching": """
Identical Pictures|Match two identical pictures.
Colour Matching|Match objects with the same colour.
Shape Matching|Match objects with the same shape.
Object Pairs|Match related pairs such as shoes and socks.
Related Objects|Match objects that are used together.
Matching Challenges|Match objects using more than one feature.
""",

    "decision-making": """
Making Choices|Choose between two suitable activities.
Personal Preferences|Identify something you enjoy.
Comparing Options|Compare two choices and their differences.
Safe Choices|Ask a trusted adult when you are unsure about safety.
Daily Decisions|Choose suitable materials for a classroom activity.
Independent Decisions|Explain your choice and ask for support when necessary.
""",

    # ========================================
    # INDEPENDENT LIVING
    # ========================================

    "personal-hygiene": """
Handwashing|Wash hands with soap and clean water for at least twenty seconds.
Brushing Teeth|Brush your teeth twice daily using suitable toothpaste.
Bathing|Wash your body regularly and use a clean towel.
Clean Clothes|Choose clean clothes and place used clothes in a laundry basket.
Toilet Hygiene|Use the toilet appropriately and wash your hands afterwards.
Hygiene Routine|Create a picture checklist of your daily hygiene activities.
""",

    "daily-routines": """
Morning Routine|Wake up, freshen up and prepare for the day.
School Routine|Pack your learning materials and follow your school schedule.
Meal Routine|Wash your hands and eat meals in a comfortable place.
Afternoon Routine|Balance learning activities with recreation and rest.
Evening Routine|Prepare your belongings and relax before bedtime.
Planning Routines|Create a visual schedule for your daily activities.
""",

    "independent-living": """
Personal Belongings|Recognise and organise your own belongings.
Dressing|Choose comfortable clothes suitable for the weather.
Organisation|Keep frequently used objects in familiar places.
Expressing Needs|Communicate when you need assistance.
Everyday Choices|Make suitable choices during daily activities.
Independent Routines|Practise familiar tasks with the support you need.
""",

    "money-management": """
Recognising Coins|Identify familiar Indian coins.
Recognising Notes|Identify different Indian currency denominations.
Money Values|Compare the values of coins and notes.
Counting Money|Add the values of small groups of coins.
Shopping Practice|Calculate the total cost of selected items.
Budget Awareness|Plan how to use a small imaginary budget.
""",

    "time-management": """
Recognising Clocks|A clock helps us understand the time.
Hours|A day contains twenty-four hours.
Minutes|One hour contains sixty minutes.
Days|A week contains seven days.
Schedules|A schedule shows when activities happen.
Daily Planning|Arrange daily activities in a suitable order.
""",

    "healthy-habits": """
Cleanliness|Keep your hands and personal belongings clean.
Movement|Enjoy suitable physical activities with rest when needed.
Sleep|Regular sleep helps your body and mind recover.
Hydration|Drink water regularly throughout the day.
Rest|Take breaks when you feel tired or overwhelmed.
Healthy Routines|Create a balanced routine including meals, rest and enjoyable activities.
""",

    "food-and-nutrition": """
Recognising Food|Identify familiar foods such as rice, vegetables and fruits.
Food Groups|Different foods provide different nutrients.
Balanced Meals|Enjoy a variety of suitable foods as part of regular meals.
Food Cleanliness|Wash hands before handling food.
Food Choices|Choose foods that suit your needs and any allergies.
Meal Planning|Plan a varied meal with help from a caregiver or teacher.
""",

    "household-skills": """
Household Objects|Identify common objects used at home.
Organising|Place belongings in their appropriate locations.
Cleaning|Practise tidying your own learning space.
Laundry Awareness|Separate clean clothes from used clothes.
Kitchen Safety|Ask an adult for help with hot surfaces and sharp tools.
Household Routines|Use a checklist to complete suitable household tasks.
""",

    "colours": """
Basic Colours|Recognise red, blue, yellow and green.
Colours Around Us|Identify colours in familiar objects.
Colour Matching|Match objects with the same colour.
Mixing Paint|Mix suitable paints and observe the resulting colours.
Light and Dark Colours|Compare lighter and darker shades of a colour.
Creative Colour Patterns|Create a repeating pattern using your chosen colours.
""",

    "shapes": """
Basic Shapes|Recognise circles, squares and triangles.
Everyday Shapes|Find shapes in familiar objects.
Shape Matching|Match identical shapes.
Shape Sorting|Sort shapes by their features.
Three Dimensional Shapes|Recognise cubes, spheres and cylinders.
Shape Creation|Combine simple shapes to create a picture.
""",

    # ========================================
    # EMOTIONAL AND SOCIAL DEVELOPMENT
    # ========================================

    "emotion-recognition": """
Happiness|Happiness can be experienced when we enjoy something.
Sadness|Sadness is a feeling that can occur during difficult experiences.
Anger|Anger is a feeling that can occur when something seems unfair or frustrating.
Fear|Fear can occur when something feels uncertain or unsafe.
Surprise|Surprise happens when something unexpected occurs.
Understanding Feelings|People express feelings differently. Ask respectfully instead of guessing.
""",

    "communication-skills": """
Greetings|Practise saying hello or using a preferred greeting.
Listening|Give others time to communicate.
Expressing Needs|Use words, gestures or pictures to express what you need.
Asking Questions|Practise asking a simple question.
Conversations|Take turns communicating with another person.
Everyday Communication|Practise asking for information or assistance.
""",

    "social-manners": """
Polite Words|Practise using please and thank you when appropriate.
Greetings|Choose a comfortable way to greet someone.
Taking Turns|Allow each person a turn during a shared activity.
Personal Space|Respect other people's personal boundaries.
Respect|Treat people kindly even when their preferences differ.
Social Situations|Practise respectful communication in everyday situations.
""",

    "friendship-and-teamwork": """
Friendship|Friends can share interests and support each other.
Sharing|Practise sharing suitable materials when everyone agrees.
Cooperation|Work together to complete a simple activity.
Helping Others|Ask whether someone would like help.
Group Activities|Choose a comfortable role in a group project.
Resolving Disagreements|Communicate respectfully and ask a trusted adult for support when needed.
""",

    "self-expression": """
My Preferences|Identify activities and objects you like.
My Feelings|Express feelings using words, pictures or gestures.
Making Choices|Communicate your preferred option.
My Interests|Share something you enjoy learning about.
Creative Expression|Use art, music or storytelling to express an idea.
Self Advocacy|Practise communicating your needs and asking for appropriate support.
""",

    "emotional-regulation": """
Recognising Feelings|Notice and name a feeling when you can.
Taking Breaks|Request a break when an activity feels overwhelming.
Calming Activities|Choose a comfortable quiet activity.
Asking for Support|Tell a trusted person when you need assistance.
Managing Frustration|Try a different approach or take a break from a difficult task.
Personal Strategies|Create a list of supportive activities that work for you.
""",

    # ========================================
    # CREATIVE EDUCATION
    # ========================================

    "arts-and-crafts": """
Paper Art|Create a picture using coloured paper.
Paper Folding|Practise folding paper into simple shapes.
Collage|Arrange pictures and paper pieces into an artwork.
Pattern Art|Create a design using repeated shapes.
Recycled Art|Use clean reusable materials to make artwork.
Creative Project|Plan and complete a craft with suitable support.
""",

    "drawing-and-painting": """
Drawing Lines|Practise drawing straight and curved lines.
Drawing Shapes|Draw circles, squares and triangles.
Colouring|Choose colours for a simple picture.
Object Drawing|Draw a familiar object.
Painting|Explore colours using suitable paints.
Creative Artwork|Create an original picture about something you enjoy.
""",

    "music-and-sounds": """
Everyday Sounds|Identify familiar sounds from your surroundings.
Animal Sounds|Match animal sounds with animal pictures.
Musical Instruments|Recognise instruments such as drums and flutes.
Rhythm|Repeat a comfortable clapping pattern.
Musical Patterns|Create a short repeating rhythm.
Creative Music|Create an original sequence of sounds.
""",

    "storytelling": """
Picture Stories|Look at a picture and describe what you notice.
Characters|Identify the people or animals in a story.
Story Sequences|Arrange story pictures in order.
Simple Stories|Describe a beginning, middle and ending.
Retelling|Retell a familiar story in your own words.
Story Creation|Create an original story using pictures or words.
""",

    "creative-thinking": """
Imagination|Imagine a new use for a familiar object.
Object Ideas|Suggest different ways to arrange classroom materials.
Picture Ideas|Create different pictures using the same shapes.
Alternative Solutions|Think of more than one suitable solution to a problem.
Creative Challenges|Design a simple imaginary object.
Personal Project|Plan and share a creative project of your choice.
""",

    "digital-creativity": """
Digital Drawing|Use a drawing application to create simple lines.
Digital Colouring|Fill shapes using digital colours.
Digital Text|Add a short title to a digital picture.
Using Pictures|Arrange suitable pictures in a document.
Presentations|Create a simple slide about a familiar topic.
Creative Project|Combine text and original pictures into a digital project.
""",

    # ========================================
    # COMPUTER AND TECHNOLOGY
    # ========================================

    "computer-basics": """
Computer Parts|Identify the monitor, keyboard and mouse.
Mouse Practice|Practise moving the pointer and selecting an item.
Keyboard Practice|Find letters and numbers on the keyboard.
Desktop|Recognise icons and open an approved application.
Files and Folders|Understand how files can be organised in folders.
Computer Use|Complete a simple digital learning activity.
""",

    "keyboard-and-typing": """
Letter Keys|Find the alphabet keys on a keyboard.
Number Keys|Find and type the digits zero to nine.
Space and Enter|Use Space to separate words and Enter to begin a new line.
Simple Words|Practise typing familiar words.
Sentences|Type a short sentence at a comfortable pace.
Typing Practice|Practise accuracy without pressure to type quickly.
""",

    "basic-coding": """
Instructions|A computer program contains instructions.
Sequences|Arrange instructions in the correct order.
Patterns|Recognise repeated instructions.
Conditions|A condition allows a program to choose between actions.
Loops|A loop repeats instructions.
Simple Project|Create a small program that displays a greeting.
""",

    "digital-safety": """
Personal Information|Keep private information such as passwords and addresses protected.
Passwords|Use strong passwords and ask a trusted adult for help managing them.
Trusted Websites|Use websites approved by your teacher or caregiver.
Online Communication|Communicate respectfully and avoid sharing private details with strangers.
Reporting Problems|Tell a trusted adult about uncomfortable online experiences.
Safe Digital Habits|Review privacy settings and use technology responsibly.
""",

    "assistive-technology": """
Accessibility Tools|Accessibility tools help people use technology in different ways.
Text to Speech|Text to speech reads written information aloud.
Speech to Text|Speech to text converts spoken words into written text.
Magnification|Magnification makes content larger on a screen.
Communication Tools|Pictures and communication devices can help people express themselves.
Personal Settings|Choose accessibility settings that suit your learning preferences.
""",

    "vocational-skills": """
Everyday Tasks|Practise completing a familiar task.
Organisation|Arrange materials before beginning an activity.
Communication|Practise asking for instructions and assistance.
Workplace Awareness|Learn about different types of workplaces.
Guided Practice|Complete a suitable task with guidance.
Career Exploration|Explore occupations that match your interests and abilities.
""",

    # ========================================
    # SAFETY AND COMMUNITY
    # ========================================

    "road-safety": """
Traffic Lights|Red means stop. Green permits movement when it is safe. Yellow warns of a signal change.
Road Signs|Road signs communicate important traffic information.
Zebra Crossing|Use designated crossings and check traffic with appropriate support.
Pedestrian Safety|Use footpaths where available and stay aware of traffic.
Bus Safety|Wait in a safe place and board only when the bus has stopped.
Safe Travel|Plan a familiar journey with a trusted adult.
""",

    "personal-safety": """
Personal Boundaries|You can communicate when you do not want physical contact.
Trusted Adults|Identify trusted adults who can provide help.
Saying No|Practise saying no to unwanted or uncomfortable requests.
Asking for Help|Tell a trusted adult when something feels unsafe.
Protecting Information|Keep private personal information protected.
Safety Awareness|Practise identifying safe sources of assistance.
""",

    "community-awareness": """
Community Places|Recognise schools, hospitals, libraries and parks.
Occupations|Learn how different workers support the community.
Public Services|Public services help communities meet everyday needs.
Transport|Recognise buses, trains and other transport options.
Community Behaviour|Respect shared spaces and other people's needs.
Community Participation|Join a suitable community activity with appropriate support.
""",

    "emergency-awareness": """
Recognising Emergencies|An emergency is a situation requiring urgent assistance.
Trusted Adults|Find a trusted adult when urgent help is needed.
Emergency Contacts|India's integrated emergency number is 112.
Fire Safety|Move away from danger and follow adult or emergency responder instructions.
Medical Help|Tell a trusted adult when someone needs urgent medical assistance.
Emergency Communication|Practise explaining your location and need for help using a safe classroom simulation.
""",

}


class Command(BaseCommand):

    help = "Expand the MindVerse curriculum safely."

    def find_image(self, subject, title):

        image_root = (
            FRONTEND
            / "assets"
            / "images"
            / "lessons"
            / subject.slug
        )

        filename = slugify(title)

        for extension in (".jpg", ".jpeg", ".png", ".webp"):

            image = image_root / f"{filename}{extension}"

            if image.is_file():

                return image.relative_to(
                    FRONTEND
                ).as_posix()

        return ""

    @transaction.atomic
    def handle(self, *args, **options):

        created = 0
        existing = 0
        missing_images = 0
        missing_subjects = []

        levels = {}

        for name in LEVELS:

            level = LearningLevel.objects.filter(
                name__iexact=name
            ).first()

            if level is None:

                raise ValueError(
                    f"Missing learning level: {name}"
                )

            levels[name] = level

        for subject_slug, raw_lessons in CURRICULUM.items():

            subject = Subject.objects.filter(
                slug=subject_slug
            ).first()

            if subject is None:

                missing_subjects.append(subject_slug)

                continue

            entries = [
                line.strip()
                for line in raw_lessons.strip().splitlines()
                if line.strip()
            ]

            if len(entries) != 6:

                raise ValueError(
                    f"{subject_slug} must contain six entries."
                )

            self.stdout.write(
                f"\nProcessing: {subject.name}"
            )

            for index, entry in enumerate(entries):

                title, explanation = entry.split("|", 1)

                title = title.strip()
                explanation = explanation.strip()

                level_name = LEVELS[index]

                level = levels[level_name]

                # Reuse an existing chapter at this level.

                chapter = Chapter.objects.filter(
                    subject=subject,
                    level=level
                ).order_by("order", "id").first()

                if chapter is None:

                    chapter, _ = Chapter.objects.get_or_create(
                        subject=subject,
                        slug=f"master-{slugify(level_name)}",
                        defaults={
                            "title": title,
                            "level": level,
                            "description": explanation,
                            "order": index + 1,
                            "is_published": False,
                        }
                    )

                # Reuse an existing lesson whenever possible.

                lesson = Lesson.objects.filter(
                    chapter=chapter,
                    title__iexact=title
                ).first()

                if lesson is None:

                    lesson, was_created = Lesson.objects.get_or_create(
                        chapter=chapter,
                        slug=slugify(title),
                        defaults={
                            "title": title,
                            "description": explanation,
                            "learning_objective": explanation,
                            "estimated_minutes": 5,
                            "order": 100 + index,
                            "is_published": True,
                        }
                    )

                else:

                    was_created = False

                if was_created:

                    created += 1

                else:

                    existing += 1

                # Preserve existing images and lesson content.

                image = lesson.thumbnail or self.find_image(
                    subject,
                    title
                )

                if image and not lesson.thumbnail:

                    lesson.thumbnail = image

                if not image:

                    missing_images += 1

                lesson.is_published = True

                lesson.save()

                content, _ = LessonContent.objects.get_or_create(
                    lesson=lesson,
                    content_type="text",
                    order=1,
                    defaults={
                        "title": title,
                        "text_english": explanation,
                        "image": image,
                        "image_alt": title if image else "",
                    }
                )

                if not content.text_english:

                    content.text_english = explanation

                if image and not content.image:

                    content.image = image
                    content.image_alt = title

                content.save()

                if not chapter.is_published:

                    chapter.is_published = True

                    chapter.save(
                        update_fields=["is_published"]
                    )

                self.stdout.write(
                    f"  {level_name}: {title}"
                )

        self.stdout.write(
            self.style.SUCCESS(
                "\nMASTER CURRICULUM COMPLETE"
            )
        )

        self.stdout.write(
            f"Subjects processed: "
            f"{len(CURRICULUM) - len(missing_subjects)}"
        )

        self.stdout.write(
            f"New lessons: {created}"
        )

        self.stdout.write(
            f"Existing lessons reused: {existing}"
        )

        self.stdout.write(
            f"Lessons needing image review: {missing_images}"
        )

        self.stdout.write(
            f"Missing subjects: {missing_subjects}"
        )

        self.stdout.write(
            f"Total published lessons: "
            f"{Lesson.objects.filter(is_published=True).count()}"
        )
