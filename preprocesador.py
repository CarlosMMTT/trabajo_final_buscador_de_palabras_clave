"""Módulo de lectura y normalización de documentos .txt externos."""

from pathlib import Path
import re
from typing import Dict, List, Tuple


_PATRON_NO_ALFANUMERICO = re.compile(r"[^a-z0-9áéíóúüñ]+", re.IGNORECASE)
_MAPA_ACENTOS = str.maketrans({
    "á": "a",
    "é": "e",
    "í": "i",
    "ó": "o",
    "ú": "u",
    "ü": "u",
    "ñ": "n",
})


def normalizar_palabra(token: str) -> str:
    #Convierte un token a minúsculas, elimina tildes y limpia puntuación.
    limpio = _PATRON_NO_ALFANUMERICO.sub("", token.lower())
    return limpio.translate(_MAPA_ACENTOS)


def tokenizar_linea(linea: str) -> List[str]:
    #Extrae palabras normalizadas válidas de una línea de texto.
    palabras: List[str] = []
    for fragmento in linea.strip().split():
        palabra = normalizar_palabra(fragmento)
        if palabra:
            palabras.append(palabra)
    return palabras


def cargar_documentos(carpeta_datos: str = "datos") -> Tuple[Dict[str, List[Tuple[int, List[str]]]], List[str]]:
    """
    Lee todos los archivos .txt de `carpeta_datos` codificados

    Devuelve:
        - documentos: dict {nombre_archivo: [(num_linea, [palabras]), ...]}
        - avisos: lista de mensajes informativos o de advertencia.
    """
    avisos: List[str] = []
    documentos: Dict[str, List[Tuple[int, List[str]]]] = {}
    ruta = Path(carpeta_datos)

    if not ruta.exists():
        avisos.append(f"La carpeta '{carpeta_datos}' no existe.")
        return documentos, avisos

    if not ruta.is_dir():
        avisos.append(f"La ruta '{carpeta_datos}' no es un directorio válido.")
        return documentos, avisos

    archivos_txt = sorted(ruta.glob("*.txt"), key=lambda p: p.name.lower())
    if not archivos_txt:
        avisos.append(f"No se encontraron archivos .txt en '{carpeta_datos}'.")
        return documentos, avisos

    for archivo in archivos_txt:
        try:
            contenido_lineas: List[Tuple[int, List[str]]] = []
            with archivo.open("r", encoding="utf-8") as f:
                for numero_linea, texto_linea in enumerate(f, start=1):
                    tokens = tokenizar_linea(texto_linea)
                    contenido_lineas.append((numero_linea, tokens))
            documentos[archivo.name] = contenido_lineas
        except UnicodeDecodeError as exc:
            avisos.append(f"Error de codificación UTF-8 en '{archivo.name}': {exc}")
        except OSError as exc:
            avisos.append(f"Error al leer '{archivo.name}': {exc}")

    return documentos, avisos