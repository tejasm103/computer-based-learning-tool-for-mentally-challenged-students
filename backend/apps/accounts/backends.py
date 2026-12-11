
from django.contrib.auth.backends import ModelBackend
from .models import User


class ApprovedUserBackend(ModelBackend):

    def user_can_authenticate(self, user):

        if not super().user_can_authenticate(user):
            return False

        if user.is_superuser:
            return True

        return (
            user.approval_status
            == User.ApprovalStatus.APPROVED
        )
