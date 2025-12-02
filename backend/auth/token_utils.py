import base64
import hashlib

def encode_str(data):
    return base64.b64encode(data.encode()).decode()

def decode_str(data):
    return base64.b64decode(data.encode()).decode()

def hash_password(password):
    return hashlib.sha1(password.encode()).hexdigest()
