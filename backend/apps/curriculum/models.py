
from django.db import models
from django.conf import settings
from django.core.validators import MaxValueValidator


# ==================================================
# 1. CATEGORY
# ==================================================

class Category(models.Model):

    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    icon = models.CharField(
        max_length=20,
        default="📚"
    )

    color = models.CharField(
        max_length=7,
        default="#FAAA8D"
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


# ==================================================
# 2. SUBJECT
# ==================================================

class Subject(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="subjects"
    )

    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    image = models.CharField(
        max_length=255,
        blank=True
    )

    icon = models.CharField(
        max_length=20,
        default="📖"
    )

    is_published = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["category__order", "order", "name"]

    def __str__(self):
        return self.name


# ==================================================
# 3. LEARNING LEVEL
# ==================================================

class LearningLevel(models.Model):

    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


# ==================================================
# 4. LEARNING CLASS
# ==================================================

class LearningClass(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    subjects = models.ManyToManyField(
        Subject,
        related_name="learning_classes",
        blank=True
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


# ==================================================
# 5. CHAPTER
# ==================================================

class Chapter(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="chapters"
    )

    level = models.ForeignKey(
        LearningLevel,
        on_delete=models.PROTECT,
        related_name="chapters"
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200)
    description = models.TextField(blank=True)

    image = models.CharField(
        max_length=255,
        blank=True
    )

    icon = models.CharField(
        max_length=20,
        default="📖"
    )

    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        ordering = ["level__order", "order", "title"]

        constraints = [
            models.UniqueConstraint(
                fields=["subject", "slug"],
                name="unique_subject_chapter_slug"
            )
        ]

    def __str__(self):
        return f"{self.subject.name} - {self.title}"


# ==================================================
# 6. LESSON
# ==================================================

class Lesson(models.Model):

    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        related_name="lessons"
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200)
    description = models.TextField(blank=True)

    learning_objective = models.TextField(blank=True)

    thumbnail = models.CharField(
        max_length=255,
        blank=True
    )

    estimated_minutes = models.PositiveIntegerField(
        default=5
    )

    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        ordering = ["order", "title"]

        constraints = [
            models.UniqueConstraint(
                fields=["chapter", "slug"],
                name="unique_chapter_lesson_slug"
            )
        ]

    def __str__(self):
        return self.title


# ==================================================
# 7. MULTILINGUAL LESSON CONTENT
# ==================================================

class LessonContent(models.Model):

    CONTENT_TYPES = [
        ("text", "Text"),
        ("image", "Image"),
        ("audio", "Audio"),
        ("video", "Video"),
        ("example", "Example"),
        ("book_page", "Book Page"),
        ("instruction", "Instruction"),
        ("demonstration", "Demonstration"),
    ]

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="contents"
    )

    content_type = models.CharField(
        max_length=30,
        choices=CONTENT_TYPES,
        default="text"
    )

    title = models.CharField(
        max_length=200,
        blank=True
    )

    text_english = models.TextField(blank=True)
    text_kannada = models.TextField(blank=True)
    text_hindi = models.TextField(blank=True)

    image = models.CharField(
        max_length=255,
        blank=True
    )

    image_alt = models.CharField(
        max_length=255,
        blank=True
    )

    audio_english = models.CharField(
        max_length=255,
        blank=True
    )

    audio_kannada = models.CharField(
        max_length=255,
        blank=True
    )

    audio_hindi = models.CharField(
        max_length=255,
        blank=True
    )

    video = models.CharField(
        max_length=255,
        blank=True
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.lesson.title} - {self.content_type}"


# ==================================================
# 8. PROFESSIONAL LEARNING VIDEOS
# ==================================================

class LearningVideo(models.Model):

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="videos"
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    video_path = models.CharField(
        max_length=500,
        blank=True
    )

    external_url = models.URLField(
        max_length=500,
        blank=True
    )

    thumbnail = models.CharField(
        max_length=255,
        blank=True
    )

    subtitles_path = models.CharField(
        max_length=255,
        blank=True
    )

    transcript = models.TextField(blank=True)

    duration_seconds = models.PositiveIntegerField(
        default=0
    )

    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


# ==================================================
# 9. EDUCATIONAL GAMES AND LEARNING ACTIVITIES
# ==================================================

class LearningActivity(models.Model):

    ACTIVITY_TYPES = [
        ("identify", "Picture Identification"),
        ("matching", "Picture Matching"),
        ("colour_find", "Find the Colour"),
        ("animal_find", "Find the Animal"),
        ("fruit_find", "Find the Fruit"),
        ("listen_select", "Listen and Select"),
        ("sorting", "Object Sorting"),
        ("memory", "Memory Game"),
        ("puzzle", "Puzzle"),
        ("sequence", "Sequence Completion"),
        ("counting", "Number Counting"),
        ("word_building", "Word Building"),
        ("drag_drop", "Drag and Drop"),
        ("drawing", "Drawing"),
        ("quiz", "Quiz"),
        ("practice", "Practice Activity"),
    ]

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="activities"
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    activity_type = models.CharField(
        max_length=30,
        choices=ACTIVITY_TYPES
    )

    instructions = models.TextField(blank=True)

    thumbnail = models.CharField(
        max_length=255,
        blank=True
    )

    configuration = models.JSONField(
        default=dict,
        blank=True
    )

    hints_enabled = models.BooleanField(default=True)

    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


# ==================================================
# 10. ACTIVITY QUESTIONS
# ==================================================

class ActivityQuestion(models.Model):

    activity = models.ForeignKey(
        LearningActivity,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_english = models.TextField()
    question_kannada = models.TextField(blank=True)
    question_hindi = models.TextField(blank=True)

    image = models.CharField(
        max_length=255,
        blank=True
    )

    audio = models.CharField(
        max_length=255,
        blank=True
    )

    hint = models.TextField(blank=True)
    explanation = models.TextField(blank=True)

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.question_english[:80]


# ==================================================
# 11. ACTIVITY ANSWER OPTIONS
# ==================================================

class ActivityOption(models.Model):

    question = models.ForeignKey(
        ActivityQuestion,
        on_delete=models.CASCADE,
        related_name="options"
    )

    text = models.CharField(
        max_length=255,
        blank=True
    )

    image = models.CharField(
        max_length=255,
        blank=True
    )

    image_alt = models.CharField(
        max_length=255,
        blank=True
    )

    audio = models.CharField(
        max_length=255,
        blank=True
    )

    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.text or f"Option {self.pk}"


# ==================================================
# 12. STUDENT LEARNING PROGRESS
# ==================================================

class StudentLessonProgress(models.Model):

    STATUS_CHOICES = [
        ("not_started", "Not Started"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
    ]

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="lesson_progress"
    )

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="student_progress"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="not_started"
    )

    progress_percentage = models.PositiveIntegerField(
        default=0,
        validators=[MaxValueValidator(100)]
    )

    attempts = models.PositiveIntegerField(default=0)
    correct_answers = models.PositiveIntegerField(default=0)
    incorrect_answers = models.PositiveIntegerField(default=0)
    hints_used = models.PositiveIntegerField(default=0)

    last_content_index = models.PositiveIntegerField(
        default=0
    )

    video_position_seconds = models.PositiveIntegerField(
        default=0
    )

    time_spent_seconds = models.PositiveIntegerField(
        default=0
    )

    started_at = models.DateTimeField(auto_now_add=True)
    last_accessed = models.DateTimeField(auto_now=True)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=["student", "lesson"],
                name="unique_student_lesson_progress"
            ),

            models.CheckConstraint(
                condition=models.Q(
                    progress_percentage__lte=100
                ),
                name="valid_lesson_progress_percentage"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.lesson.title}"

