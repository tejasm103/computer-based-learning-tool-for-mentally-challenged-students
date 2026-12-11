import json

from pathlib import Path
from uuid import UUID

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from django.db.models import Count, Q, Sum
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.http import JsonResponse, Http404, FileResponse

from .models import (
    Category,
    Subject,
    LearningLevel,
    LearningClass,
    Chapter,
    Lesson,
    LearningVideo,
    LearningActivity,
    StudentLessonProgress,
    GameResult,
    Assignment,
    AssignmentQuestion,
    AssignmentSubmission,
    Quiz,
    QuizQuestion,
    QuizResult,
)


# ==========================================
# STUDENT ACCESS CONTROL
# ==========================================

def check_student_access(request):

    user = request.user

    if (
        user.role != "student"
        or user.approval_status != "approved"
        or not user.is_active
    ):
        raise PermissionDenied


# ==========================================
# ALL SUBJECTS
# ==========================================

@login_required
def subjects_view(request):

    check_student_access(request)

    subjects = Subject.objects.filter(
        is_published=True
    ).select_related("category")

    context = {
        "subjects": subjects,
        "categories": Category.objects.all(),
        "levels": LearningLevel.objects.all(),
        "classes": LearningClass.objects.all(),
        "featured_subjects": subjects[:10],
        "subject_count": subjects.count(),
    }

    return render(
        request,
        "pages/student/subjects.html",
        context
    )


# ==========================================
# INDIVIDUAL SUBJECT DASHBOARD
# ==========================================

@login_required
def subject_detail_view(request, slug):

    check_student_access(request)

    subject = get_object_or_404(
        Subject.objects.select_related("category"),
        slug=slug,
        is_published=True
    )

    chapters = Chapter.objects.filter(
        subject=subject,
        is_published=True
    ).select_related("level").annotate(
        lesson_count=Count(
            "lessons",
            filter=Q(lessons__is_published=True)
        )
    )

    lessons = Lesson.objects.filter(
        chapter__subject=subject,
        chapter__is_published=True,
        is_published=True
    )

    videos = LearningVideo.objects.filter(
        lesson__in=lessons,
        is_published=True
    )

    activities = LearningActivity.objects.filter(
        lesson__in=lessons,
        is_published=True
    )

    progress_records = StudentLessonProgress.objects.filter(
        student=request.user,
        lesson__in=lessons
    )

    total_lessons = lessons.count()

    completed_lessons = progress_records.filter(
        status="completed"
    ).count()

    progress_percentage = (
        round(completed_lessons / total_lessons * 100)
        if total_lessons else 0
    )

    context = {
        "subject": subject,
        "chapters": chapters,
        "levels": LearningLevel.objects.all(),
        "chapter_count": chapters.count(),
        "lesson_count": total_lessons,
        "video_count": videos.count(),
        "activity_count": activities.count(),
        "completed_lessons": completed_lessons,
        "progress_percentage": progress_percentage,
    }

    return render(
        request,
        "pages/student/subject_detail.html",
        context
    )


# ==========================================
# CHAPTER DASHBOARD
# ==========================================

@login_required
def chapter_detail_view(
    request,
    subject_slug,
    chapter_slug
):

    check_student_access(request)

    subject = get_object_or_404(
        Subject,
        slug=subject_slug,
        is_published=True
    )

    chapter = get_object_or_404(
        Chapter.objects.select_related("level"),
        subject=subject,
        slug=chapter_slug,
        is_published=True
    )

    lessons = list(
        Lesson.objects.filter(
            chapter=chapter,
            is_published=True
        ).order_by("order", "id")
    )

    completed_ids = set(
        StudentLessonProgress.objects.filter(
            student=request.user,
            lesson__in=lessons,
            status="completed"
        ).values_list("lesson_id", flat=True)
    )

    for lesson in lessons:
        lesson.is_completed = (
            lesson.id in completed_ids
        )

    total = len(lessons)
    completed = len(completed_ids)

    progress_percentage = (
        round(completed / total * 100)
        if total else 0
    )

    context = {
        "subject": subject,
        "chapter": chapter,
        "lessons": lessons,
        "lesson_count": total,
        "completed_count": completed,
        "progress_percentage": progress_percentage,
    }

    return render(
        request,
        "pages/student/chapter_detail.html",
        context
    )


# ==========================================
# INDIVIDUAL LESSON READER
# ==========================================

@login_required
def lesson_detail_view(
    request,
    subject_slug,
    chapter_slug,
    lesson_slug
):

    check_student_access(request)

    lesson = get_object_or_404(
        Lesson.objects.select_related(
            "chapter",
            "chapter__subject",
            "chapter__level"
        ),
        slug=lesson_slug,
        chapter__slug=chapter_slug,
        chapter__subject__slug=subject_slug,
        chapter__subject__is_published=True,
        chapter__is_published=True,
        is_published=True
    )

    chapter = lesson.chapter
    subject = chapter.subject

    contents = lesson.contents.all().order_by(
        "order",
        "id"
    )

    lessons = list(
        chapter.lessons.filter(
            is_published=True
        ).order_by("order", "id")
    )

    index = next(
        i for i, item in enumerate(lessons)
        if item.id == lesson.id
    )

    previous_lesson = (
        lessons[index - 1]
        if index > 0 else None
    )

    next_lesson = (
        lessons[index + 1]
        if index + 1 < len(lessons)
        else None
    )

    progress = StudentLessonProgress.objects.filter(
        student=request.user,
        lesson=lesson
    ).first()

    context = {
        "subject": subject,
        "chapter": chapter,
        "lesson": lesson,
        "contents": contents,
        "previous_lesson": previous_lesson,
        "next_lesson": next_lesson,
        "lesson_number": index + 1,
        "total_lessons": len(lessons),
        "progress": progress,
    }

    return render(
        request,
        "pages/student/lesson_detail.html",
        context
    )


# ==========================================
# SAVE LESSON COMPLETION
# ==========================================

