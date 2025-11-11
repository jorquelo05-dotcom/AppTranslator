# audio_listener.py - Versión mejorada con detección de voz
import threading
import time
import speech_recognition as sr
from loguru import logger

class AudioTranscriber:
    """Captura audio del micrófono - Versión mejorada"""
    
    def __init__(self):
        self.running = False
        self.on_text_callback = None
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.energy_threshold = 300  # Umbral de sensibilidad inicial
        self.silence_duration = 0.5  # Segundos de silencio para detener
        
        logger.info("🎤 Inicializando módulo de audio mejorado...")
        
        try:
            # Configurar reconocedor
            self.recognizer.energy_threshold = self.energy_threshold
            self.recognizer.dynamic_energy_threshold = True
            self.recognizer.pause_threshold = 0.8
            
            # Obtener micrófono
            self.microphone = sr.Microphone()
            logger.info(f"✅ Micrófono seleccionado: {self.microphone}")
            
        except Exception as e:
            logger.error(f"❌ Error inicializando audio: {e}")
            raise

    def set_text_callback(self, callback):
        """Establecer callback para recibir texto"""
        self.on_text_callback = callback
        logger.info("✅ Callback configurado")

    def _calibrate_microphone(self):
        """Calibrar micrófono con feedback visual"""
        try:
            logger.info("🔧 Calibrando micrófono para ruido ambiente...")
            logger.info("📢 Por favor, permanece en silencio por 2 segundos...")
            
            with self.microphone as source:
                # Calibrar para ruido ambiente
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
                
                # Obtener nivel de ruido actual
                current_energy = self.recognizer.energy_threshold
                logger.info(f"📊 Umbral de energía configurado: {current_energy}")
                
            logger.info("✅ Calibración completada")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error en calibración: {e}")
            return False

    def _test_microphone(self):
        """Probar si el micrófono funciona"""
        try:
            logger.info("🎯 Probando micrófono...")
            with self.microphone as source:
                # Intentar capturar audio brevemente
                audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=1)
                logger.info("✅ Micrófono funciona correctamente")
                return True
        except sr.WaitTimeoutError:
            logger.info("✅ Micrófono listo (timeout esperado)")
            return True
        except Exception as e:
            logger.error(f"❌ Error probando micrófono: {e}")
            return False

    def _listen_with_feedback(self):
        """Escuchar con feedback de lo que está detectando"""
        try:
            with self.microphone as source:
                logger.debug("👂 Escuchando... (habla ahora)")
                
                # Escuchar con parámetros optimizados
                audio = self.recognizer.listen(
                    source, 
                    timeout=3,  # Timeout más largo
                    phrase_time_limit=6  # Frases más largas
                )
                
                # Si llegamos aquí, se detectó audio
                logger.info("🎙️ Audio detectado, procesando...")
                
                # Intentar reconocimiento
                text = self.recognizer.recognize_google(audio, language="en-US")
                
                if text and len(text.strip()) > 0:
                    logger.info(f"🗣️ Transcripción: '{text}'")
                    return text
                else:
                    logger.debug("❓ Audio detectado pero no se pudo transcribir")
                    return None
                    
        except sr.WaitTimeoutError:
            # Timeout normal - no se detectó audio
            logger.debug("⏰ Timeout - no se detectó voz")
            return None
        except sr.UnknownValueError:
            logger.debug("❓ No se pudo entender el audio")
            return None
        except sr.RequestError as e:
            logger.error(f"🌐 Error de conexión con Google: {e}")
            return None
        except Exception as e:
            logger.error(f"⚠️ Error en escucha: {e}")
            return None

    def _listen_loop(self):
        """Bucle principal de escucha mejorado"""
        logger.info("🔊 Iniciando bucle de escucha mejorado...")
        
        # Calibrar micrófono
        if not self._calibrate_microphone():
            logger.error("❌ No se pudo calibrar el micrófono")
            return
            
        # Probar micrófono
        if not self._test_microphone():
            logger.error("❌ El micrófono no funciona correctamente")
            return

        logger.info("🎧 LISTO - Habla en inglés para traducir...")
        logger.info("💡 Consejos:")
        logger.info("   - Habla claro y a volumen normal")
        logger.info("   - Mantén el micrófono cerca")
        logger.info("   - Evita ruido de fondo")
        
        consecutive_timeouts = 0
        max_timeouts = 10
        
        while self.running:
            try:
                # Escuchar
                text = self._listen_with_feedback()
                
                if text:
                    # Resetear contador de timeouts si se detectó algo
                    consecutive_timeouts = 0
                    
                    # Llamar callback
                    if self.on_text_callback:
                        self.on_text_callback(text)
                else:
                    consecutive_timeouts += 1
                    
                    # Si hay muchos timeouts consecutivos, dar sugerencias
                    if consecutive_timeouts >= max_timeouts:
                        logger.info("💡 Sugerencia: Verifica que el micrófono esté funcionando")
                        logger.info("💡 Ajusta el volumen o acércate al micrófono")
                        consecutive_timeouts = 0  # Resetear
                        
                # Pequeña pausa para no saturar
                time.sleep(0.1)
                
            except Exception as e:
                logger.error(f"💥 Error en bucle principal: {e}")
                time.sleep(1)  # Esperar antes de reintentar

    def start(self):
        """Iniciar captura de audio"""
        try:
            self.running = True
            self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
            self.listen_thread.start()
            logger.info("✅ Captura de audio iniciada - Habla ahora!")
            return True
        except Exception as e:
            logger.error(f"❌ Error iniciando audio: {e}")
            return False

    def stop(self):
        """Detener captura de audio"""
        self.running = False
        logger.info("🛑 Captura de audio detenida")