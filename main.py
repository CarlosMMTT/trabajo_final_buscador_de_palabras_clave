"""Interfaz interactiva en consola para el motor de búsqueda local."""

from buscador import MotorBusqueda, ResultadoBusqueda
from indice import IndiceInvertido
from preprocesador import cargar_documentos


def mostrar_resultado(res: ResultadoBusqueda) -> None:
    print("\n" + "-" * 60)
    print(f"Consulta original : '{res.termino_original}'")
    print(f"Palabra normalizada: '{res.termino_normalizado}'")

    if not res.termino_normalizado:
        print("Estado            : Consulta vacía o sin caracteres alfanuméricos válidos.")
        print("-" * 60)
        return

    if not res.encontrada:
        print("Estado            : NO ENCONTRADA (verificada con búsqueda binaria).")
        print("Total apariciones : 0")
        print("-" * 60)
        return

    print(f"Estado            : ENCONTRADA (índice {res.indice_en_vocabulario} en vocabulario ordenado)")
    print(f"Total apariciones : {res.total_global} en {len(res.documentos)} documento(s)")
    print("\nDocumentos coincidentes (ordenados con Mergesort):")

    for idx, doc_info in enumerate(res.documentos, start=1):
        lineas_str = ", ".join(str(n) for n in doc_info["lineas"])
        veces = doc_info["total_apariciones"]
        etiqueta_veces = "vez" if veces == 1 else "veces"
        print(f"  {idx}. {doc_info['documento']} — {veces} {etiqueta_veces} | Líneas: [{lineas_str}]")

    print("-" * 60)


def mostrar_resumen_indice(indice_inv: IndiceInvertido, avisos: list[str]) -> None:
    print("=" * 60)
    print("MOTOR DE BÚSQUEDA LOCAL DE PALABRAS CLAVE (.TXT)")
    print("=" * 60)
    for aviso in avisos:
        print(f"[AVISO] {aviso}")
    print(f"Documentos indexados : {indice_inv.total_documentos}")
    if indice_inv.documentos_cargados:
        print(f"Archivos             : {', '.join(indice_inv.documentos_cargados)}")
    print(f"Palabras únicas      : {indice_inv.total_palabras_unicas}")
    print("=" * 60)


def ejecutar_cli() -> None:
    carpeta = "datos"
    documentos, avisos = cargar_documentos(carpeta)

    indice_inv = IndiceInvertido()
    indice_inv.construir(documentos)
    buscador = MotorBusqueda(indice_inv)

    mostrar_resumen_indice(indice_inv, avisos)

    if indice_inv.total_documentos == 0:
        print("No hay documentos indexados para realizar búsquedas. Saliendo...")
        return

    while True:
        print("\nOpciones:")
        print("  [1] Buscar una palabra")
        print("  [2] Ver resumen del índice")
        print("  [3] Salir")
        opcion = input("Selecciona una opción (1-3): ").strip()

        if opcion == "1":
            palabra = input("Introduce la palabra a buscar: ").strip()
            resultado = buscador.buscar(palabra)
            mostrar_resultado(resultado)
        elif opcion == "2":
            mostrar_resumen_indice(indice_inv, avisos)
        elif opcion == "3":
            print("Cerrando el motor de búsqueda.")
            break
        else:
            print("Opción no válida. Elige 1, 2 o 3.")


if __name__ == "__main__":
    ejecutar_cli()