from django.conf import settings
from django.db import models


class GameResult(models.Model):

    LEVEL_CHOICES = [
        ("easy", "Easy"),
        ("medium", "Medium"),
        ("hard", "Hard"),
    ]

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="game_results"
    )

    game_slug = models.SlugField(
        max_length=100
    )

    game_title = models.CharField(
        max_length=150
    )

    level = models.CharField(
        max_length=10,
        choices=LEVEL_CHOICES
    )

    points = models.PositiveIntegerField(
        default=0
    )

    stars = models.PositiveSmallIntegerField(
        default=0
    )

    total_activities = models.PositiveIntegerField(
        default=0
    )

    completed_activities = models.PositiveIntegerField(
        default=0
    )

    incorrect_attempts = models.PositiveIntegerField(
        default=0
    )

    hints_used = models.PositiveIntegerField(
        default=0
    )

    time_spent_seconds = models.PositiveIntegerField(
        default=0
    )

    is_completed = models.BooleanField(
        default=False
    )

    session_id = models.UUIDField(
        unique=True,
        editable=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["-created_at"]

        constraints = [

            models.CheckConstraint(
                condition=models.Q(stars__lte=3),
                name="game_result_max_three_stars"
            ),

            models.CheckConstraint(
                condition=models.Q(
                    completed_activities__lte=models.F(
                        "total_activities"
                    )
                ),
                name="game_result_valid_progress"
            ),

            models.CheckConstraint(
                condition=models.Q(
                    level__in=["easy", "medium", "hard"]
                ),
                name="game_result_valid_level"
            ),

        ]

    def __str__(self):

        return (
            f"{self.student} - "
            f"{self.game_title} - "
            f"{self.points} XP"
        )

    @property
    def progress_percentage(self):

        if self.total_activities == 0:
            return 0

        return round(
            self.completed_activities
            / self.total_activities * 100
        )

class Assignment(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    instructions = models.TextField(
        default="Read each question and answer at your own pace."
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class AssignmentQuestion(models.Model):

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question = models.TextField()

    image = models.CharField(
        max_length=255,
        blank=True
    )

    hint = models.TextField(blank=True)

    marks = models.PositiveIntegerField(default=1)

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.question[:80]


class AssignmentSubmission(models.Model):

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("submitted", "Submitted"),
        ("reviewed", "Reviewed"),
    ]

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="assignment_submissions"
    )

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    answers = models.JSONField(
        default=dict,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft"
    )

    marks_awarded = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    teacher_feedback = models.TextField(blank=True)

    submitted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=["student", "assignment"],
                name="unique_student_assignment"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.assignment}"