@login_required
@require_POST
def complete_lesson_view(
    request,
    subject_slug,
    chapter_slug,
    lesson_slug
):

    check_student_access(request)

    lesson = get_object_or_404(
        Lesson,
        slug=lesson_slug,
        chapter__slug=chapter_slug,
        chapter__subject__slug=subject_slug,
        chapter__subject__is_published=True,
        chapter__is_published=True,
        is_published=True
    )

    progress, created = (
        StudentLessonProgress.objects.get_or_create(
            student=request.user,
            lesson=lesson
        )
    )

    if progress.status != "completed":

        progress.status = "completed"
        progress.progress_percentage = 100
        progress.completed_at = timezone.now()

        progress.save(
            update_fields=[
                "status",
                "progress_percentage",
                "completed_at",
                "last_accessed",
            ]
        )

    return JsonResponse({
        "success": True,
        "message": "Lesson completed successfully.",
        "progress": 100,
    })


# ==========================================
# MATHEMATICS COUNTING GAME
# ==========================================

@login_required
def math_counting_game_view(request):

    check_student_access(request)

    subject = get_object_or_404(
        Subject,
        slug="mathematics",
        is_published=True
    )

    return render(
        request,
        "pages/student/math_counting_game.html",
        {
            "subject": subject,
        }
    )


# ==========================================
# MATHEMATICS ARITHMETIC GAME
# ==========================================

@login_required
def math_arithmetic_game_view(request):

    check_student_access(request)

    subject = get_object_or_404(
        Subject,
        slug="mathematics",
        is_published=True
    )

    return render(
        request,
        "pages/student/math_arithmetic_game.html",
        {
            "subject": subject,
        }
    )


# ==========================================
# STUDENT DASHBOARD
# ==========================================

@login_required
def student_dashboard_view(request):

    check_student_access(request)

    subjects = Subject.objects.filter(
        is_published=True
    )

    lessons = Lesson.objects.filter(
        is_published=True,
        chapter__is_published=True,
        chapter__subject__is_published=True
    )

    progress = StudentLessonProgress.objects.filter(
        student=request.user,
        lesson__in=lessons
    )

    completed = progress.filter(
        status="completed"
    ).count()

    total = lessons.count()

    percentage = (
        round(completed / total * 100)
        if total else 0
    )

    recent = progress.select_related(
        "lesson__chapter__subject"
    ).order_by("-last_accessed")[:4]

    context = {
        "subject_count": subjects.count(),
        "lesson_count": total,
        "completed_count": completed,
        "progress_percentage": percentage,
        "recent_lessons": recent,
        "featured_subjects": subjects[:6],
    }

    return render(
        request,
        "pages/student/student_dashboard.html",
        context
    )


# ==========================================
# LEARNING VIDEO LIBRARY
# ==========================================

@login_required
def learning_videos_view(request):

    check_student_access(request)

    regular_video_ids = [
        "wjPEvWwwyVM",
        "r-J5QLHerxw",
        "B2UQWzufNNg",
        "-WPPFUT8R44",
        "eUrQe2QsPys",
        "ODqng-CxbJg",
        "NQoJOV_-Wqc",
        "SdIfXWAKioI",
        "aw98UjF773s",
        "E5M60kXHsWM",
        "a6zjXsT6mIM",
        "eU3vxLS5ios",
        "sO3m_0uo1JI",
        "HrYAr9LcPJ4",
        "_geXLN2OurU",
        "YmE7LE3yj40",
        "VaqXuri170s",
        "M2quKsodbGs",
        "ya6Ko9bF5v8",
        "Rt1h0jcXgGA",
        "a4FXl4zb3E4",
        "2a8SZORjhDI",
        "a6FWNyMjmx8",
        "DJPoLf6lesc",
        "2n4enj6YMnw",
        "HUoj5s5AnZg",
    ]

    shorts_ids = [
        "N4Vh3Rlp1FU",
        "61OWDKJFCmw",
        "jLEaykfCJsI",
        "TO0Ah89_TEk",
        "xG-qcB53YYo",
        "u9IaowqkOBI",
        "o4B_A4AOyQA",
        "elLYNDi3CV4",
        "WHAVl6fGtEg",
        "b-gZNWk8e_U",
        "N_n84_4fTCc",
        "8j3UdwyEeto",
        "-WhZJUE3kR8",
    ]

    videos = []

    for index, video_id in enumerate(
        regular_video_ids,
        start=1
    ):

        videos.append({
            "id": video_id,
            "title": f"Video Lesson {index:02d}",
            "category": "video",
            "label": "Video Lesson",
            "thumbnail": (
                f"https://i.ytimg.com/vi/"
                f"{video_id}/hqdefault.jpg"
            ),
            "url": f"https://youtu.be/{video_id}",
        })

    for index, video_id in enumerate(
        shorts_ids,
        start=1
    ):

        videos.append({
            "id": video_id,
            "title": f"Quick Learning {index:02d}",
            "category": "short",
            "label": "Short Video",
            "thumbnail": (
                f"https://i.ytimg.com/vi/"
                f"{video_id}/hqdefault.jpg"
            ),
            "url": (
                f"https://youtube.com/shorts/"
                f"{video_id}"
            ),
        })

    context = {
        "videos": videos,
        "total_videos": len(videos),
        "regular_count": len(regular_video_ids),
        "shorts_count": len(shorts_ids),
    }

    return render(
        request,
        "pages/student/learning_videos.html",
        context
    )


# ==========================================
# EDUCATIONAL GAME LIBRARY
# ==========================================

