"""
==================================================
  ⚙️ إعدادات المشروع الرئيسية
  غيّر فقط الأماكن المعلّمة بـ ⚠️
==================================================
"""
from pathlib import Path
from datetime import timedelta
import os
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

# ⚠️ مفاتيح الـ APIs الخارجية (من متغيرات البيئة بوضع الإنتاج، أو قيم افتراضية للتطوير)
REPLICATE_API_KEY = os.environ.get("REPLICATE_API_KEY", "r8_ac5YUm3P0TJEObhmY4NcPEbR3o1S3X00vyEw1")

NVIDIA_API_KEY   = os.environ.get("NVIDIA_API_KEY", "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")
NVIDIA_BASE_URL  = os.environ.get("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
NVIDIA_MODEL     = os.environ.get("NVIDIA_MODEL", "qwen/qwen3-235b-a22b")

HF_API_KEY       = os.environ.get("HF_API_KEY", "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")
HF_MODEL_URL     = os.environ.get("HF_MODEL_URL", "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0")

SECRET_KEY = os.environ.get("SECRET_KEY", "django-insecure-fashion-ai-2026-xk9#mq@p!z$v&w3n*l8e%h7j")

DEBUG = os.environ.get("DEBUG", "True") == "True"
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'cloudinary_storage', # جديد لتخزين الصور السحابي
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'cloudinary', # جديد لتخزين الصور السحابي
    'rest_framework',
    'corsheaders',
    'accounts',
    'designs',
    'ai_generate',
    'orders',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware', # جديد لتقديم الملفات الثابتة بكفاءة في الإنتاج
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [],
    'APP_DIRS': True,
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
        ],
    },
}]

WSGI_APPLICATION = 'config.wsgi.application'

# ربط قاعدة بيانات Neon PostgreSQL في الإنتاج، أو SQLite محلياً للتطوير
DATABASES = {
    'default': dj_database_url.config(
        default=f'sqlite:///{BASE_DIR / "db.sqlite3"}',
        conn_max_age=600
    )
}

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
CORS_ALLOW_ALL_ORIGINS = True

CLAUDE_API_KEY     = os.environ.get('CLAUDE_API_KEY', 'your-claude-api-key')
NANOBANANA_API_KEY = os.environ.get('NANOBANANA_API_KEY', 'your-nanobanana-api-key')
NANOBANANA_URL     = os.environ.get('NANOBANANA_URL', 'https://api.nanobanana.com/generate')

MEDIA_URL  = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

STATIC_URL  = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# إعداد التخزين السحابي للصور (Cloudinary) في الإنتاج فقط لتسهيل التطوير المحلي
if os.environ.get('CLOUDINARY_CLOUD_NAME'):
    CLOUDINARY_STORAGE = {
        'CLOUD_NAME': os.environ.get('CLOUDINARY_CLOUD_NAME'),
        'API_KEY': os.environ.get('CLOUDINARY_API_KEY'),
        'API_SECRET': os.environ.get('CLOUDINARY_API_SECRET'),
    }
    STORAGES = {
        "default": {
            "BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
else:
    STORAGES = {
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'ar'
TIME_ZONE = 'Asia/Riyadh'
USE_I18N = True
USE_TZ = True
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
AUTH_USER_MODEL = 'accounts.User'
WSGI_APPLICATION = 'config.wsgi.application'

POLLINATIONS_ENABLED = True