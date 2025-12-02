import uuid
import time

sessions = {}

def create_session(user_id):
    session_id = str(uuid.uuid4())
    sessions[session_id] = {
        "user_id": user_id,
        "created_at": time.time(),
        "expires_at": time.time() + 3600
    }
    return session_id

def is_session_valid(session_id):
    session = sessions.get(session_id)
    if not session:
        return False
    return session["expires_at"] > time.time()

def end_session(session_id):
    if session_id in sessions:
        del sessions[session_id]
