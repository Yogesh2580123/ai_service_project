from rest_framework.permissions  import BasePermission, SAFE_METHODS


class UserPostPermission(BasePermission):
    message = "You can only view and edit your own posts. Delete is not allowed."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        role = getattr(request.user, "role", "user")

        # Level 4: super-admin -> full access (own + everyone's posts, including DELETE)
        if role == "super-admin":
            return True
        
        # 1. Own post: user & sub-admin can view and edit, NOT delete
        if obj.author == request.user:
            if request.method == "DELETE":
                self.message = "Only super-admin can delete their own post."
                return False
            return True


        author_role = getattr(obj.author, "role", None)
        # Level 2: sub-admin -> View + Delete ONLY 'user' posts
        if role == "sub-admin" and author_role == "user":
            if request.method in SAFE_METHODS or request.method == "DELETE":
                return True
            self.message = "Sub-admin can only view and delete user posts. Editing is not allowed."
            return False


        # Level 3: admin -> View + Delete ONLY 'user' & 'sub-admin' posts
        if role == "admin" and author_role in {"user", "sub-admin"}:
            if request.method in SAFE_METHODS or request.method == "DELETE":
                return True
            self.message = "Admin can only view and delete user/sub-admin posts. Editing is not allowed"
            return False


        self.message = "You do not have permission to access this post."
        return False
        


class IsAdminOrSuperAdmin(BasePermission):
    message = "Only admin or super-admin can view post statistics."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and getattr(request.user, "role", None) in {"admin", "super-admin"})


class IsSuperAdmin(BasePermission):
    message = "only super admin can restore deleted posts"

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticate and getattr(request.user, "role", None)=="super-admin")
    