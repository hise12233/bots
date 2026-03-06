import os
import random
from datetime import datetime
import pytz
from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode
from utils import ComprobanteNequi

# Estados de la conversación
ESPERANDO_NOMBRE, ESPERANDO_NUMERO, ESPERANDO_MONTO = range(3)

def esta_en_horario():
    """Verifica si el bot está en horario de uso (hora de Colombia)"""
    # Zona horaria de Colombia
    tz_colombia = pytz.timezone('America/Bogota')
    ahora = datetime.now(tz_colombia)
    hora_actual = ahora.hour
    
    # Horarios permitidos: 9am-11am (9-10) y 3pm-5pm (15-16)
    horario_manana = 9 <= hora_actual < 11
    horario_tarde = 15 <= hora_actual < 17
    
    return horario_manana or horario_tarde

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /start - Inicia el proceso de creación del comprobante"""
    
    # Verificar horario
    if not esta_en_horario():
        mensaje_fuera_horario = (
            "⏰ Fuera de horario\n\n"
            "El bot está disponible en los siguientes horarios (hora de Colombia):\n\n"
            "🌅 Mañana: 9:00 AM - 11:00 AM\n"
            "🌆 Tarde: 3:00 PM - 5:00 PM\n\n"
            "Por favor, regresa en el horario de atención.\n\n"
            "🔗 Únete a nuestro grupo oficial:\n"
            "https://t.me/+6RWI0CqV_Z5kYmY5"
        )
        await update.message.reply_text(mensaje_fuera_horario)
        return
    
    mensaje = (
        "👋 ¡Hola! Soy el bot generador de comprobantes Nequi.\n\n"
        "🔗 Únete a nuestro grupo oficial:\n"
        "https://t.me/+6RWI0CqV_Z5kYmY5\n\n"
        "📝 Voy a pedirte algunos datos para crear el comprobante:\n\n"
        "Empecemos...\n\n"
        "👤 ¿Cuál es el nombre del destinatario?"
    )
    await update.message.reply_text(mensaje)
    context.user_data['estado'] = ESPERANDO_NOMBRE
    return ESPERANDO_NOMBRE

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /help"""
    mensaje = (
        "ℹ️ *Ayuda del Bot*\n\n"
        "Este bot genera comprobantes de Nequi.\n\n"
        "Comandos:\n"
        "/start - Crear un nuevo comprobante\n"
        "/cancelar - Cancelar el proceso actual\n"
        "/help - Mostrar esta ayuda\n\n"
        "El bot te pedirá:\n"
        "1️⃣ Nombre del destinatario\n"
        "2️⃣ Número de celular\n"
        "3️⃣ Monto a enviar\n\n"
        "Luego generará automáticamente el comprobante."
    )
    await update.message.reply_text(mensaje, parse_mode=ParseMode.MARKDOWN)

async def cancelar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Cancela el proceso actual"""
    context.user_data.clear()
    await update.message.reply_text(
        "❌ Proceso cancelado.\n\n"
        "Usa /start para crear un nuevo comprobante."
    )

async def procesar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Procesa los mensajes según el estado actual"""
    
    # Verificar horario si hay una conversación activa
    if not esta_en_horario():
        context.user_data.clear()
        mensaje_fuera_horario = (
            "⏰ Fuera de horario\n\n"
            "El bot está disponible en los siguientes horarios (hora de Colombia):\n\n"
            "🌅 Mañana: 9:00 AM - 11:00 AM\n"
            "🌆 Tarde: 3:00 PM - 5:00 PM\n\n"
            "Por favor, regresa en el horario de atención."
        )
        await update.message.reply_text(mensaje_fuera_horario)
        return
    
    estado = context.user_data.get('estado')
    
    if estado == ESPERANDO_NOMBRE:
        return await recibir_nombre(update, context)
    elif estado == ESPERANDO_NUMERO:
        return await recibir_numero(update, context)
    elif estado == ESPERANDO_MONTO:
        return await recibir_monto(update, context)
    else:
        await update.message.reply_text(
            "Usa /start para crear un comprobante."
        )

