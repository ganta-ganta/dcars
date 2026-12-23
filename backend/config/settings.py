import os, json
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY=os.environ.get("DJANGO_SECRET_KEY","dev-only-change-me")
DEBUG=os.environ.get("DJANGO_DEBUG","1")=="1"
ALLOWED_HOSTS=os.environ.get("DJANGO_ALLOWED_HOSTS","*").split(",")
INSTALLED_APPS=["django.contrib.admin","django.contrib.auth","django.contrib.contenttypes","django.contrib.sessions","django.contrib.messages","django.contrib.staticfiles","cars"]
MIDDLEWARE=["django.middleware.security.SecurityMiddleware","whitenoise.middleware.WhiteNoiseMiddleware","django.contrib.sessions.middleware.SessionMiddleware","django.middleware.common.CommonMiddleware","django.middleware.csrf.CsrfViewMiddleware","django.contrib.auth.middleware.AuthenticationMiddleware","django.contrib.messages.middleware.MessageMiddleware"]
ROOT_URLCONF="config.urls"
TEMPLATES=[{"BACKEND":"django.template.backends.django.DjangoTemplates","DIRS":[],"APP_DIRS":True,"OPTIONS":{"context_processors":["django.template.context_processors.request","django.contrib.auth.context_processors.auth","django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION="config.wsgi.application"
DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":BASE_DIR/"db.sqlite3"}}
STATIC_URL="static/";STATIC_ROOT=BASE_DIR/"staticfiles"
LOGIN_URL="/login/";LOGIN_REDIRECT_URL="/dashboard/";LOGOUT_REDIRECT_URL="/"
DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"
# Firebase Admin SDK (optional): set FIREBASE_CREDENTIALS_JSON or _PATH in env
FIREBASE_CREDENTIALS_JSON=os.environ.get("FIREBASE_CREDENTIALS_JSON","")
FIREBASE_CREDENTIALS_PATH=os.environ.get("FIREBASE_CREDENTIALS_PATH","")
