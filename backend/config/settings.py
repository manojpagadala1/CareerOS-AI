import os
from pathlib import Path
from dotenv import load_dotenv
from django.core.exceptions import ImproperlyConfigured
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-only-change-me')
IS_VERCEL = os.getenv('VERCEL') == '1'
if IS_VERCEL and SECRET_KEY == 'dev-only-change-me':
 raise ImproperlyConfigured('Set SECRET_KEY in the Vercel project environment.')
DEBUG = os.getenv('DEBUG', 'False' if IS_VERCEL else 'True').lower() == 'true'
ALLOWED_HOSTS = [host.strip() for host in os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',') if host.strip()]
if IS_VERCEL:
 ALLOWED_HOSTS.append('.vercel.app')
 if os.getenv('VERCEL_URL'):
  ALLOWED_HOSTS.append(os.environ['VERCEL_URL'])
INSTALLED_APPS = [
 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes',
 'django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles',
 'rest_framework','corsheaders','core',
]
MIDDLEWARE = [
 'django.middleware.security.SecurityMiddleware','corsheaders.middleware.CorsMiddleware',
 'django.contrib.sessions.middleware.SessionMiddleware','django.middleware.common.CommonMiddleware',
 'django.middleware.csrf.CsrfViewMiddleware','django.contrib.auth.middleware.AuthenticationMiddleware',
 'django.contrib.messages.middleware.MessageMiddleware','django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF='config.urls'
TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[],
 'APP_DIRS':True,'OPTIONS':{'context_processors':['django.template.context_processors.debug',
 'django.template.context_processors.request','django.contrib.auth.context_processors.auth',
 'django.contrib.messages.context_processors.messages']}}]
WSGI_APPLICATION='config.wsgi.application'
DATABASE_URL = os.getenv('DATABASE_URL') or os.getenv('POSTGRES_URL')
if DATABASE_URL:
 import dj_database_url
 DATABASES={'default':dj_database_url.config(default=DATABASE_URL,conn_max_age=600,ssl_require=True)}
elif IS_VERCEL:
 raise ImproperlyConfigured('Connect a PostgreSQL database and set DATABASE_URL in Vercel.')
else:
 DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
LANGUAGE_CODE='en-us'
TIME_ZONE='Asia/Kolkata'
USE_I18N=True
USE_TZ=True
STATIC_URL='static/'
STATIC_ROOT=BASE_DIR/'staticfiles'
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
CORS_ALLOWED_ORIGINS=[
 'http://localhost:5173',
 'http://localhost:5180',
 'http://127.0.0.1:5180',
]
REST_FRAMEWORK={'DEFAULT_PERMISSION_CLASSES':['rest_framework.permissions.AllowAny']}
OPENAI_API_KEY=os.getenv('OPENAI_API_KEY','')
OPENAI_MODEL=os.getenv('OPENAI_MODEL','gpt-4o-mini')