GAME_LIBRARY = [

    (
        "colour-find",
        "Colour Find",
        "🎨",
        "Recognize everyday colours."
    ),

    (
        "animal-discovery",
        "Animal Discovery",
        "🐘",
        "Identify different animals."
    ),

    (
        "fruit-finder",
        "Fruit Finder",
        "🍎",
        "Recognize everyday fruits."
    ),

    (
        "vegetable-hunt",
        "Vegetable Hunt",
        "🥕",
        "Identify vegetables."
    ),

    (
        "shape-world",
        "Shape World",
        "🔷",
        "Recognize different shapes."
    ),

    (
        "alphabet-adventure",
        "Alphabet Adventure",
        "🔤",
        "Learn letters and words."
    ),

    (
        "mathematics",
        "Mathematics Adventure",
        "🔢",
        "Practise numbers and arithmetic."
    ),

    (
        "picture-memory",
        "Picture Memory",
        "🧠",
        "Remember and match pictures."
    ),

    (
        "jigsaw-puzzle",
        "Jigsaw Puzzle",
        "🧩",
        "Complete picture puzzles."
    ),

    (
        "odd-one-out",
        "Odd One Out",
        "🔍",
        "Find the different object."
    ),

    (
        "virtual-supermarket",
        "Virtual Supermarket",
        "🛒",
        "Practise everyday shopping."
    ),

    (
        "road-safety",
        "Road Safety",
        "🚦",
        "Learn safe pedestrian decisions."
    ),

    (
        "daily-routine",
        "Daily Routine",
        "📅",
        "Arrange everyday activities."
    ),

    (
        "hygiene-hero",
        "Hygiene Hero",
        "🪥",
        "Learn personal hygiene habits."
    ),

    (
        "emotion-explorer",
        "Emotion Explorer",
        "😊",
        "Recognize and understand feelings."
    ),

]


# ==========================================
# DISPLAY ALL 15 GAMES
# ==========================================

@login_required
def game_library_view(request):

    check_student_access(request)

    games = [

        {
            "slug": slug,
            "title": title,
            "icon": icon,
            "description": description,
            "image": f"assets/images/games/{slug}.jpg",
            "available": True,
            "url": f"/learning-games/{slug}/",
        }

        for slug, title, icon, description
        in GAME_LIBRARY

    ]

    return render(
        request,
        "pages/student/game_library.html",
        {
            "games": games,
            "game_count": len(games),
        }
    )


# ==========================================
# INDIVIDUAL GAME PLAYER
# ==========================================

@login_required
def play_game_view(request, slug):

    check_student_access(request)

    for game_slug, title, icon, description in GAME_LIBRARY:

        if game_slug == slug:

            return render(
                request,
                "pages/student/game_player.html",
                {
                    "slug": game_slug,
                    "title": title,
                    "icon": icon,
                    "description": description,
                }
            )

    raise Http404("Game not found")


# ==========================================
# PERMANENT GAME RESULT SAVING
# ==========================================

@login_required
@require_POST
def save_game_result(request):

    check_student_access(request)

    try:

        data = json.loads(request.body)

        if not isinstance(data, dict):
            raise ValueError

        session_id = UUID(
            str(data["session_id"])
        )

        game_slug = str(data["game_slug"])
        level = str(data["level"])

        total = data["total_activities"]
        completed = data["completed_activities"]

        incorrect = data.get(
            "incorrect_attempts", 0
        )

        hints = data.get(
            "hints_used", 0
        )

        seconds = data.get(
            "time_spent_seconds", 0
        )

        statistics = [
            total,
            completed,
            incorrect,
            hints,
            seconds,
        ]

        if any(
            type(value) is not int
            for value in statistics
        ):
            raise ValueError

    except (ValueError, TypeError, KeyError):

        return JsonResponse({
            "success": False,
            "message": "Invalid game result."
        }, status=400)

    games = {
        slug: title
        for slug, title, icon, description
        in GAME_LIBRARY
    }

    if game_slug not in games:

        return JsonResponse({
            "success": False,
            "message": "Invalid game."
        }, status=400)

    points_per_level = {
        "easy": 10,
        "medium": 20,
        "hard": 30,
    }

    if level not in points_per_level:

        return JsonResponse({
            "success": False,
            "message": "Invalid difficulty level."
        }, status=400)

    if not (
        1 <= total <= 10
        and 0 <= completed <= total
        and 0 <= incorrect <= 10000
        and 0 <= hints <= 10000
        and 0 <= seconds <= 86400
    ):

        return JsonResponse({
            "success": False,
            "message": "Invalid activity statistics."
        }, status=400)

    points = (
        completed * points_per_level[level]
    )

    stars = min(
        3,
        completed * 3 // total
    )

    result, created = GameResult.objects.get_or_create(

        session_id=session_id,

        defaults={
            "student": request.user,
            "game_slug": game_slug,
            "game_title": games[game_slug],
            "level": level,
            "points": points,
            "stars": stars,
            "total_activities": total,
            "completed_activities": completed,
            "incorrect_attempts": incorrect,
            "hints_used": hints,
            "time_spent_seconds": seconds,
            "is_completed": completed == total,
        }

    )

    if (
        result.student_id != request.user.pk
        or result.game_slug != game_slug
        or result.level != level
    ):

        return JsonResponse({
            "success": False,
            "message": "Invalid session."
        }, status=403)

    return JsonResponse({
        "success": True,
        "created": created,
        "points": result.points,
        "stars": result.stars,
        "message": "Game result saved successfully."
    })


# ==========================================
# COMBINED RESULTS DASHBOARD
# ==========================================

