
from django.urls import path
from . import views

app_name = "curriculum"

urlpatterns = [

    # ==========================================
    # STUDENT DASHBOARD
    # ==========================================

    path(
        "student-dashboard/",
        views.student_dashboard_view,
        name="student_dashboard"
    ),

path(
    "results/",
    views.results_dashboard_view,
    name="results_dashboard"
),
    # ==========================================
    # MATHEMATICS GAMES
    # ==========================================

    path(
        "subjects/mathematics/counting-game/",
        views.math_counting_game_view,
        name="math_counting_game"
    ),
path(

    "practice-lab/",

    views.practice_lab_view,

    name="practice_lab"

),

path(

    "practice-lab/save/",

    views.save_practice_session,

    name="save_practice_session"

),

path(

    "practice-lab/history/<uuid:session_id>/",

    views.open_practice_session,

    name="open_practice_session"

),
path(
    "settings/",
    views.student_settings_view,
    name="student_settings"
),

path(
    "settings/preferences/",
    views.get_student_preferences,
    name="get_student_preferences"
),

path(
    "settings/save/",
    views.save_student_preferences,
    name="save_student_preferences"
),

path(
    "settings/reset/",
    views.reset_student_preferences,
    name="reset_student_preferences"
),
path(
    "teacher-monitor/",
    views.teacher_monitor_dashboard,
    name="teacher_monitor_dashboard"
),
    path(
        "subjects/mathematics/arithmetic-game/",
        views.math_arithmetic_game_view,
        name="math_arithmetic_game"
    ),


    # ==========================================
    # LEARNING VIDEOS
    # ==========================================

    path(
        "learning-videos/",
        views.learning_videos_view,
        name="learning_videos"
    ),
path(
    "assignments/",
    views.assignments_view,
    name="assignments"
),

path(
    "assignments/<int:assignment_id>/",
    views.assignment_detail_view,
    name="assignment_detail"
),
path(
    "quizzes/",
    views.quiz_library_view,
    name="quiz_library"
),

path(
    "quizzes/<slug:slug>/",
    views.quiz_player_view,
    name="quiz_player"
),

path(
    "quizzes/<slug:slug>/check/",
    views.quiz_check_answer,
    name="quiz_check_answer"
),

path(
    "quizzes/<slug:slug>/submit/",
    views.quiz_submit_view,
    name="quiz_submit"
),
    # ==========================================
    # EDUCATIONAL GAME LIBRARY
    # ==========================================

    path(
        "learning-games/",
        views.game_library_view,
        name="game_library"
    ),
path(
    "learning-games/save-result/",
    views.save_game_result,
    name="save_game_result"
),

    # ==========================================
    # INDIVIDUAL GAME PLAYER - ALL 15 GAMES
    # ==========================================

    path(
        "learning-games/<slug:slug>/",
        views.play_game_view,
        name="play_game"
    ),


    # ==========================================
    # SUBJECT LIBRARY
    # ==========================================

    path(
        "subjects/",
        views.subjects_view,
        name="subjects"
    ),


    # ==========================================
    # SUBJECT DETAILS
    # ==========================================

    path(
        "subjects/<slug:slug>/",
        views.subject_detail_view,
        name="subject_detail"
    ),
path(
    "study-notes/",
    views.study_notes_view,
    name="study_notes"
),

path(
    "study-notes/<slug:slug>/",
    views.open_study_note,
    name="open_study_note"
),

    # ==========================================
    # CHAPTER DETAILS
    # ==========================================

    path(
        "subjects/<slug:subject_slug>/"
        "<slug:chapter_slug>/",
        views.chapter_detail_view,
        name="chapter_detail"
    ),


    # ==========================================
    # LESSON DETAILS
    # ==========================================

    path(
        "subjects/<slug:subject_slug>/"
        "<slug:chapter_slug>/"
        "<slug:lesson_slug>/",
        views.lesson_detail_view,
        name="lesson_detail"
    ),


    # ==========================================
    # LESSON COMPLETION AND PROGRESS
    # ==========================================

    path(
        "subjects/<slug:subject_slug>/"
        "<slug:chapter_slug>/"
        "<slug:lesson_slug>/complete/",
        views.complete_lesson_view,
        name="complete_lesson"
    ),

]
