import os

# --- Security ---
# חובה לשנות את זה למפתח רנדומלי חזק ב-Production!
SECRET_KEY = os.getenv('SUPERSET_SECRET_KEY', 'CHANGE_ME_TO_A_COMPLEX_RANDOM_SECRET')

# --- Database ---
SQLALCHEMY_DATABASE_URI = os.getenv('SQLALCHEMY_DATABASE_URI')

# --- Valkey (Redis Compatible) Cache Config ---
# שים לב: Superset משתמשת בספריות פייתון שעדיין משתמשות בפרוטוקול redis://
CACHE_CONFIG = {
    'CACHE_TYPE': 'RedisCache',
    'CACHE_DEFAULT_TIMEOUT': 300,
    'CACHE_KEY_PREFIX': 'superset_cache_',
    'CACHE_REDIS_URL': 'redis://valkey:6379/0'
}
DATA_CACHE_CONFIG = CACHE_CONFIG


# Replace with your actual Redis connection string
RATELIMIT_STORAGE_URI = "redis://valkey:6379/0"

# Optional: Extra configuration for the limiter if needed
#RATELIMIT_STRATEGY = "fixed-window"

# --- Celery Config (Async Tasks) ---
class CeleryConfig(object):
    broker_url = 'redis://valkey:6379/1'
    imports = ('superset.sql_lab', 'superset.tasks',)
    result_backend = 'redis://valkey:6379/1'
    worker_prefetch_multiplier = 1
    task_acks_late = True

CELERY_CONFIG = CeleryConfig

# --- Feature Flags ---
FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
    "ENABLE_TEMPLATE_PROCESSING": True,
    "ENABLE_EXTENSIONS": True,
    "CSV_EXTENSIONS": [".csv", ".tsv", ".txt"],
    "EMBEDDED_SUPERSET": True,  # Enables embedding Superset in iframes
}

PREVENT_UNSAFE_DB_CONNECTIONS = False