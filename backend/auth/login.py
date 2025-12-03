from backend.core.user_mgr import UserManager
from backend.auth.jwt_handler import encode_token

user_manager = UserManager()

def login(email, password):
    user = user_manager.authenticate(email, password)
    if user is None:
        return {"error": "Invalid credentials"}
    token = encode_token(user["id"])
    return {"token": token, "user_id": user["id"]}
