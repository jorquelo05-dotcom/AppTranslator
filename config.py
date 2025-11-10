# config.py - Configuración de la aplicación

# Configuración del modelo de Whisper
MODEL_SIZE = "large"  # "tiny", "base", "small", "medium", "large"

# Configuración de audio
AUDIO_RATE = 16000
CHUNK_SIZE = 4000
MIN_AUDIO_LENGTH = 3.5  # segundos
MAX_BUFFER_SECONDS = 6
MIN_VOLUME = 0.005

# config.py - Configuración de la aplicación

# Configuración de la ventana
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 200
FONT_SIZE = 16

# Idioma de destino para traducción
TARGET_LANGUAGE = "es"  # Español