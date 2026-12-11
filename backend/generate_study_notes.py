
import os
import django

from pathlib import Path
from xml.sax.saxutils import escape

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from apps.curriculum.models import Subject, Lesson

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    KeepTogether,
)

from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle,
)

from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

from PIL import Image as PILImage


# ==========================================
# PROJECT PATHS
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

FRONTEND = ROOT / "frontend"

OUTPUT = FRONTEND / "assets" / "notes"

OUTPUT.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================
# PDF COLOURS
# ==========================================

ORANGE = colors.HexColor("#B8320F")
ROSE = colors.HexColor("#D6536D")
DARK = colors.HexColor("#382F29")
MUTED = colors.HexColor("#655D55")


# ==========================================
# DOCUMENT STYLES
# ==========================================

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="MVTitle",
    fontName="Helvetica-Bold",
    fontSize=32,
    leading=40,
    alignment=TA_CENTER,
    textColor=ORANGE,
    spaceAfter=20,
))

styles.add(ParagraphStyle(
    name="MVSubtitle",
    fontName="Helvetica",
    fontSize=17,
    leading=25,
    alignment=TA_CENTER,
    textColor=MUTED,
    spaceAfter=18,
))

styles.add(ParagraphStyle(
    name="MVChapter",
    fontName="Helvetica-Bold",
    fontSize=23,
    leading=30,
    textColor=ORANGE,
    spaceAfter=18,
))

styles.add(ParagraphStyle(
    name="MVLesson",
    fontName="Helvetica-Bold",
    fontSize=20,
    leading=27,
    textColor=DARK,
    spaceBefore=15,
    spaceAfter=12,
))

styles.add(ParagraphStyle(
    name="MVBody",
    fontName="Helvetica",
    fontSize=16,
    leading=25,
    textColor=DARK,
    spaceAfter=14,
))

styles.add(ParagraphStyle(
    name="MVPractice",
    fontName="Helvetica-Bold",
    fontSize=16,
    leading=24,
    textColor=ORANGE,
    spaceBefore=15,
    spaceAfter=12,
))


def paragraph(text, style="MVBody"):

    safe = escape(str(text or ""))

    safe = safe.replace("\n", "<br/>")

    return Paragraph(
        safe,
        styles[style]
    )


# ==========================================
# EXISTING LESSON PHOTOGRAPHS
# ==========================================

def get_photo(relative_path):

    if not relative_path:
        return None

    relative_path = str(relative_path)

    if relative_path.startswith("/static/"):
        relative_path = relative_path[8:]

    relative_path = relative_path.lstrip("/")

    path = (
        FRONTEND / relative_path
    ).resolve()

    if not path.is_relative_to(
        FRONTEND.resolve()
    ):
        return None

    if not path.is_file():
        return None

    try:

        with PILImage.open(path) as photo:

            width, height = photo.size

        if not width or not height:
            return None

        scale = min(
            320 / width,
            200 / height
        )

        result = Image(
            str(path),
            width=width * scale,
            height=height * scale
        )

        result.hAlign = "CENTER"

        return result

    except Exception:
        return None


# ==========================================
# PAGE HEADER AND FOOTER
# ==========================================

def decorate_page(canvas, doc):

    width, height = A4

    canvas.setStrokeColor(ROSE)

    canvas.setLineWidth(1)

    canvas.roundRect(
        25,
        25,
        width - 50,
        height - 50,
        12,
        stroke=1,
        fill=0
    )

    canvas.setFont(
        "Helvetica-Bold",
        10
    )

    canvas.setFillColor(ORANGE)

    canvas.drawString(
        42,
        height - 43,
        "MindVerse | Inclusive Learning Lab"
    )

    canvas.setFont(
        "Helvetica",
        10
    )

    canvas.setFillColor(MUTED)

    canvas.drawString(
        42,
        38,
        "Learn at your own pace"
    )

    canvas.drawRightString(
        width - 42,
        38,
        f"Page {doc.page}"
    )


# ==========================================
# GENERATE SUBJECT PDF
# ==========================================