async def recibir_nombre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Recibe el nombre del destinatario"""
    nombre = update.message.text.strip()
    
    if len(nombre) < 3:
        await update.message.reply_text(
            "⚠️ El nombre es muy corto. Por favor, ingresa un nombre válido:"
        )
        return ESPERANDO_NOMBRE
    
    context.user_data['nombre'] = nombre
    context.user_data['estado'] = ESPERANDO_NUMERO
    
    await update.message.reply_text(
        f"✅ Nombre: {nombre}\n\n"
        "📱 Ahora ingresa el número de celular (10 dígitos):"
    )
    return ESPERANDO_NUMERO

async def recibir_numero(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Recibe el número de celular"""
    numero = update.message.text.strip().replace(' ', '').replace('-', '')
    
    # Validar que sean 10 dígitos
    if not numero.isdigit() or len(numero) != 10:
        await update.message.reply_text(
            "⚠️ Número inválido. Debe tener 10 dígitos.\n"
            "Ejemplo: 3245348676\n\n"
            "Por favor, ingresa el número nuevamente:"
        )
        return ESPERANDO_NUMERO
    
    # Formatear número: 324 534 8676
    numero_formateado = f"{numero[:3]} {numero[3:6]} {numero[6:]}"
    
    context.user_data['numero'] = numero_formateado
    context.user_data['estado'] = ESPERANDO_MONTO
    
    await update.message.reply_text(
        f"✅ Número: {numero_formateado}\n\n"
        "💰 Ahora ingresa el monto a enviar:\n"
        "Ejemplo: 11000 o 11000.00"
    )
    return ESPERANDO_MONTO

async def recibir_monto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Recibe el monto y genera el comprobante"""
    monto_texto = update.message.text.strip().replace('$', '').replace(',', '').replace(' ', '')
    
    try:
        monto = float(monto_texto)
        if monto <= 0:
            raise ValueError("Monto debe ser mayor a 0")
    except:
        await update.message.reply_text(
            "⚠️ Monto inválido. Ingresa solo números.\n"
            "Ejemplo: 11000 o 11000.00\n\n"
            "Por favor, ingresa el monto nuevamente:"
        )
        return ESPERANDO_MONTO
    
    # Formatear monto
    monto_formateado = f"{monto:,.2f}".replace(',', '.')
    
    await update.message.reply_text("⏳ Generando comprobante...")
    
    try:
        # Generar referencia aleatoria
        referencia = f"M{random.randint(10000000, 99999999)}"
        
        # Obtener fecha actual
        fecha_actual = datetime.now()
        meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
                'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
        fecha_formateada = f"{fecha_actual.day} de {meses[fecha_actual.month-1]} de {fecha_actual.year} a las {fecha_actual.strftime('%I:%M')} {'a' if fecha_actual.hour < 12 else 'p'}. m."
        
        # Crear datos del comprobante
        datos = {
            'para': context.user_data['nombre'],
            'monto': monto_formateado,
            'numero_nequi': context.user_data['numero'],
            'fecha': fecha_formateada,
            'referencia': referencia,
            'es_nequi': True
        }
        
        # Generar imagen
        user_id = update.effective_user.id
        output_path = f"comprobante_{user_id}_{referencia}.png"
        
        comprobante = ComprobanteNequi(None)
        comprobante.datos = datos
        comprobante.generar_comprobante_imagen(output_path)
        
        # Enviar imagen
        with open(output_path, 'rb') as img:
            await update.message.reply_photo(
                photo=img,
                caption=(
                    "✅ *Comprobante generado*\n\n"
                    f"👤 Para: {datos['para']}\n"
                    f"💰 Monto: ${datos['monto']}\n"
                    f"📱 Número: {datos['numero_nequi']}\n"
                    f"🔢 Referencia: `{datos['referencia']}`\n"
                    f"📅 Fecha: {datos['fecha']}"
                ),
                parse_mode=ParseMode.MARKDOWN
            )
        
        # Limpiar archivo temporal
        if os.path.exists(output_path):
            os.remove(output_path)
        
        # Limpiar datos del usuario
        context.user_data.clear()
        
        await update.message.reply_text(
            "✨ ¡Listo! Usa /start para crear otro comprobante."
        )
        
    except Exception as e:
        await update.message.reply_text(
            f"❌ Error al generar el comprobante: {str(e)}\n\n"
            "Usa /start para intentar nuevamente."
        )
        context.user_data.clear()
    
    return None
