from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import AccessMixin

class RoleRequiredMixin(AccessMixin):
    """Verify that the current user has the specified role."""
    
    required_roles = None
    permission_denied_message = "You don't have permission to access this page."
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
            
        if self.required_roles and request.user.role not in self.required_roles:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)
    
    def handle_no_permission(self):
        if self.raise_exception:
            raise PermissionDenied(self.permission_denied_message)
        return super().handle_no_permission()