"""Implementación manual de Mergesort y Búsqueda Binaria."""

from typing import Any, Callable, List, Optional


def mergesort(elementos: List[Any], clave: Callable[[Any], Any]) -> List[Any]:
    """
    Ordena una lista usando el algoritmo Mergesort sin usar .sort() ni sorted().

    Args:
        elementos: lista original a ordenar.
        clave: función que extrae la clave de ordenación de cada elemento.
               Para orden descendente numérico y ascendente en texto, puede devolver
               una tupla (-frecuencia, nombre_documento).
    """
    if len(elementos) <= 1:
        return list(elementos)

    medio = len(elementos) // 2
    izquierda = mergesort(elementos[:medio], clave)
    derecha = mergesort(elementos[medio:], clave)
    return _mezclar(izquierda, derecha, clave)


def _mezclar(izquierda: List[Any], derecha: List[Any], clave: Callable[[Any], Any]) -> List[Any]:
    """Fusiona dos sublistas ya ordenadas preservando el orden relativo en empates."""
    resultado: List[Any] = []
    i = 0
    j = 0

    while i < len(izquierda) and j < len(derecha):
        if clave(izquierda[i]) <= clave(derecha[j]):
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1

    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1

    return resultado


def busqueda_binaria(lista_ordenada: List[str], objetivo: str) -> Optional[int]:
    """
    Busca `objetivo` dentro de `lista_ordenada` (ordenada alfabéticamente).

    Devuelve:
        El índice del elemento si se encuentra, o None si no existe.
    """
    izquierda = 0
    derecha = len(lista_ordenada) - 1

    while izquierda <= derecha:
        medio = izquierda + (derecha - izquierda) // 2
        actual = lista_ordenada[medio]

        if actual == objetivo:
            return medio
        if actual < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return None