@login_required
def results_dashboard_view(request):

    check_student_access(request)

    # --------------------------------------
    # GAME RESULTS
    # --------------------------------------

    results = GameResult.objects.filter(
        student=request.user
    )

    totals = results.aggregate(

        total_xp=Sum("points"),

        total_stars=Sum("stars"),

        total_activities=Sum(
            "completed_activities"
        ),

        total_hints=Sum(
            "hints_used"
        ),

        total_incorrect=Sum(
            "incorrect_attempts"
        ),

        total_seconds=Sum(
            "time_spent_seconds"
        ),

    )

    completed_games = results.filter(
        is_completed=True
    ).count()

    unique_games = results.filter(
        is_completed=True
    ).values(
        "game_slug"
    ).distinct().count()

    # --------------------------------------
    # QUIZ RESULTS
    # --------------------------------------

    quiz_results = QuizResult.objects.filter(
        student=request.user,
        is_completed=True
    )

    quiz_totals = quiz_results.aggregate(
        xp=Sum("xp"),
        stars=Sum("stars"),
        correct=Sum("correct_answers"),
        questions=Sum("total_questions"),
    )

    game_xp = totals["total_xp"] or 0
    game_stars = totals["total_stars"] or 0

    quiz_xp = quiz_totals["xp"] or 0
    quiz_stars = quiz_totals["stars"] or 0

    total_xp = game_xp + quiz_xp

    total_stars = game_stars + quiz_stars

    completed_quizzes = quiz_results.count()

    unique_quizzes = quiz_results.values(
        "quiz_id"
    ).distinct().count()

    quiz_correct = quiz_totals["correct"] or 0

    quiz_questions = (
        quiz_totals["questions"] or 0
    )

    quiz_accuracy = (
        round(
            quiz_correct / quiz_questions * 100
        )
        if quiz_questions else 0
    )

    # --------------------------------------
    # LESSON PROGRESS
    # --------------------------------------

    lessons = Lesson.objects.filter(
        is_published=True,
        chapter__is_published=True,
        chapter__subject__is_published=True
    )

    lesson_progress = StudentLessonProgress.objects.filter(
        student=request.user,
        lesson__in=lessons
    )

    completed_lessons = lesson_progress.filter(
        status="completed"
    ).count()

    total_lessons = lessons.count()

    overall_progress = (
        round(
            completed_lessons / total_lessons * 100
        )
        if total_lessons else 0
    )

    # --------------------------------------
    # INDIVIDUAL SUBJECT PROGRESS
    # --------------------------------------

    subjects = Subject.objects.filter(
        is_published=True
    )

    subject_progress = []

    for subject in subjects:

        subject_lessons = lessons.filter(
            chapter__subject=subject
        )

        total = subject_lessons.count()

        if total == 0:
            continue

        completed = lesson_progress.filter(
            lesson__chapter__subject=subject,
            status="completed"
        ).count()

        subject_progress.append({

            "name": subject.name,

            "icon": subject.icon,

            "total": total,

            "completed": completed,

            "percentage": round(
                completed / total * 100
            ),

        })

    subject_progress.sort(
        key=lambda item: item["percentage"],
        reverse=True
    )

    # --------------------------------------
    # GAME DIFFICULTY PERFORMANCE
    # --------------------------------------

    difficulty_stats = []

    for level in ["easy", "medium", "hard"]:

        level_results = results.filter(
            level=level
        )

        difficulty_stats.append({

            "name": level.title(),

            "sessions": level_results.count(),

            "points": level_results.aggregate(
                total=Sum("points")
            )["total"] or 0,

        })

    # --------------------------------------
    # ASSIGNMENT PERFORMANCE
    # --------------------------------------

    assignment_records = (
        AssignmentSubmission.objects.filter(
            student=request.user
        )
    )

    submitted_assignments = assignment_records.filter(
        status__in=["submitted", "reviewed"]
    ).count()

    reviewed_assignments = assignment_records.filter(
        status="reviewed"
    ).count()

    # --------------------------------------
    # ACHIEVEMENTS
    # --------------------------------------

    achievements = [

        {
            "icon": "🌱",
            "title": "First Step",
            "description": "Complete your first game.",
            "unlocked": completed_games >= 1,
        },

        {
            "icon": "⭐",
            "title": "Star Collector",
            "description": "Earn 10 stars.",
            "unlocked": total_stars >= 10,
        },

        {
            "icon": "📚",
            "title": "Learning Explorer",
            "description": "Complete 10 lessons.",
            "unlocked": completed_lessons >= 10,
        },

        {
            "icon": "🎮",
            "title": "Game Explorer",
            "description": "Complete 5 different games.",
            "unlocked": unique_games >= 5,
        },

        {
            "icon": "🏆",
            "title": "XP Champion",
            "description": "Earn 1000 XP.",
            "unlocked": total_xp >= 1000,
        },

        {
            "icon": "🌈",
            "title": "MindVerse Explorer",
            "description": "Complete all 15 different games.",
            "unlocked": unique_games >= 15,
        },

        {
            "icon": "💡",
            "title": "Quiz Beginner",
            "description": "Complete your first quiz.",
            "unlocked": completed_quizzes >= 1,
        },

        {
            "icon": "🧠",
            "title": "Quiz Explorer",
            "description": "Complete 5 different quizzes.",
            "unlocked": unique_quizzes >= 5,
        },

        {
            "icon": "📝",
            "title": "Assignment Explorer",
            "description": "Submit your first assignment.",
            "unlocked": submitted_assignments >= 1,
        },

    ]

    # --------------------------------------
    # COMBINED DASHBOARD CONTEXT
    # --------------------------------------

    context = {

        "total_xp": total_xp,

        "total_stars": total_stars,

        "game_xp": game_xp,

        "game_stars": game_stars,

        "quiz_xp": quiz_xp,

        "quiz_stars": quiz_stars,

        "completed_games": completed_games,

        "unique_games": unique_games,

        "completed_quizzes": completed_quizzes,

        "unique_quizzes": unique_quizzes,

        "quiz_accuracy": quiz_accuracy,

        "quiz_correct": quiz_correct,

        "quiz_questions": quiz_questions,

        "completed_lessons": completed_lessons,

        "total_lessons": total_lessons,

        "overall_progress": overall_progress,

        "submitted_assignments": submitted_assignments,

        "reviewed_assignments": reviewed_assignments,

        "total_activities":
            totals["total_activities"] or 0,

        "total_hints":
            totals["total_hints"] or 0,

        "total_incorrect":
            totals["total_incorrect"] or 0,

        "total_minutes":
            (totals["total_seconds"] or 0) // 60,

        "subject_progress": subject_progress,

        "difficulty_stats": difficulty_stats,

        "recent_results": results.order_by(
            "-created_at"
        )[:20],

        "recent_quizzes": quiz_results.select_related(
            "quiz"
        ).order_by(
            "-created_at"
        )[:10],

        "achievements": achievements,

        "achievement_count": sum(
            item["unlocked"]
            for item in achievements
        ),

    }

    return render(
        request,
        "pages/student/results.html",
        context
    )


