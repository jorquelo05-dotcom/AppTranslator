# audio_listener.py - Usando SpeechRecognition en lugar de Whisper
import threading
import time
from loguru import logger
import speech_recognition as sr
from config import *

class AudioTranscriber:
    """Captura audio del micrófono usando SpeechRecognition - OPTIMIZADO"""
    
    def __init__(self):
        self.running = False
        self.on_text_callback = None
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Optimizaciones para mejor velocidad
        # Reducir valores para detección más rápida
        self.recognizer.energy_threshold = 4000  # Más sensible
        self.recognizer.dynamic_energy_threshold = True
        
        # Ajustar para ruido ambiental
        logger.info("🎤 Calibrando micrófono para ruido ambiental...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)  # Reducido a 1 segundo
        logger.info("✅ Micrófono calibrado")

    def set_text_callback(self, callback):
        """Establecer callback para recibir texto transcrito"""
        self.on_text_callback = callback

    def _listen_loop(self):
        """Bucle principal de escucha - OPTIMIZADO"""
        logger.info("🎙️ Iniciando escucha de audio...")
        
        retry_count = 0
        max_retries = 3
        
        while self.running:
            try:
                logger.debug("🔍 Escuchando...")
                
                # Escuchar audio - OPTIMIZACIONES:
                # - timeout reducido para respuesta más rápida
                # - phrase_time_limit reducido de 5 a 3 segundos
                with self.microphone as source:
                    audio = self.recognizer.listen(
                        source, 
                        timeout=SPEECH_RECOGNITION_TIMEOUT,  # 0.5 segundos
                        phrase_time_limit=PHRASE_TIME_LIMIT  # 3 segundos máximo
                    )
                
                # Transcribir usando Google Speech Recognition
                logger.debug("🔄 Transcribiendo audio...")
                text = self.recognizer.recognize_google(
                    audio, 
                    language=LANGUAGE_CODE  # "en-US"
                )
                
                if text and len(text.strip()) > 0:
                    logger.info(f"🗣️ Transcripción: {text}")
                    retry_count = 0  # Reset retry counter
                    if self.on_text_callback:
                        self.on_text_callback(text)
                        
            except sr.WaitTimeoutError:
                # Timeout normal, continuar escuchando sin delay
                continue
            except sr.UnknownValueError:
                logger.debug("❓ No se pudo entender el audio")
                continue
            except sr.RequestError as e:
                logger.error(f"🌐 Error de conexión: {e}")
                
                # Reintentos con backoff exponencial
                retry_count += 1
                if retry_count <= max_retries:
                    wait_time = min(2 ** retry_count, 30)  # Max 30 segundos
                    logger.info(f"🔄 Reintentando en {wait_time}s (intento {retry_count}/{max_retries})...")
                    time.sleep(wait_time)
                else:
                    logger.error("❌ Máximo de reintentos alcanzado")
                    time.sleep(5)
                    retry_count = 0
                    
            except Exception as e:
                logger.error(f"Error en escucha: {e}")
                time.sleep(1)

    def start(self):
        """Iniciar captura de audio"""
        try:
            self.running = True
            self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
            self.listen_thread.start()
            logger.info("✅ Captura de audio iniciada (SpeechRecognition - OPTIMIZADO)")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error al iniciar audio: {e}")
            return False

    def stop(self):
        """Detener captura de audio"""
        self.running = False
        logger.info("🛑 Captura de audio detenida")