class Quiz(models.Model):

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=20, default="💡")
    description = models.TextField(blank=True)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class QuizQuestion(models.Model):

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question = models.TextField()
    passage = models.TextField(blank=True)
    image = models.CharField(max_length=255, blank=True)
    options = models.JSONField(default=list)
    correct_index = models.PositiveIntegerField()
    explanation = models.TextField(blank=True)
    order = models.PositiveIntegerField()

    class Meta:

        ordering = ["order"]

        constraints = [
            models.UniqueConstraint(
                fields=["quiz", "order"],
                name="unique_quiz_question_order"
            )
        ]

    def __str__(self):
        return self.question[:80]


class QuizAttempt(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quiz_attempts"
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    answers = models.JSONField(default=dict)
    question_snapshot = models.JSONField(default=list)

    score = models.PositiveIntegerField(default=0)
    total_questions = models.PositiveIntegerField(default=0)
    points = models.PositiveIntegerField(default=0)
    stars = models.PositiveSmallIntegerField(default=0)

    completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["-created_at"]

    @property
    def percentage(self):

        if not self.total_questions:
            return 0

        return round(
            self.score / self.total_questions * 100
        )

    def __str__(self):
        return f"{self.student} - {self.quiz}"

# ==========================================
# PERMANENT QUIZ RESULTS
# ==========================================

from django.conf import settings
from django.db import models


class QuizResult(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quiz_results"
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.PROTECT,
        related_name="results"
    )

    session_id = models.UUIDField(
        unique=True,
        editable=False
    )

    total_questions = models.PositiveIntegerField(
        default=0
    )

    correct_answers = models.PositiveIntegerField(
        default=0
    )

    incorrect_answers = models.PositiveIntegerField(
        default=0
    )

    percentage = models.PositiveIntegerField(
        default=0
    )

    stars = models.PositiveSmallIntegerField(
        default=0
    )

    xp = models.PositiveIntegerField(
        default=0
    )

    answers = models.JSONField(
        default=dict,
        blank=True
    )

    is_completed = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["-created_at"]

        constraints = [

            models.CheckConstraint(
                condition=models.Q(
                    percentage__lte=100
                ),
                name="quiz_percentage_valid"
            ),

            models.CheckConstraint(
                condition=models.Q(
                    stars__lte=3
                ),
                name="quiz_stars_valid"
            ),

            models.CheckConstraint(
                condition=models.Q(
                    correct_answers__lte=models.F(
                        "total_questions"
                    )
                ),
                name="quiz_correct_answers_valid"
            ),

        ]

    def __str__(self):

        return (
            f"{self.student.username} - "
            f"{self.quiz.title} - "
            f"{self.percentage}%"
        )
# ==========================================
# MINDVERSE PRACTICE LAB
# ==========================================

from django.conf import settings
from django.db import models


class PracticeSession(models.Model):

    PRACTICE_TYPES = [

        ("drawing", "Drawing"),

        ("english", "English"),

        ("kannada", "Kannada"),

        ("hindi", "Hindi"),

        ("mathematics", "Mathematics"),

        ("colouring", "Colouring"),

        ("typing", "Typing"),

    ]

    student = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name="practice_sessions"

    )

    session_id = models.UUIDField(

        unique=True,

        editable=False

    )

    practice_type = models.CharField(

        max_length=30,

        choices=PRACTICE_TYPES

    )

    title = models.CharField(

        max_length=150

    )

    content = models.TextField(

        blank=True

    )

    drawing_data = models.TextField(

        blank=True

    )

    duration_seconds = models.PositiveIntegerField(

        default=0

    )

    created_at = models.DateTimeField(

        auto_now_add=True

    )

    class Meta:

        ordering = ["-created_at"]

    def __str__(self):

        return (
            f"{self.student.username} - "
            f"{self.title}"
        )
    # ==========================================
