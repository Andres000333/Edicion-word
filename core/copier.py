from pathlib import Path
import shutil
from datetime import datetime


def copiar_documentos(origen: str, destino: str) -> Path:
    """
    Copia todos los archivos .docx desde la carpeta origen
    a una nueva carpeta versionada dentro del destino.

    Retorna la ruta de la carpeta creada.
    """

    origen = Path(origen)
    destino = Path(destino)

    if not origen.exists():
        raise FileNotFoundError("La carpeta origen no existe")

    if not destino.exists():
        raise FileNotFoundError("La carpeta destino no existe")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    carpeta_copia = destino / f"copias_{timestamp}"
    carpeta_copia.mkdir(parents=True)

    archivos_copiados = 0

    for archivo in origen.glob("*.docx"):
        shutil.copy2(archivo, carpeta_copia)
        archivos_copiados += 1

    if archivos_copiados == 0:
        raise ValueError("No se encontraron archivos .docx en la carpeta origen")

    return carpeta_copia
