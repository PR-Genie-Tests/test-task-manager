def check_permission(user_role, permission):
    from backend.auth.role_mgr import get_permissions
    return permission in get_permissions(user_role)
