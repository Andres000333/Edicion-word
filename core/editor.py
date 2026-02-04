from docx import Document
from docx.shared import Inches
from pathlib import Path

def editar_documento(ruta_doc, reemplazos, ruta_firma):
    doc = Document(ruta_doc)

    # Reemplazar textos
    for p in doc.paragraphs:
        for key, value in reemplazos.items():
            if key in p.text:
                p.text = p.text.replace(key, value)

    # Insertar firma al final
    if ruta_firma and Path(ruta_firma).exists():
        doc.add_paragraph()
        doc.add_picture(str(ruta_firma), width=Inches(2))

    doc.save(ruta_doc)
