"""Construcción del índice invertido con tablas hash y vocabulario ordenado."""

from typing import Dict, List, TypedDict

from algoritmos import mergesort


class InfoDocumentoPalabra(TypedDict):
    documento: str
    total_apariciones: int
    lineas: List[int]


class IndiceInvertido:
    """
    Estructura principal basada en tablas hash (dict de Python).

    Estructura de `indice`:
        {
            palabra: {
                "total_global": int,
                "documentos": {
                    nombre_doc: {
                        "total": int,
                        "lineas": [num_linea_1, num_linea_2, ...]
                    }
                }
            }
        }
    """

    def __init__(self) -> None:
        self.indice: Dict[str, Dict[str, object]] = {}
        self.vocabulario_ordenado: List[str] = []
        self.documentos_cargados: List[str] = []

    def construir(self, documentos: Dict[str, List[tuple]]) -> None:
        """Construye el índice invertido y el vocabulario ordenado a partir de los documentos."""
        self.indice = {}
        self.documentos_cargados = mergesort(list(documentos.keys()), clave=lambda nombre: nombre)

        for nombre_doc in self.documentos_cargados:
            lineas_doc = documentos[nombre_doc]
            for numero_linea, palabras in lineas_doc:
                for palabra in palabras:
                    if palabra not in self.indice:
                        self.indice[palabra] = {
                            "total_global": 0,
                            "documentos": {},
                        }

                    entrada_palabra = self.indice[palabra]
                    entrada_palabra["total_global"] = int(entrada_palabra["total_global"]) + 1

                    mapa_docs: Dict[str, Dict[str, object]] = entrada_palabra["documentos"]  # type: ignore[assignment]
                    if nombre_doc not in mapa_docs:
                        mapa_docs[nombre_doc] = {
                            "total": 0,
                            "lineas": [],
                        }

                    datos_doc = mapa_docs[nombre_doc]
                    datos_doc["total"] = int(datos_doc["total"]) + 1
                    lista_lineas: List[int] = datos_doc["lineas"]  # type: ignore[assignment]
                    if not lista_lineas or lista_lineas[-1] != numero_linea:
                        lista_lineas.append(numero_linea)

        # Ordenamos el vocabulario único con mergesort para habilitar búsqueda binaria.
        self.vocabulario_ordenado = mergesort(list(self.indice.keys()), clave=lambda p: p)

    @property
    def total_palabras_unicas(self) -> int:
        return len(self.vocabulario_ordenado)

    @property
    def total_documentos(self) -> int:
        return len(self.documentos_cargados)