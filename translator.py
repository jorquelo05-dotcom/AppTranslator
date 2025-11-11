# translator.py - Traducción de texto con caché y paralelización
from loguru import logger
from googletrans import Translator
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import OrderedDict
from threading import Lock

# Configuración (si no existe config.py)
CACHE_TRANSLATIONS = True
CACHE_SIZE = 1000
CACHE_TTL = 3600  # 1 hora en segundos
TRANSLATION_POOL_SIZE = 3
TARGET_LANGUAGE = "es"

class TranslationCache:
    """Caché inteligente para traducciones con TTL"""
    
    def __init__(self, max_size=CACHE_SIZE, ttl=CACHE_TTL):
        self.cache = OrderedDict()
        self.timestamps = {}
        self.max_size = max_size
        self.ttl = ttl  # segundos
        self.lock = Lock()
        self.hits = 0
        self.misses = 0
        
    def get(self, key):
        """Obtener del caché"""
        with self.lock:
            if key in self.cache:
                # Verificar si ha expirado
                if time.time() - self.timestamps[key] < self.ttl:
                    self.hits += 1
                    logger.debug(f"✅ Cache HIT: {key}")
                    return self.cache[key]
                else:
                    # Expirado, eliminar
                    del self.cache[key]
                    del self.timestamps[key]
            
            self.misses += 1
            return None
    
    def set(self, key, value):
        """Almacenar en caché"""
        with self.lock:
            # Si está lleno, eliminar el más antiguo (FIFO)
            if len(self.cache) >= self.max_size:
                oldest_key = next(iter(self.cache))
                del self.cache[oldest_key]
                del self.timestamps[oldest_key]
            
            self.cache[key] = value
            self.timestamps[key] = time.time()
            logger.debug(f"💾 Cache SET: {key}")
    
    def clear(self):
        """Limpiar caché"""
        with self.lock:
            self.cache.clear()
            self.timestamps.clear()
    
    def stats(self):
        """Obtener estadísticas"""
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': f"{hit_rate:.1f}%",
            'size': len(self.cache)
        }


class TextTranslator:
    """Traduce texto de inglés a español - OPTIMIZADO"""
    
    def __init__(self, dest_lang=TARGET_LANGUAGE):
        self.translator = Translator()
        self.dest_lang = dest_lang
        
        # Caché inteligente
        self.cache = TranslationCache(max_size=CACHE_SIZE, ttl=CACHE_TTL) if CACHE_TRANSLATIONS else None
        
        # Pool de workers para traducción paralela
        self.executor = ThreadPoolExecutor(max_workers=TRANSLATION_POOL_SIZE)
        
        # Warm-up: pre-calentar la API con una traducción simple
        self._warmup()
        
        logger.info(f"✅ Traductor inicializado: inglés → {dest_lang} (OPTIMIZADO)")
        logger.info(f"   Caché: {'ACTIVADO' if CACHE_TRANSLATIONS else 'DESACTIVADO'}")
        logger.info(f"   Pool de workers: {TRANSLATION_POOL_SIZE}")

    def _warmup(self):
        """Pre-calentar la API de traducción"""
        try:
            logger.info("🔥 Pre-calentando API de traducción...")
            # ✅ CORREGIDO: usar 'dest' en lugar de 'dest_lang'
            self.translator.translate("Hello", dest=self.dest_lang)
            logger.info("✅ API pre-calentada")
        except Exception as e:
            logger.warning(f"⚠️ No se pudo pre-calentar API: {e}")

    def _translate_sync(self, text):
        """Traducir texto de forma síncrona (sin caché)"""
        if not text or not text.strip():
            return ""
        
        try:
            start_time = time.time()
            # ✅ CORREGIDO: usar 'dest' en lugar de 'dest_lang'
            translation = self.translator.translate(text, dest=self.dest_lang)
            elapsed = time.time() - start_time
            logger.debug(f"⏱️ Traducción tomó {elapsed:.3f}s: '{text[:30]}...' → '{translation.text[:30]}...'")
            return translation.text
        except Exception as e:
            logger.error(f"❌ Error en traducción: {e}")
            return self._fallback_translation(text)

    def _fallback_translation(self, text):
        """Traducción de respaldo para errores"""
        simple_dict = {
            "hello": "hola",
            "hi": "hola", 
            "okay": "de acuerdo",
            "ok": "de acuerdo",
            "yes": "sí",
            "no": "no",
            "thank you": "gracias",
            "thanks": "gracias",
            "goodbye": "adiós",
            "bye": "adiós",
            "how are you": "cómo estás",
            "what is your name": "cómo te llamas",
            "good morning": "buenos días",
            "good night": "buenas noches",
            "please": "por favor",
            "sorry": "lo siento",
            "excuse me": "disculpe"
        }
        
        text_lower = text.lower().strip()
        return simple_dict.get(text_lower, f"[Error: {text}]")

    def translate(self, text):
        """Traducir texto al idioma destino - con caché y optimización"""
        if not text or not text.strip():
            return ""
        
        text = text.strip()
        
        # Intentar obtener del caché
        if self.cache:
            cached = self.cache.get(text)
            if cached is not None:
                return cached
        
        # Traducir
        result = self._translate_sync(text)
        
        # Guardar en caché
        if self.cache and result and not result.startswith("[Error:"):
            self.cache.set(text, result)
        
        return result

    def translate_batch(self, texts):
        """Traducir múltiples textos en paralelo"""
        results = {}
        futures = {}
        
        # Enviar trabajos al pool
        for text in texts:
            if text.strip():
                # Verificar caché primero
                if self.cache:
                    cached = self.cache.get(text)
                    if cached is not None:
                        results[text] = cached
                        continue
                
                # Enviar al pool
                future = self.executor.submit(self._translate_sync, text)
                futures[future] = text
        
        # Recolectar resultados
        for future in as_completed(futures):
            text = futures[future]
            try:
                result = future.result(timeout=10)
                results[text] = result
                if self.cache and result and not result.startswith("[Error:"):
                    self.cache.set(text, result)
            except Exception as e:
                logger.error(f"Error en traducción de batch: {e}")
                results[text] = self._fallback_translation(text)
        
        return results

    def get_cache_stats(self):
        """Obtener estadísticas del caché"""
        if self.cache:
            return self.cache.stats()
        return {"hits": 0, "misses": 0, "hit_rate": "0%", "size": 0}

    def clear_cache(self):
        """Limpiar caché"""
        if self.cache:
            self.cache.clear()
            logger.info("🗑️ Caché limpiado")

    def __del__(self):
        """Limpiar recursos"""
        try:
            self.executor.shutdown(wait=False)
        except:
            pass