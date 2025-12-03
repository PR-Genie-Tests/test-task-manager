roles = {
    "admin": ["read", "write", "delete", "manage"],
    "user": ["read", "write"],
    "guest": ["read"]
}

def get_permissions(role):
    return roles.get(role, [])
