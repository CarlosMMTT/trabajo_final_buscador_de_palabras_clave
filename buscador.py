"""Lógica de consulta combinando búsqueda binaria, tablas hash y mergesort."""

from dataclasses import dataclass
from typing import List, Optional

from algoritmos import busqueda_binaria, mergesort
from indice import IndiceInvertido, InfoDocumentoPalabra
from preprocesador import normalizar_palabra


@dataclass
class ResultadoBusqueda:
    termino_original: str
    termino_normalizado: str
    encontrada: bool
    indice_en_vocabulario: Optional[int]
    total_global: int
    documentos: List[InfoDocumentoPalabra]


class MotorBusqueda:
    """Ejecuta búsquedas sobre un `IndiceInvertido`."""

    def __init__(self, indice_invertido: IndiceInvertido) -> None:
        self.indice_invertido = indice_invertido

    def buscar(self, consulta: str) -> ResultadoBusqueda:
        termino_norm = normalizar_palabra(consulta)
        if not termino_norm:
            return ResultadoBusqueda(
                termino_original=consulta,
                termino_normalizado="",
                encontrada=False,
                indice_en_vocabulario=None,
                total_global=0,
                documentos=[],
            )

        # 1. Búsqueda binaria sobre el vocabulario ordenado.
        posicion = busqueda_binaria(self.indice_invertido.vocabulario_ordenado, termino_norm)
        if posicion is None:
            return ResultadoBusqueda(
                termino_original=consulta,
                termino_normalizado=termino_norm,
                encontrada=False,
                indice_en_vocabulario=None,
                total_global=0,
                documentos=[],
            )

        # 2. Acceso O(1) promedio en la tabla hash del índice invertido.
        entrada = self.indice_invertido.indice[termino_norm]
        total_global = int(entrada["total_global"])  
        mapa_docs = entrada["documentos"] 

        lista_no_ordenada: List[InfoDocumentoPalabra] = []
        for nombre_doc, datos_doc in mapa_docs.items():
            lista_no_ordenada.append({
                "documento": nombre_doc,
                "total_apariciones": int(datos_doc["total"]),  
                "lineas": list(datos_doc["lineas"]),  
            })

        # 3. Ordenación manual con Mergesort:
        #    - Mayor número de apariciones primero (-total_apariciones)
        #    - En empate, nombre de documento en orden alfabético ascendente (documento)
        documentos_ordenados: List[InfoDocumentoPalabra] = mergesort(
            lista_no_ordenada,
            clave=lambda item: (-item["total_apariciones"], item["documento"]),
        )

        return ResultadoBusqueda(
            termino_original=consulta,
            termino_normalizado=termino_norm,
            encontrada=True,
            indice_en_vocabulario=posicion,
            total_global=total_global,
            documentos=documentos_ordenados,
        )