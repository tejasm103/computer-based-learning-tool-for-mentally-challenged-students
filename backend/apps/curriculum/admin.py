
from django.contrib import admin

from .models import (
    Category,
    Subject,
    LearningLevel,
    LearningClass,
    GameResult,
    StudentPreference,
)


# ==========================================
# CATEGORY ADMIN
# ==========================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "color",
        "order",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    search_fields = ("name",)


# ==========================================
# SUBJECT ADMIN
# ==========================================

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "is_published",
        "order",
    )

    list_filter = (
        "category",
        "is_published",
    )

    search_fields = (
        "name",
        "description",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    list_editable = ("is_published",)

    list_select_related = ("category",)


# ==========================================
# LEARNING LEVEL ADMIN
# ==========================================

@admin.register(LearningLevel)
class LearningLevelAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "order",
    )


# ==========================================
# LEARNING CLASS ADMIN
# ==========================================

@admin.register(LearningClass)
class LearningClassAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "order",
    )

    filter_horizontal = ("subjects",)


# ==========================================
# GAME RESULT ADMIN
# ==========================================

@admin.register(GameResult)
class GameResultAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "game_title",
        "level",
        "points",
        "stars",
        "completed_activities",
        "is_completed",
        "created_at",
    )

    list_filter = (
        "game_slug",
        "level",
        "is_completed",
        "created_at",
    )

    search_fields = (
        "student__username",
        "game_title",
        "game_slug",
    )

    readonly_fields = (
        "session_id",
        "created_at",
    )

    list_per_page = 25

    list_select_related = ("student",)

    ordering = ("-created_at",)

    def has_add_permission(self, request):
        return False

from .models import (
    Assignment,
    AssignmentQuestion,
    AssignmentSubmission,
)


class AssignmentQuestionInline(admin.TabularInline):

    model = AssignmentQuestion

    extra = 1


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "subject",
        "is_published",
        "created_at",
    )

    list_filter = (
        "subject",
        "is_published",
    )

    search_fields = ("title",)

    inlines = [AssignmentQuestionInline]


@admin.register(AssignmentSubmission)
class AssignmentSubmissionAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "assignment",
        "status",
        "marks_awarded",
        "submitted_at",
    )

    list_filter = ("status",)

    search_fields = (
        "student__username",
        "assignment__title",
    )

    readonly_fields = (
        "student",
        "assignment",
        "answers",
        "submitted_at",
        "updated_at",
    )

    def has_add_permission(self, request):
        return False

    def get_readonly_fields(self, request, obj=None):

        fields = list(self.readonly_fields)

        if obj and obj.status == "draft":
            fields += [
                "status",
                "marks_awarded",
                "teacher_feedback",
            ]

        return fields

from .models import QuizResult


@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "quiz",
        "correct_answers",
        "total_questions",
        "percentage",
        "stars",
        "xp",
        "is_completed",
        "created_at",
    )

    list_filter = (
        "quiz",
        "stars",
        "is_completed",
        "created_at",
    )

    search_fields = (
        "student__username",
        "quiz__title",
    )

    readonly_fields = (
        "student",
        "quiz",
        "session_id",
        "total_questions",
        "correct_answers",
        "incorrect_answers",
        "percentage",
        "stars",
        "xp",
        "answers",
        "is_completed",
        "created_at",
    )

    list_per_page = 25

    list_select_related = (
        "student",
        "quiz",
    )

    ordering = ("-created_at",)

    def has_add_permission(self, request):

        return False

    def has_delete_permission(self, request, obj=None):

        return False
from .models import PracticeSession


@admin.register(PracticeSession)
class PracticeSessionAdmin(admin.ModelAdmin):

    list_display = (

        "student",

        "title",

        "practice_type",

        "duration_seconds",

        "created_at",

    )

    list_filter = (

        "practice_type",

        "created_at",

    )

    search_fields = (

        "student__username",

        "title",

    )

    readonly_fields = (

        "student",

        "session_id",

        "practice_type",

        "title",

        "content",

        "drawing_data",

        "duration_seconds",

        "created_at",

    )

    def has_add_permission(self, request):

        return False
@admin.register(StudentPreference)
class StudentPreferenceAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "calm_mode",
        "large_text",
        "voice_language",
        "preferred_level",
        "updated_at",
    )

    list_filter = (
        "calm_mode",
        "large_text",
        "voice_language",
        "preferred_level",
    )

    search_fields = (
        "student__username",
    )

    readonly_fields = (
        "student",
        "updated_at",
    )

    def has_add_permission(self, request):

        return False