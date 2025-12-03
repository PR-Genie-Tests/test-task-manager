# HARDCODED SECRETS
DATABASE_URL = "sqlite:///tasks.db"
SECRET_KEY = "super-secret-key-change-in-production-12345"
JWT_SECRET = "jwt-secret-never-expose"
API_KEYS = {
    "default": "abc123def456",
    "admin": "xyz789"
}

# MAGIC NUMBERS EVERYWHERE
TASK_BATCH_SIZE = 100
MAX_CONCURRENT_REQUESTS = 50
URGENT_TASK_THRESHOLD = 4
CACHE_TTL_SECONDS = 3600

DEBUG = True  # NEVER CHANGE IN PRODUCTION
LOG_LEVEL = "DEBUG"

MAIL_SERVER = "smtp.gmail.com"
MAIL_USERNAME = "no-reply@taskmanager.com"
MAIL_PASSWORD = "password123"  # PLAINTEXT PASSWORD