# ==========================================
# PDF STUDY NOTES
# ==========================================

NOTES_DIRECTORY = (
    Path(settings.BASE_DIR).parent
    / "frontend"
    / "assets"
    / "notes"
)


@login_required
def study_notes_view(request):

    check_student_access(request)

    subjects = Subject.objects.filter(
        is_published=True
    ).select_related("category")

    notes = []

    for subject in subjects:

        filename = f"{subject.slug}-en.pdf"

        path = NOTES_DIRECTORY / filename

        if not path.is_file():
            continue

        notes.append({

            "slug": subject.slug,

            "title": subject.name,

            "description": subject.description,

            "image": subject.image,

            "icon": subject.icon,

            "category": subject.category.name,

            "language": "English",

            "size": round(
                path.stat().st_size / 1024,
                1
            ),

        })

    categories = sorted({

        note["category"]

        for note in notes

    })

    return render(
        request,
        "pages/student/study_notes.html",
        {
            "notes": notes,
            "note_count": len(notes),
            "categories": categories,
        }
    )


# ==========================================
# OPEN OR DOWNLOAD PDF
# ==========================================

@login_required
def open_study_note(request, slug):

    check_student_access(request)

    subject = get_object_or_404(
        Subject,
        slug=slug,
        is_published=True
    )

    filename = f"{subject.slug}-en.pdf"

    path = NOTES_DIRECTORY / filename

    if not path.is_file():

        raise Http404(
            "Study notes are unavailable."
        )

    return FileResponse(

        path.open("rb"),

        content_type="application/pdf",

        as_attachment=(
            request.GET.get("download") == "1"
        ),

        filename=filename

    )


# ==========================================
# ASSIGNMENT LIBRARY
# ==========================================

@login_required
def assignments_view(request):

    check_student_access(request)

    assignments = Assignment.objects.filter(

        is_published=True,

        subject__is_published=True

    ).select_related(

        "subject"

    ).annotate(

        question_count=Count("questions")

    ).filter(

        question_count__gt=0

    )

    submissions = {

        item.assignment_id: item

        for item in AssignmentSubmission.objects.filter(
            student=request.user,
            assignment__in=assignments
        )

    }

    cards = []

    submitted_count = 0

    for assignment in assignments:

        submission = submissions.get(
            assignment.id
        )

        status = (
            submission.status
            if submission
            else "not_started"
        )

        if status in ["submitted", "reviewed"]:

            submitted_count += 1

        cards.append({

            "id": assignment.id,

            "title": assignment.title,

            "description": assignment.description,

            "subject": assignment.subject.name,

            "image": assignment.subject.image,

            "icon": assignment.subject.icon,

            "question_count": assignment.question_count,

            "status": status,

        })

    return render(
        request,
        "pages/student/assignments.html",
        {
            "assignments": cards,
            "total_count": len(cards),
            "submitted_count": submitted_count,
            "pending_count": len(cards) - submitted_count,
        }
    )


# ==========================================
# ASSIGNMENT DETAIL AND SUBMISSION
# ==========================================

@login_required
def assignment_detail_view(
    request,
    assignment_id
):

    check_student_access(request)

    assignment = get_object_or_404(
        Assignment,
        pk=assignment_id,
        is_published=True,
        subject__is_published=True
    )

    questions = list(
        assignment.questions.all()
    )

    submission = AssignmentSubmission.objects.filter(
        student=request.user,
        assignment=assignment
    ).first()

    locked = (
        submission is not None
        and submission.status in [
            "submitted",
            "reviewed"
        ]
    )

    if request.method == "POST":

        if locked:

            messages.info(
                request,
                "This assignment has already been submitted."
            )

            return redirect(
                "curriculum:assignment_detail",
                assignment_id=assignment.id
            )

        if not questions:

            messages.error(
                request,
                "This assignment has no questions."
            )

            return redirect(
                "curriculum:assignments"
            )

        answers = {}

        for question in questions:

            answers[str(question.id)] = (

                request.POST.get(
                    f"answer_{question.id}",
                    ""
                ).strip()[:5000]

            )

        action = request.POST.get(
            "action",
            "draft"
        )

        submission, created = (

            AssignmentSubmission.objects.get_or_create(
                student=request.user,
                assignment=assignment
            )

        )

        if submission.status != "draft":

            return redirect(
                "curriculum:assignment_detail",
                assignment_id=assignment.id
            )

        submission.answers = answers

        if action == "submit":

            if not all(answers.values()):

                submission.save()

                messages.error(
                    request,
                    "Please answer every question before submitting."
                )

            else:

                submission.status = "submitted"

                submission.submitted_at = timezone.now()

                submission.save()

                messages.success(
                    request,
                    "Assignment submitted successfully!"
                )

        else:

            submission.save()

            messages.success(
                request,
                "Your draft has been saved."
            )

        return redirect(
            "curriculum:assignment_detail",
            assignment_id=assignment.id
        )

    saved_answers = (
        submission.answers
        if submission
        else {}
    )

    for question in questions:

        question.saved_answer = saved_answers.get(
            str(question.id),
            ""
        )

    return render(
        request,
        "pages/student/assignment_detail.html",
        {
            "assignment": assignment,
            "questions": questions,
            "submission": submission,
            "locked": locked,
        }
    )


# ==========================================
# INTERACTIVE QUIZ LIBRARY
# ==========================================

@login_required
def quiz_library_view(request):

    check_student_access(request)

    quizzes = Quiz.objects.filter(

        is_published=True

    ).annotate(

        question_count=Count("questions")

    ).filter(

        question_count__gt=0

    ).order_by("id")

    completed_count = QuizResult.objects.filter(
        student=request.user,
        is_completed=True
    ).count()

    return render(
        request,
        "pages/student/quiz_library.html",
        {

            "quizzes": quizzes,

            "quiz_count": quizzes.count(),

            "question_count": sum(
                quiz.question_count
                for quiz in quizzes
            ),

            "completed_count": completed_count,

        }
    )


