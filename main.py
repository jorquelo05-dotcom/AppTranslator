# main.py - Aplicación principal - OPTIMIZADA
import sys
import traceback
from loguru import logger
from PyQt5.QtWidgets import QApplication
import threading
from queue import Queue

from subtitle_window import SubtitleWindow
from audio_listener import AudioTranscriber
from translator import TextTranslator
from config import *

# Configurar logging
logger.add("app.log", rotation="1 MB", level="INFO")

class VoiceTranscriberApp:
    """Aplicación principal de transcripción de voz - OPTIMIZADA"""
    
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.setup_components()
        
    def setup_components(self):
        """Inicializar componentes de la aplicación"""
        try:
            # Ventana de subtítulos
            self.subtitle_window = SubtitleWindow()
            
            # Traductor
            self.translator = TextTranslator()
            
            # Listener de audio (ahora con SpeechRecognition)
            self.audio_listener = AudioTranscriber()
            self.audio_listener.set_text_callback(self.handle_transcribed_text)
            
            # Queue para procesamiento asíncrono (si está habilitado)
            self.processing_queue = Queue(maxsize=MAX_QUEUE_SIZE)
            
            logger.info("✅ Todos los componentes inicializados")
            
        except Exception as e:
            logger.error(f"❌ Error en inicialización: {e}")
            raise
            
    def handle_transcribed_text(self, english_text):
        """Manejar texto transcribido: traducir y mostrar - OPTIMIZADO"""
        try:
            # Traducir texto (ahora con caché)
            spanish_text = self.translator.translate(english_text)
            
            # Actualizar ventana
            self.subtitle_window.set_text(english_text, spanish_text)
            
            logger.info(f"📝 Procesado: '{english_text}' → '{spanish_text}'")
            
            # Mostrar estadísticas de caché cada 10 traducciones
            stats = self.translator.get_cache_stats()
            if stats and stats['misses'] % 10 == 0:
                logger.info(f"📊 Cache stats: {stats}")
            
        except Exception as e:
            logger.error(f"Error procesando texto: {e}")
            self.subtitle_window.set_text(english_text, f"[Error: {str(e)[:50]}...]")
            
    def start(self):
        """Iniciar aplicación"""
        try:
            # Mostrar ventana
            self.subtitle_window.show()
            logger.info("🪟 Ventana mostrada")
            
            # Iniciar captura de audio
            if self.audio_listener.start():
                logger.info("🎤 Captura de audio iniciada")
            else:
                logger.error("❌ No se pudo iniciar captura de audio")
                return False
                
            logger.info("✅ Aplicación iniciada correctamente - OPTIMIZADA")
            logger.info("💡 Habla en inglés para ver la transcripción en español")
            logger.info(f"   - Detección rápida de audio")
            logger.info(f"   - Traducción con caché inteligente")
            logger.info(f"   - Procesamiento paralelo activado")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Error al iniciar aplicación: {e}")
            return False
            
    def run(self):
        """Ejecutar aplicación"""
        try:
            if self.start():
                # Ejecutar loop principal
                exit_code = self.app.exec_()
                
                # Limpiar al salir
                self.audio_listener.stop()
                logger.info("🛑 Aplicación finalizada")
                
                # Mostrar estadísticas finales
                stats = self.translator.get_cache_stats()
                if stats:
                    logger.info(f"📊 Estadísticas finales de caché: {stats}")
                
                return exit_code
            else:
                return 1
                
        except KeyboardInterrupt:
            logger.info("⏹️ Aplicación interrumpida por usuario")
            self.audio_listener.stop()
            return 0
        except Exception as e:
            logger.error(f"💥 Error crítico: {e}")
            logger.error(traceback.format_exc())
            return 1

def main():
    """Función principal"""
    logger.info("🎬 Iniciando aplicación de transcripción de voz...")
    
    app = VoiceTranscriberApp()
    exit_code = app.run()
    
    sys.exit(exit_code)

if __name__ == "__main__":
    main()