# STUDENT LEARNING PREFERENCES
# ==========================================

from django.conf import settings
from django.db import models


class StudentPreference(models.Model):

    LANGUAGE_CHOICES = [
        ("en-IN", "English"),
        ("kn-IN", "Kannada"),
        ("hi-IN", "Hindi"),
    ]

    LEVEL_CHOICES = [
        ("foundation", "Foundation"),
        ("basic", "Basic"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
        ("higher", "Higher"),
        ("expert", "Expert"),
    ]

    student = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="learning_preferences"
    )

    calm_mode = models.BooleanField(default=False)

    large_text = models.BooleanField(default=False)

    high_contrast = models.BooleanField(default=False)

    animations = models.BooleanField(default=True)

    voice_enabled = models.BooleanField(default=True)

    voice_language = models.CharField(
        max_length=10,
        choices=LANGUAGE_CHOICES,
        default="en-IN"
    )

    voice_speed = models.FloatField(default=0.8)

    preferred_level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default="foundation"
    )

    break_reminder = models.BooleanField(default=False)

    break_minutes = models.PositiveIntegerField(default=20)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        constraints = [

            models.CheckConstraint(
                condition=models.Q(
                    voice_speed__gte=0.5,
                    voice_speed__lte=1.2
                ),
                name="valid_student_voice_speed"
            ),

            models.CheckConstraint(
                condition=models.Q(
                    break_minutes__gte=10,
                    break_minutes__lte=60
                ),
                name="valid_student_break_minutes"
            ),

        ]

    def __str__(self):

        return f"{self.student.username} Preferences"