# ==========================================
# INDIVIDUAL QUIZ PLAYER
# ==========================================

@login_required
def quiz_player_view(request, slug):

    check_student_access(request)

    quiz = get_object_or_404(
        Quiz,
        slug=slug,
        is_published=True
    )

    questions = list(

        quiz.questions.order_by(
            "order",
            "id"
        ).values(
            "id",
            "question",
            "options",
            "passage",
            "image"
        )

    )

    return render(
        request,
        "pages/student/quiz_player.html",
        {
            "quiz": quiz,
            "questions": questions,
            "question_count": len(questions),
        }
    )


# ==========================================
# CHECK QUIZ ANSWER
# ==========================================

@login_required
@require_POST
def quiz_check_answer(request, slug):

    check_student_access(request)

    quiz = get_object_or_404(
        Quiz,
        slug=slug,
        is_published=True
    )

    try:

        data = json.loads(request.body)

        if not isinstance(data, dict):
            raise ValueError

        question_id = data["question_id"]

        selected_index = data["selected_index"]

        if type(question_id) is not int:
            raise ValueError

        if type(selected_index) is not int:
            raise ValueError

    except (ValueError, TypeError, KeyError):

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid answer."
            },
            status=400
        )

    question = get_object_or_404(
        QuizQuestion,
        id=question_id,
        quiz=quiz
    )

    if not (
        0 <= selected_index < len(question.options)
    ):

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid option."
            },
            status=400
        )

    correct = (
        selected_index == question.correct_index
    )

    return JsonResponse(
        {

            "success": True,

            "correct": correct,

            "message": (
                "Well done! Correct answer."
                if correct
                else "Good effort. Try again."
            ),

            "explanation": (
                question.explanation
                if correct
                else ""
            ),

        }
    )


# ==========================================
# PERMANENT QUIZ RESULT SAVING
# ==========================================

@login_required
@require_POST
def quiz_submit_view(request, slug):

    check_student_access(request)

    quiz = get_object_or_404(
        Quiz,
        slug=slug,
        is_published=True
    )

    # --------------------------------------
    # VALIDATE SUBMISSION
    # --------------------------------------

    try:

        data = json.loads(request.body)

        if not isinstance(data, dict):
            raise ValueError

        session_id = UUID(
            str(data["session_id"])
        )

        answers = data["answers"]

        if not isinstance(answers, dict):
            raise ValueError

    except (ValueError, TypeError, KeyError):

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid quiz submission."
            },
            status=400
        )

    # --------------------------------------
    # PREVENT DUPLICATE RESULT RECORDS
    # --------------------------------------

    result = QuizResult.objects.filter(
        session_id=session_id
    ).first()

    created = False

    if result is None:

        questions = list(

            quiz.questions.order_by(
                "order",
                "id"
            )

        )

        total = len(questions)

        if total == 0:

            return JsonResponse(
                {
                    "success": False,
                    "message": "No questions available."
                },
                status=400
            )

        expected_ids = {

            str(question.id)

            for question in questions

        }

        if set(answers.keys()) != expected_ids:

            return JsonResponse(
                {
                    "success": False,
                    "message": "Please complete every question."
                },
                status=400
            )

        # ----------------------------------
        # CALCULATE MARKS
        # ----------------------------------

        score = 0

        for question in questions:

            selected = answers[
                str(question.id)
            ]

            if (

                type(selected) is not int

                or not (
                    0 <= selected < len(question.options)
                )

            ):

                return JsonResponse(
                    {
                        "success": False,
                        "message": "Invalid answer option."
                    },
                    status=400
                )

            if selected == question.correct_index:

                score += 1

        incorrect = total - score

        percentage = round(
            score / total * 100
        )

        # ----------------------------------
        # CALCULATE STARS
        # ----------------------------------

        if percentage >= 80:

            stars = 3

        elif percentage >= 50:

            stars = 2

        elif score > 0:

            stars = 1

        else:

            stars = 0

        # ----------------------------------
        # CALCULATE XP
        # ----------------------------------

        xp = score * 10

        # ----------------------------------
        # SAVE RESULT TO SQLITE
        # ----------------------------------

        result, created = (
            QuizResult.objects.get_or_create(

                session_id=session_id,

                defaults={

                    "student": request.user,

                    "quiz": quiz,

                    "total_questions": total,

                    "correct_answers": score,

                    "incorrect_answers": incorrect,

                    "percentage": percentage,

                    "stars": stars,

                    "xp": xp,

                    "answers": answers,

                    "is_completed": True,

                }

            )
        )

    # --------------------------------------
    # VERIFY RESULT OWNERSHIP
    # --------------------------------------

    if (

        result.student_id != request.user.pk

        or result.quiz_id != quiz.pk

    ):

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid quiz session."
            },
            status=403
        )

    # --------------------------------------
    # RETURN PERMANENTLY SAVED RESULT
    # --------------------------------------

    return JsonResponse({

        "success": True,

        "saved": True,

        "created": created,

        "result_id": result.pk,

        "score": result.correct_answers,

        "total": result.total_questions,

        "incorrect": result.incorrect_answers,

        "percentage": result.percentage,

        "stars": result.stars,

        "xp": result.xp,

        "message": "Quiz completed and result saved!"

    })


# ==========================================
# END OF MINDVERSE CURRICULUM BACKEND
# ==========================================
# ==========================================
# PRACTICE LAB BACKEND
# ==========================================

import base64
import binascii

from uuid import UUID

from .models import PracticeSession


@login_required
def practice_lab_view(request):

    check_student_access(request)

    sessions = PracticeSession.objects.filter(

        student=request.user

    )

    context = {

        "practice_count": sessions.count(),

        "recent_practice": sessions[:12],

        "practice_minutes": (

            sessions.aggregate(

                total=Sum("duration_seconds")

            )["total"] or 0

        ) // 60,

    }

    return render(

        request,

        "pages/student/practice_lab.html",

        context

    )


