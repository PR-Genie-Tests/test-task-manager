from backend.core.user_mgr import UserManager

user_manager = UserManager()

def register(username, email, password):
    try:
        user_id = user_manager.create_user(username, email, password)
        return {"user_id": user_id}
    except Exception as e:
        return {"error": str(e)}
