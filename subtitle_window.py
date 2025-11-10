# subtitle_window.py - Ventana para mostrar subtítulos
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QLabel, QDesktopWidget)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor
from config import *
from loguru import logger

class SubtitleWindow(QMainWindow):
    """Ventana para mostrar subtítulos en tiempo real"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.setup_styles()
        # Mantener la ventana siempre encima aunque el usuario haga click fuera
        # Esto evita que otra ventana la oculte y mantiene la ventana visible.
        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        # Si prefieres que la ventana no robe el foco al mostrarse, puedes
        # descomentar la siguiente línea. Normalmente no es necesario.
        # self.setWindowFlag(Qt.WindowDoesNotAcceptFocus, True)

        self.center_window()
        
    def setup_ui(self):
        """Configurar interfaz de usuario"""
        self.setWindowTitle("Transcripción de Voz - Inglés a Español")
        self.setFixedSize(WINDOW_WIDTH, WINDOW_HEIGHT)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Etiqueta para texto original (inglés)
        self.english_label = QLabel("🎤 Habla en inglés...")
        self.english_label.setAlignment(Qt.AlignCenter)
        self.english_label.setWordWrap(True)
        
        # Etiqueta para traducción (español)
        self.spanish_label = QLabel("🔊 La traducción aparecerá aquí...")
        self.spanish_label.setAlignment(Qt.AlignCenter)
        self.spanish_label.setWordWrap(True)
        
        # Agregar al layout
        layout.addWidget(self.english_label)
        layout.addWidget(self.spanish_label)
        
        # Configurar fuentes
        font = QFont("Arial", FONT_SIZE)
        self.english_label.setFont(font)
        self.spanish_label.setFont(font)
        
        logger.info("✅ Ventana de subtítulos inicializada")
        
    def setup_styles(self):
        """Configurar estilos de la ventana"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
                border: 2px solid #555;
                border-radius: 10px;
            }
            QLabel {
                color: #ffffff;
                padding: 10px;
                border-radius: 5px;
            }
        """)
        
        # Resaltar etiqueta en español
        self.spanish_label.setStyleSheet("""
            QLabel {
                background-color: #1e3a5f;
                color: #ffffff;
                padding: 12px;
                border-radius: 8px;
                border: 1px solid #3a6bbf;
            }
        """)
        
    def center_window(self):
        """Centrar ventana en la pantalla"""
        screen = QDesktopWidget().screenGeometry()
        window_size = self.geometry()
        self.move(
            (screen.width() - window_size.width()) // 2,
            (screen.height() - window_size.height()) // 3
        )
        
    def set_text(self, english_text, spanish_text):
        """Actualizar texto en la ventana"""
        self.english_label.setText(f"🇺🇸 {english_text}")
        self.spanish_label.setText(f"🇪🇸 {spanish_text}")
        logger.debug(f"Texto actualizado - EN: {english_text} | ES: {spanish_text}")
        
    def clear_text(self):
        """Limpiar texto de la ventana"""
        self.english_label.setText("🎤 Habla en inglés...")
        self.spanish_label.setText("🔊 La traducción aparecerá aquí...")