# ==========================================
# SAVE PRACTICE SESSION
# ==========================================

@login_required
@require_POST
def save_practice_session(request):

    check_student_access(request)

    if len(request.body) > 2500000:

        return JsonResponse({

            "success": False,

            "message": "Practice file is too large."

        }, status=413)

    try:

        data = json.loads(request.body)

        if not isinstance(data, dict):

            raise ValueError

        session_id = UUID(

            str(data["session_id"])

        )

        practice_type = data["practice_type"]

        title = data["title"]

        content = data.get("content", "")

        drawing_data = data.get("drawing_data", "")

        duration = data.get("duration_seconds", 0)

        allowed_types = {

            "drawing",

            "english",

            "kannada",

            "hindi",

            "mathematics",

            "colouring",

            "typing",

        }

        if practice_type not in allowed_types:

            raise ValueError

        if not isinstance(title, str):

            raise ValueError

        if not title.strip() or len(title) > 150:

            raise ValueError

        if not isinstance(content, str):

            raise ValueError

        if len(content) > 10000:

            raise ValueError

        if not isinstance(drawing_data, str):

            raise ValueError

        if len(drawing_data) > 2000000:

            raise ValueError

        if type(duration) is not int:

            raise ValueError

        if not 0 <= duration <= 86400:

            raise ValueError

        if drawing_data:

            prefix = "data:image/png;base64,"

            if not drawing_data.startswith(prefix):

                raise ValueError

            decoded = base64.b64decode(

                drawing_data[len(prefix):],

                validate=True

            )

            if not decoded.startswith(

                b"\x89PNG\r\n\x1a\n"

            ):

                raise ValueError

        if not content.strip() and not drawing_data:

            raise ValueError

    except (

        ValueError,

        TypeError,

        KeyError,

        binascii.Error

    ):

        return JsonResponse({

            "success": False,

            "message": "Invalid practice data."

        }, status=400)

    session, created = (

        PracticeSession.objects.get_or_create(

            session_id=session_id,

            defaults={

                "student": request.user,

                "practice_type": practice_type,

                "title": title.strip(),

                "content": content,

                "drawing_data": drawing_data,

                "duration_seconds": duration,

            }

        )

    )

    if session.student_id != request.user.pk:

        return JsonResponse({

            "success": False,

            "message": "Invalid practice session."

        }, status=403)

    return JsonResponse({

        "success": True,

        "created": created,

        "session_id": str(session.session_id),

        "message": "Your practice has been saved!"

    })


# ==========================================
# OPEN SAVED PRACTICE
# ==========================================

@login_required
def open_practice_session(request, session_id):

    check_student_access(request)

    session = get_object_or_404(

        PracticeSession,

        session_id=session_id,

        student=request.user

    )

    return JsonResponse({

        "success": True,

        "title": session.title,

        "practice_type": session.practice_type,

        "content": session.content,

        "drawing_data": session.drawing_data,

    })
# ==========================================
# STUDENT SETTINGS BACKEND
# ==========================================

import math

from .models import StudentPreference


PREFERENCE_FIELDS = [

    "calm_mode",

    "large_text",

    "high_contrast",

    "animations",

    "voice_enabled",

    "voice_language",

    "voice_speed",

    "preferred_level",

    "break_reminder",

    "break_minutes",

]


def preference_data(preference):

    return {

        field: getattr(preference, field)

        for field in PREFERENCE_FIELDS

    }


# ==========================================
# DISPLAY STUDENT SETTINGS
# ==========================================

@login_required
def student_settings_view(request):

    check_student_access(request)

    preference, created = (
        StudentPreference.objects.get_or_create(
            student=request.user
        )
    )

    context = {

        "preference": preference,

        "preference_json": preference_data(
            preference
        ),

        "student_name": (
            request.user.get_full_name()
            or request.user.username
        ),

    }

    return render(
        request,
        "pages/student/settings.html",
        context
    )


# ==========================================
# GET SAVED PREFERENCES
# ==========================================

@login_required
def get_student_preferences(request):

    check_student_access(request)

    preference, created = (
        StudentPreference.objects.get_or_create(
            student=request.user
        )
    )

    response = JsonResponse({

        "success": True,

        "preferences": preference_data(
            preference
        ),

    })

    response["Cache-Control"] = "no-store"

    return response


# ==========================================
# SAVE STUDENT SETTINGS
# ==========================================

@login_required
@require_POST
def save_student_preferences(request):

    check_student_access(request)

    try:

        data = json.loads(request.body)

        if not isinstance(data, dict):

            raise ValueError

        boolean_fields = [

            "calm_mode",

            "large_text",

            "high_contrast",

            "animations",

            "voice_enabled",

            "break_reminder",

        ]

        for field in boolean_fields:

            if type(data[field]) is not bool:

                raise ValueError

        language = data["voice_language"]

        if language not in [
            "en-IN",
            "kn-IN",
            "hi-IN"
        ]:

            raise ValueError

        level = data["preferred_level"]

        if level not in [

            "foundation",

            "basic",

            "intermediate",

            "advanced",

            "higher",

            "expert",

        ]:

            raise ValueError

        speed = data["voice_speed"]

        if type(speed) not in [int, float]:

            raise ValueError

        if not math.isfinite(speed):

            raise ValueError

        if not 0.5 <= speed <= 1.2:

            raise ValueError

        minutes = data["break_minutes"]

        if type(minutes) is not int:

            raise ValueError

        if not 10 <= minutes <= 60:

            raise ValueError

    except (ValueError, TypeError, KeyError):

        return JsonResponse({

            "success": False,

            "message": "Invalid settings."

        }, status=400)

    preference, created = (
        StudentPreference.objects.update_or_create(

            student=request.user,

            defaults={

                field: data[field]

                for field in PREFERENCE_FIELDS

            }

        )
    )

    return JsonResponse({

        "success": True,

        "preferences": preference_data(
            preference
        ),

        "message": "Your settings have been saved."

    })


