"""
Script de prueba para ajustar las posiciones del comprobante
"""
from utils import ComprobanteNequi
from datetime import datetime

# Datos de ejemplo
datos_ejemplo = {
    'para': 'Hilario De La Hoz Caraballo',
    'monto': '11.000,00',
    'numero_nequi': '324 534 8676',
    'fecha': '29 de octubre de 2025 a las 02:25 p. m.',
    'referencia': 'M12756309',
}

# Crear instancia y asignar datos
comprobante = ComprobanteNequi()
comprobante.datos = datos_ejemplo

# Generar imagen
try:
    output = comprobante.generar_comprobante_imagen("test_output.png")
    print(f"✅ Imagen generada: {output}")
    print("\nSi las posiciones no están correctas, edita las coordenadas en utils.py")
    print("Busca las variables y_para, y_cuanto, y_numero, etc. (línea ~60)")
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nAsegúrate de que existe el archivo img/fonfo.jpg")
