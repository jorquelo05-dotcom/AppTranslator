# audio_listener.py - Usando SpeechRecognition en lugar de Whisper
import threading
import time
from loguru import logger
import speech_recognition as sr
from config import *

class AudioTranscriber:
    """Captura audio del micrófono usando SpeechRecognition"""
    
    def __init__(self):
        self.running = False
        self.on_text_callback = None
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Ajustar para ruido ambiental
        logger.info("🎤 Calibrando micrófono para ruido ambiental...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        logger.info("✅ Micrófono calibrado")

    def set_text_callback(self, callback):
        """Establecer callback para recibir texto transcrito"""
        self.on_text_callback = callback

    def _listen_loop(self):
        """Bucle principal de escucha"""
        logger.info("🎙️ Iniciando escucha de audio...")
        
        while self.running:
            try:
                logger.debug("🔍 Escuchando...")
                
                # Escuchar audio
                with self.microphone as source:
                    audio = self.recognizer.listen(
                        source, 
                        timeout=1,
                        phrase_time_limit=5  # Máximo 5 segundos por frase
                    )
                
                # Transcribir usando Google Speech Recognition
                logger.debug("🔄 Transcribiendo audio...")
                text = self.recognizer.recognize_google(audio, language="en-US")
                
                if text and len(text.strip()) > 0:
                    logger.info(f"🗣️ Transcripción: {text}")
                    if self.on_text_callback:
                        self.on_text_callback(text)
                        
            except sr.WaitTimeoutError:
                # Timeout normal, continuar escuchando
                continue
            except sr.UnknownValueError:
                logger.debug("❓ No se pudo entender el audio")
            except sr.RequestError as e:
                logger.error(f"🌐 Error de conexión: {e}")
                time.sleep(2)  # Esperar antes de reintentar
            except Exception as e:
                logger.error(f"Error en escucha: {e}")
                time.sleep(1)

    def start(self):
        """Iniciar captura de audio"""
        try:
            self.running = True
            self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
            self.listen_thread.start()
            logger.info("✅ Captura de audio iniciada (SpeechRecognition)")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error al iniciar audio: {e}")
            return False

    def stop(self):
        """Detener captura de audio"""
        self.running = False
        logger.info("🛑 Captura de audio detenida")