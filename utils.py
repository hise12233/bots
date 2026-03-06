import os
from PIL import Image, ImageDraw, ImageFont

class ComprobanteNequi:
    """Clase para generar comprobantes de Nequi"""
    
    def __init__(self, image_path=None):
        self.image_path = image_path
        self.datos = {}
    
    def generar_comprobante_imagen(self, output_path="comprobante_generado.png"):
        """Genera la imagen del comprobante con el fondo"""
        
        # Cargar el fondo
        fondo = Image.open("img/fonfo.jpg")
        draw = ImageDraw.Draw(fondo)
        
        # Intentar cargar fuentes
        try:
            font_valor = ImageFont.truetype("arial.ttf", 26)
            font_monto = ImageFont.truetype("arial.ttf", 24)
        except:
            try:
                font_valor = ImageFont.truetype("Arial.ttf", 26)
                font_monto = ImageFont.truetype("Arial.ttf", 24)
            except:
                font_valor = ImageFont.load_default()
                font_monto = ImageFont.load_default()
        
        # Color del texto (gris oscuro)
        color_valor = (60, 60, 60)
        
        # Posiciones ajustadas
        # Para (nombre del destinatario)
        draw.text((50, 620), self.datos.get('para', ''), fill=color_valor, font=font_valor)
        
        # ¿Cuánto? (monto)
        draw.text((70, 707), self.datos.get('monto', '0,00'), fill=color_valor, font=font_monto)
        
        # Número Nequi
        draw.text((50, 795), self.datos.get('numero_nequi', ''), fill=color_valor, font=font_valor)
        
        # Fecha
        draw.text((50, 880), self.datos.get('fecha', ''), fill=color_valor, font=font_valor)
        
        # Referencia
        draw.text((50, 965), self.datos.get('referencia', ''), fill=color_valor, font=font_valor)
        
        # Guardar imagen con máxima calidad
        fondo.save(output_path, quality=95, optimize=False)
        return output_path