# ==========================================
# RESET STUDENT SETTINGS
# ==========================================

@login_required
@require_POST
def reset_student_preferences(request):

    check_student_access(request)

    defaults = {

        "calm_mode": False,

        "large_text": False,

        "high_contrast": False,

        "animations": True,

        "voice_enabled": True,

        "voice_language": "en-IN",

        "voice_speed": 0.8,

        "preferred_level": "foundation",

        "break_reminder": False,

        "break_minutes": 20,

    }

    preference, created = (
        StudentPreference.objects.update_or_create(

            student=request.user,

            defaults=defaults

        )
    )

    return JsonResponse({

        "success": True,

        "preferences": preference_data(
            preference
        ),

        "message": "Default settings restored."

    })
# ==========================================
# MINDVERSE TEACHER DASHBOARD
# ==========================================

from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Sum, Avg
from django.shortcuts import render

from .models import (
    Lesson,
    StudentLessonProgress,
    GameResult,
    QuizResult,
    AssignmentSubmission,
    PracticeSession,
)

User = get_user_model()


# ==========================================
# TEACHER SECURITY
# ==========================================

def check_teacher_access(request):

    user = request.user

    if (
        not user.is_authenticated
        or user.role != "teacher"
        or user.approval_status != "approved"
        or not user.is_active
    ):

        raise PermissionDenied(
            "Approved teachers only."
        )


# ==========================================
# TEACHER DASHBOARD
# ==========================================

@login_required
def teacher_monitor_dashboard(request):

    check_teacher_access(request)

    # Use only students assigned to this teacher.
    # This group must be configured by an administrator.

    teacher_group = (
        f"teacher_students_{request.user.pk}"
    )

    students = User.objects.filter(

        role="student",

        approval_status="approved",

        is_active=True,

        groups__name=teacher_group

    ).distinct().order_by("username")

    student_ids = list(
        students.values_list("id", flat=True)
    )

    total_lessons = Lesson.objects.filter(

        is_published=True,

        chapter__is_published=True,

        chapter__subject__is_published=True

    ).count()

    student_data = []

    total_completed_lessons = 0
    total_completed_games = 0
    total_completed_quizzes = 0
    total_practices = 0
    total_assignments = 0

    for student in students:

        # LESSON PROGRESS

        completed_lessons = (
            StudentLessonProgress.objects.filter(

                student=student,

                status="completed",

                lesson__is_published=True,

                lesson__chapter__is_published=True,

                lesson__chapter__subject__is_published=True

            ).count()
        )

        progress = (

            min(
                100,
                round(
                    completed_lessons /
                    total_lessons * 100
                )
            )

            if total_lessons else 0

        )

        # GAME RESULTS

        games = GameResult.objects.filter(

            student=student,

            is_completed=True

        )

        game_count = games.count()

        game_rewards = games.aggregate(

            xp=Sum("points"),

            stars=Sum("stars")

        )

        # QUIZ RESULTS

        quizzes = QuizResult.objects.filter(

            student=student,

            is_completed=True

        )

        quiz_count = quizzes.count()

        quiz_rewards = quizzes.aggregate(

            average=Avg("percentage"),

            xp=Sum("xp"),

            stars=Sum("stars")

        )

        quiz_average = round(

            quiz_rewards["average"] or 0

        )

        # ASSIGNMENTS

        submissions = (
            AssignmentSubmission.objects.filter(

                student=student

            )
        )

        submitted_assignments = (
            submissions.filter(

                status__in=[
                    "submitted",
                    "reviewed"
                ]

            ).count()
        )

        pending_review = submissions.filter(

            status="submitted"

        ).count()

        # PRACTICE LAB

        practice_count = (
            PracticeSession.objects.filter(

                student=student

            ).count()
        )

        # COMBINED REWARDS

        total_xp = (

            (game_rewards["xp"] or 0)

            + (quiz_rewards["xp"] or 0)

        )

        total_stars = (

            (game_rewards["stars"] or 0)

            + (quiz_rewards["stars"] or 0)

        )

        student_data.append({

            "id": student.pk,

            "name": (
                student.get_full_name()
                or student.username
            ),

            "username": student.username,

            "completed_lessons": completed_lessons,

            "total_lessons": total_lessons,

            "progress": progress,

            "games": game_count,

            "quizzes": quiz_count,

            "quiz_average": quiz_average,

            "assignments": submitted_assignments,

            "pending_review": pending_review,

            "practices": practice_count,

            "xp": total_xp,

            "stars": total_stars,

            "last_login": student.last_login,

        })

        total_completed_lessons += completed_lessons

        total_completed_games += game_count

        total_completed_quizzes += quiz_count

        total_practices += practice_count

        total_assignments += submitted_assignments

    # RECENT GAME ACTIVITIES

    recent_games = (
        GameResult.objects.filter(

            student_id__in=student_ids,

            is_completed=True

        ).select_related(
            "student"
        ).order_by("-created_at")[:10]
    )

    # RECENT QUIZ ACTIVITIES

    recent_quizzes = (
        QuizResult.objects.filter(

            student_id__in=student_ids,

            is_completed=True

        ).select_related(

            "student",

            "quiz"

        ).order_by("-created_at")[:10]
    )

    # RECENT PRACTICE ACTIVITIES

    recent_practices = (
        PracticeSession.objects.filter(

            student_id__in=student_ids

        ).select_related(
            "student"
        ).order_by("-created_at")[:10]
    )

    context = {

        "teacher_name": (
            request.user.get_full_name()
            or request.user.username
        ),

        "students": student_data,

        "total_students": len(student_data),

        "total_completed_lessons":
            total_completed_lessons,

        "total_completed_games":
            total_completed_games,

        "total_completed_quizzes":
            total_completed_quizzes,

        "total_practices": total_practices,

        "total_assignments": total_assignments,

        "recent_games": recent_games,

        "recent_quizzes": recent_quizzes,

        "recent_practices": recent_practices,

    }

    return render(

        request,

        "pages/teacher/dashboard.html",

        context

    )