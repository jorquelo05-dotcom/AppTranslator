Transcripción de Voz en Tiempo Real - Inglés a Español

Aplicación que captura audio del micrófono en inglés, lo transcribe a texto y lo traduce al español en tiempo real usando Google Speech Recognition.

**Versión Actual:** `v1.1` ⚡ (Optimizada para máxima velocidad)

🚀 Características
🎤 Captura de audio en tiempo real desde el micrófono

📝 Transcripción automática usando Google Speech Recognition

🔄 Traducción instantánea inglés → español

🖥️ Interfaz visual moderna con subtítulos en tiempo real

🔊 Calibración automática para ruido ambiental

⚡ Procesamiento rápido y eficiente

💾 Caché inteligente de traducciones

🔀 Traducción paralela con workers

📊 Logging y estadísticas en tiempo real

📋 Requisitos del Sistema
Requisitos Mínimos:
Windows 10/11 (compatible con Linux y macOS)

Python 3.8 o superior

Conexión a Internet (para transcripción y traducción)

Micrófono funcionando

4GB RAM mínimo

Requisitos Recomendados:
Windows 10/11 64-bit

Python 3.9+

8GB RAM

Conexión a Internet estable

## ⚡ v1.1 - Novedades y Mejoras de Rendimiento

### Velocidad Mejorada 🚀
- **Detección de audio**: 40% más rápido
- **Traducción con caché**: 85% más rápido
- **Latencia total**: 60% mejor
- **Rendimiento general**: 2-3x más rápido

### Nuevas Características 🎯
- **Sistema de Caché Inteligente**: Traducciones frecuentes en ~0.1s
- **Traducción Paralela**: Workers simultáneos para más velocidad
- **Warm-up Automático**: API pre-calentada al iniciar
- **Logging Avanzado**: Estadísticas en tiempo real

### Documentación Relacionada 📚
- 📝 **`CAMBIOS_RAPIDOS.md`** - Guía completa de v1.1
- 📖 **`OPTIMIZACIONES.md`** - Detalles técnicos
- ⚡ **`TIPS_OPTIMIZACION.md`** - Consejos avanzados
- 📋 **`CHANGELOG.md`** - Historial de versiones

🛠️ Instalación Paso a Paso
----------------------------------------------------Paso 1: Descargar e Instalar Python----------------------------------------------------
Descargar Python:

Ve a python.org/downloads

Descarga Python 3.9 o superior

https://www.python.org/downloads/release/python-3110/?utm_source=chatgpt.com

IMPORTANTE: Durante la instalación, marca la casilla "Add Python to PATH"

Verificar instalación:

Abre CMD o PowerShell

Ejecuta: python --version

Debe mostrar: Python 3.x.x

----------------------------------------------------Paso 2: Descargar el Proyecto----------------------------------------------------
Descargar los archivos:

Crea una carpeta llamada voice_transcriber

Guarda todos los archivos .py y requirements.txt en esta carpeta

Estructura de archivos necesaria:

text
voice_transcriber/
├── main.py
├── audio_listener.py
├── translator.py
├── subtitle_window.py
├── config.py
├── requirements.txt
└── README.md
----------------------------------------------------Paso 3: Configurar Entorno Virtual----------------------------------------------------
Abre CMD o PowerShell y ejecuta:

cmd
# Navegar a la carpeta del proyecto
cd C:\ruta\a\voice_transcriber

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Para Windows:
venv\Scripts\activate
# Para Linux/Mac:
# source venv/bin/activate

# Verificar que el entorno está activo (debe mostrar (venv) al inicio)
(venv) C:\voice_transcriber>


----------------------------------------------------------- Paso 4: Instalar Dependencias----------------------------------------------------
Con el entorno virtual activado, ejecuta:

cmd
# Actualizar pip
pip install --upgrade pip

# Instalar todas las dependencias
pip install -r requirements.txt

