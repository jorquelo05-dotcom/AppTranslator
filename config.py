# config.py - Configuración de la aplicación

# ============= CONFIGURACIÓN DE RECONOCIMIENTO DE VOZ =============
# Parámetros optimizados para velocidad
SPEECH_RECOGNITION_TIMEOUT = 0.5  # Reducido para detección más rápida
PHRASE_TIME_LIMIT = 3  # Segundos máximos por frase (reducido de 5)
LANGUAGE_CODE = "en-US"  # Código de idioma para Speech Recognition

# ============= CONFIGURACIÓN DE AUDIO =============
AUDIO_RATE = 16000
CHUNK_SIZE = 4000
MIN_AUDIO_LENGTH = 3.5  # segundos
MAX_BUFFER_SECONDS = 6
MIN_VOLUME = 0.005

# ============= CONFIGURACIÓN DE VENTANA =============
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 200
FONT_SIZE = 16

# ============= CONFIGURACIÓN DE TRADUCCIÓN =============
TARGET_LANGUAGE = "es"  # Español
CACHE_TRANSLATIONS = True  # Activar caché de traducciones
CACHE_SIZE = 300  # Número máximo de traducciones en caché
CACHE_TTL = 1800  # Tiempo de vida del caché en segundos (30 min)
TRANSLATION_POOL_SIZE = 2  # Número de workers para traducción paralela

# ============= CONFIGURACIÓN DE THREADING =============
USE_PARALLEL_PROCESSING = True  # Procesar transcripción y traducción en paralelo
MAX_QUEUE_SIZE = 10  # Tamaño máximo de la cola de procesamiento