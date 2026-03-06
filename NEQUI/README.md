# Bot de Telegram - Generador de Comprobantes Nequi

Bot de Telegram para generar comprobantes de envíos de Nequi con formato personalizado.

## Características

- 🎨 Genera comprobante con diseño personalizado
- 👤 Solicita nombre del destinatario
- � Soliacita número de celular
- �  Solicita monto de la transacción
- � Generta referencia automáticamente
- � Agrnega fecha y hora actual
- �  Genera código QR con la referencia
- ✅ Validación de datos ingresados

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Configurar variables de entorno:
   - Copiar `.env.example` a `.env`
   - Agregar tu token de bot de Telegram (obtenerlo de @BotFather)

3. Asegurarse de tener el fondo en `img/fonfo.jpg`

4. Ejecutar el bot:
```bash
python bot.py
```

## Uso

1. Inicia el bot con `/start`
2. El bot te pedirá:
   - Nombre del destinatario
   - Número de celular (10 dígitos)
   - Monto a enviar
3. El bot generará automáticamente:
   - Referencia única
   - Fecha y hora actual
   - Código QR
4. Recibirás la imagen del comprobante generado

## Probar sin el bot

Puedes probar la generación de comprobantes sin usar Telegram:

```bash
python test_comprobante.py
```

Esto generará una imagen de prueba llamada `test_output.png` con datos de ejemplo.

## Ajustar posiciones del texto

Si el texto no queda en las posiciones correctas, edita el archivo `utils.py` y modifica las variables:
- `y_para`, `y_cuanto`, `y_numero`, `y_fecha`, `y_referencia`, `y_disponible`
- `x_label`, `x_valor`
- `qr_x`, `qr_y` (posición del código QR)

## Comandos

- `/start` - Crear un nuevo comprobante
- `/cancelar` - Cancelar el proceso actual
- `/help` - Mostrar ayuda

## Notas

- El fondo debe estar en `img/fonfo.jpg`
- La referencia se genera automáticamente (formato: M12345678)
- La fecha y hora se toman del momento de creación
- El número debe tener 10 dígitos