def generate_subject_pdf(subject):

    lessons = Lesson.objects.filter(

        chapter__subject=subject,

        is_published=True,

        chapter__is_published=True,

    ).select_related(
        "chapter"
    ).prefetch_related(
        "contents"
    ).order_by(
        "chapter__level__order",
        "chapter__order",
        "order",
        "id"
    )

    lessons = list(lessons)

    if not lessons:

        print(
            f"Skipped: {subject.name} "
            "- no published lessons"
        )

        return False

    filename = OUTPUT / f"{subject.slug}-en.pdf"

    document = SimpleDocTemplate(

        str(filename),

        pagesize=A4,

        rightMargin=48,

        leftMargin=48,

        topMargin=70,

        bottomMargin=65,

        title=f"MindVerse - {subject.name}",

        author="MindVerse Inclusive Learning Lab",

    )

    story = []

    # Cover page

    story.append(Spacer(1, 100))

    story.append(paragraph(
        "MINDVERSE",
        "MVTitle"
    ))

    story.append(paragraph(
        subject.name,
        "MVTitle"
    ))

    story.append(paragraph(
        "Illustrated Study Notes",
        "MVSubtitle"
    ))

    story.append(paragraph(
        f"{len(lessons)} Learning Lessons",
        "MVSubtitle"
    ))

    story.append(paragraph(
        "Read. Understand. Practise.",
        "MVSubtitle"
    ))

    cover = get_photo(subject.image)

    if cover:

        story.append(Spacer(1, 20))

        story.append(cover)

    story.append(PageBreak())

    # Learning contents

    current_chapter = None

    for number, lesson in enumerate(
        lessons,
        start=1
    ):

        if current_chapter != lesson.chapter_id:

            current_chapter = lesson.chapter_id

            story.append(paragraph(

                lesson.chapter.title,

                "MVChapter"

            ))

        story.append(paragraph(

            f"Lesson {number}: {lesson.title}",

            "MVLesson"

        ))

        if lesson.learning_objective:

            story.append(paragraph(

                "Learning goal: "
                + lesson.learning_objective

            ))

        if lesson.description:

            story.append(paragraph(
                lesson.description
            ))

        displayed_images = set()

        photo = get_photo(
            lesson.thumbnail
        )

        if photo:

            story.append(photo)

            story.append(Spacer(1, 15))

            displayed_images.add(
                lesson.thumbnail
            )

        for content in lesson.contents.all():

            if content.title:

                story.append(paragraph(
                    content.title,
                    "MVPractice"
                ))

            if content.text_english:

                story.append(paragraph(
                    content.text_english
                ))

            if (
                content.image
                and content.image
                not in displayed_images
            ):

                photo = get_photo(
                    content.image
                )

                if photo:

                    story.append(photo)

                    story.append(Spacer(1, 15))

                    displayed_images.add(
                        content.image
                    )

        story.append(paragraph(

            "Let's Practise",

            "MVPractice"

        ))

        story.append(paragraph(

            "1. Say one thing you learned."

        ))

        story.append(paragraph(

            "2. Explain the lesson in your own words "
            "or point to a matching picture."

        ))

        story.append(paragraph(

            "3. Find an example in everyday life."

        ))

        story.append(paragraph(

            "4. Ask your teacher for help "
            "whenever you need it."

        ))

        if number < len(lessons):

            story.append(PageBreak())

    document.build(

        story,

        onFirstPage=decorate_page,

        onLaterPages=decorate_page

    )

    print(
        f"Created: {filename.name}"
    )

    return True


# ==========================================
# GENERATE ALL PUBLISHED SUBJECT NOTES
# ==========================================

subjects = Subject.objects.filter(
    is_published=True
)

created = 0
failed = 0

for subject in subjects:

    try:

        if generate_subject_pdf(subject):

            created += 1

    except Exception as error:

        failed += 1

        print(
            f"Failed: {subject.name}: {error}"
        )

print("\nPDF GENERATION FINISHED")

print(f"Created: {created}")

print(f"Failed: {failed}")

print(f"Location: {OUTPUT}")
