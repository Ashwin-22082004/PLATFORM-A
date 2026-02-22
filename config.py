import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "supersecretkey"

DATABASE = os.path.join(BASE_DIR, "database/users.db")

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static/uploads")

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

EMAIL_ADDRESS = "ashwinshanmugam8@gmail.com"
EMAIL_PASSWORD = "imqjlivagyaykmdt"