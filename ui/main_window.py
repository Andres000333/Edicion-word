import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from core.copier import copiar_documentos
from core.editor import editar_documento


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("DocuSigner Automation")
        self.geometry("420x420")
        self.resizable(False, False)

        self.origen = None
        self.destino = None
        self.firma = None

        self._crear_ui()

    def _crear_ui(self):
        padding = {"padx": 10, "pady": 5}

        ttk.Label(self, text="Carpeta de documentos originales").pack(**padding)
        ttk.Button(self, text="Seleccionar carpeta", command=self.sel_origen).pack()

        ttk.Label(self, text="Carpeta destino").pack(**padding)
        ttk.Button(self, text="Seleccionar carpeta", command=self.sel_destino).pack()

        ttk.Label(self, text="Imagen de firma").pack(**padding)
        ttk.Button(self, text="Seleccionar firma", command=self.sel_firma).pack()

        ttk.Separator(self).pack(fill="x", pady=15)

        ttk.Button(self, text="PROCESAR DOCUMENTOS", command=self.procesar).pack(pady=10)

        self.progress = ttk.Progressbar(self, length=300, mode="determinate")
        self.progress.pack(pady=10)

        self.status = ttk.Label(self, text="")
        self.status.pack()

    def sel_origen(self):
        self.origen = filedialog.askdirectory()
        if self.origen:
            self.status.config(text=f"Origen seleccionado")

    def sel_destino(self):
        self.destino = filedialog.askdirectory()
        if self.destino:
            self.status.config(text=f"Destino seleccionado")

    def sel_firma(self):
        self.firma = filedialog.askopenfilename(
            filetypes=[("Imagen", "*.png *.jpg *.jpeg")]
        )
        if self.firma:
            self.status.config(text="Firma seleccionada")

    def procesar(self):
        if not all([self.origen, self.destino, self.firma]):
            messagebox.showerror("Error", "Selecciona todas las opciones")
            return

        reemplazos = {
            "{{NOMBRE_FIRMANTE}}": "Juan Pérez",
            "{{CARGO_FIRMANTE}}": "Gerente General",
            "{{FECHA_FIRMA}}": "2026"
        }

        carpeta = copiar_documentos(Path(self.origen), Path(self.destino))
        docs = list(carpeta.glob("*.docx"))
        total = len(docs)

        if total == 0:
            messagebox.showwarning("Aviso", "No hay documentos para procesar")
            return

        self.progress["maximum"] = total

        for i, doc in enumerate(docs, start=1):
            editar_documento(doc, reemplazos, Path(self.firma))
            self.progress["value"] = i
            self.status.config(text=f"Procesando {i} de {total}")
            self.update_idletasks()

        messagebox.showinfo("Listo", "Documentos procesados correctamente")
