# translator.py - Traducción de texto
from loguru import logger
from googletrans import Translator
from config import TARGET_LANGUAGE

class TextTranslator:
    """Traduce texto de inglés a español"""
    
    def __init__(self, dest_lang=TARGET_LANGUAGE):
        self.translator = Translator()
        self.dest_lang = dest_lang
        logger.info(f"Traductor inicializado: inglés → {dest_lang}")

    def translate(self, text):
        """Traducir texto al idioma destino"""
        if not text or not text.strip():
            return ""
            
        try:
            translation = self.translator.translate(text, dest=self.dest_lang)
            return translation.text
        except Exception as e:
            logger.error(f"Error en traducción: {e}")
            return f"[Error: {text}]"