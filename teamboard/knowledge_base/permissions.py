from rest_framework.permissions import BasePermission


class IsAdminCompany(BasePermission):
    """
    Grants access only to authenticated users whose Company role is 'ADMIN'.
    """
    message = "Access restricted to Admin companies."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        try:
            return request.user.company.role == 'ADMIN'
        except Exception:
            return False
