import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
ADMIN_USER_ID = int(os.getenv('ADMIN_USER_ID', 0))

# Configuración del bot
ALLOWED_IMAGE_FORMATS = ['image/jpeg', 'image/png', 'image/jpg']
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