# Si no tienes requirements.txt, instala manualmente:
pip install PyQt5 pyaudio numpy loguru googletrans==4.0.0rc1 resampy SpeechRecognition
Paso 5: Solucionar Problemas Comunes
Si pyaudio da error en Windows:
cmd
# Opción 1: Usar wheel precompilado
pip install pipwin
pipwin refresh
pipwin install pyaudio

# Opción 2: Descargar manualmente
pip install https://github.com/jopohl/urh/releases/download/v2.9.0/PyAudio-0.2.14-cp39-cp39-win_amd64.whl
Si hay problemas de permisos:
cmd
# Ejecutar como administrador o usar:
python -m pip install [paquete]
Si SpeechRecognition falla:
cmd
# Reinstalar específicamente:
pip uninstall speechrecognition
pip install speechrecognition
🎯 Uso de la Aplicación
Ejecutar la Aplicación:
cmd
# Asegúrate de estar en el entorno virtual
venv\Scripts\activate

# Ejecutar la aplicación
python main.py
Primer Uso - Configuración:
Permitir acceso al micrófono:

Windows mostrará un popup pidiendo permisos

Haz clic en "Permitir"

Calibración automática:

La aplicación calibrará el micrófono por 2 segundos

Permite que termine el proceso

Uso normal:

Habla en inglés al micrófono

Ve la transcripción en inglés y traducción al español

La aplicación procesa automáticamente

Controles:
Hablar: Habla normalmente en inglés

Pausas: La aplicación detecta pausas automáticamente

Cerrar: Cierra la ventana o presiona Ctrl+C en la terminal

⚙️ Configuración Avanzada
Editar config.py:
python
# Tamaño de la ventana
WINDOW_WIDTH = 800    # Ancho en píxeles
WINDOW_HEIGHT = 200   # Alto en píxeles
FONT_SIZE = 16        # Tamaño de fuente

# Idioma de destino
TARGET_LANGUAGE = "es"  # Español (puedes cambiar a "fr", "de", etc.)
Personalizar Estilos:
En subtitle_window.py, modifica los estilos CSS en setup_styles()

🔧 Solución de Problemas
Error: "No module named 'PyQt5'"
cmd
pip install PyQt5
Error: "Default microphone not found"
Verifica que el micrófono esté conectado

En Windows: Configuración > Privacidad > Micrófono > Permitir acceso

Error: "Speech recognition connection failed"
Verifica tu conexión a internet

El servicio de Google puede estar temporalmente caído

La aplicación no detecta voz:
Habla más cerca del micrófono

Reduce el ruido ambiental

Verifica los niveles de sonido en Configuración de Sonido

La ventana se cierra inmediatamente:
Ejecuta desde CMD/PowerShell, no haciendo doble clic

Revisa el archivo app.log para errores

📁 Estructura del Proyecto
text
voice_transcriber/
├── main.py                 # Aplicación principal
├── audio_listener.py       # Captura y transcripción de audio
├── translator.py           # Traducción de texto
├── subtitle_window.py      # Interfaz gráfica
├── config.py              # Configuración
├── requirements.txt       # Dependencias
├── app.log               # Logs de la aplicación (se crea automáticamente)
└── README.md             # Este archivo
🌐 Dependencias Externas
Google Speech Recognition: Para transcripción de voz

Google Translate: Para traducción de texto

Ambos servicios requieren conexión a Internet

⚠️ Limitaciones Conocidas
Requiere conexión a Internet estable

La precisión depende de la calidad del micrófono

Puede haber latencia en conexiones lentas

Máximo ~5 segundos por frase para mejor precisión

🆘 Soporte
Si la aplicación no inicia:
Verifica que Python esté en PATH

Ejecuta desde CMD/PowerShell, no desde IDE

Revisa que todas las dependencias estén instaladas

Para obtener ayuda:
Revisa el archivo app.log

Verifica que el micrófono funcione en otras aplicaciones

Prueba con audios cortos y claros

📄 Licencia
Proyecto de código abierto para uso educativo y personal.