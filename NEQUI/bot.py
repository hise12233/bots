import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ConversationHandler
import config
from handlers import (
    start, help_command, cancelar, procesar_mensaje,
    ESPERANDO_NOMBRE, ESPERANDO_NUMERO, ESPERANDO_MONTO
)

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    """Función principal del bot"""
    
    if not config.TELEGRAM_BOT_TOKEN:
        logger.error("No se encontró el token del bot. Configura el archivo .env")
        return
    
    # Crear aplicación
    application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    
    # Manejador de conversación
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            ESPERANDO_NOMBRE: [MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_mensaje)],
            ESPERANDO_NUMERO: [MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_mensaje)],
            ESPERANDO_MONTO: [MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_mensaje)],
        },
        fallbacks=[CommandHandler('cancelar', cancelar)],
    )
    
    # Registrar handlers
    application.add_handler(conv_handler)
    application.add_handler(CommandHandler("help", help_command))
    
    # Iniciar bot
    logger.info("Bot iniciado correctamente")
    application.run_polling(allowed_updates=None)

if __name__ == '__main__':
    main()
