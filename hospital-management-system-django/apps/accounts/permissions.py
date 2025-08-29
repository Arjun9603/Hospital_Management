from rest_framework.permissions import BasePermission, SAFE_METHODS

def user_has_role(user, roles: list[str]) -> bool:
    if not user.is_authenticated:
        return False
    # Use the profile's role; fallback to superuser
    if user.is_superuser:
        return True
    profile = getattr(user, "profile", None)
    return bool(profile and profile.role in roles)

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return user_has_role(request.user, ["ADMIN"])

class IsDoctorOrNurse(BasePermission):
    def has_permission(self, request, view):
        return user_has_role(request.user, ["DOCTOR", "NURSE"])

class ReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS
