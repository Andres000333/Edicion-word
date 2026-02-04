import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

from core.copier import copiar_documentos
from core.editor import editar_documento


class App(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("DocuSigner Automation")
        self.geometry("520x580")
        self.resizable(False, False)
        self.configure(bg="#F4F6F7")

        self.origen = None
        self.destino = None
        self.firma = None

        # ================= HEADER =================
        header = tk.Frame(self, bg="#1F2A44", height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            text="DocuSigner Automation",
            bg="#1F2A44",
            fg="white",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(18, 2))

        tk.Label(
            header,
            text="Automatización de firmas en documentos Word",
            bg="#1F2A44",
            fg="#D6DBDF",
            font=("Segoe UI", 9)
        ).pack()

        # ================= CONTENEDOR =================
        container = tk.Frame(self, bg="#F4F6F7")
        container.pack(padx=20, pady=20, fill="both", expand=True)

        # ================= SECCIÓN ARCHIVOS =================
        self.section(container, "Archivos")

        self.lbl_origen = self.row_file(
            container,
            "Carpeta de originales",
            self.sel_origen
        )

        self.lbl_destino = self.row_file(
            container,
            "Carpeta destino",
            self.sel_destino
        )

        self.lbl_firma = self.row_file(
            container,
            "Imagen de firma",
            self.sel_firma,
            is_file=True
        )

        # ================= SECCIÓN DATOS =================
        self.section(container, "Datos del firmante")

        self.ent_nombre = self.row_entry(container, "Nombre completo")
        self.ent_cargo = self.row_entry(container, "Cargo")
        self.ent_fecha = self.row_entry(container, "Fecha")

        # ================= BOTÓN PRINCIPAL =================
        tk.Button(
            container,
            text="PROCESAR DOCUMENTOS",
            bg="#2E86C1",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            height=2,
            command=self.procesar
        ).pack(fill="x", pady=25)

    # =====================================================
    # COMPONENTES UI
    # =====================================================

    def section(self, parent, text):
        tk.Label(
            parent,
            text=text,
            bg="#F4F6F7",
            fg="#2C3E50",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(15, 5))

    def row_file(self, parent, label, command, is_file=False):
        frame = tk.Frame(parent, bg="#F4F6F7")
        frame.pack(fill="x", pady=4)

        tk.Label(
            frame,
            text=label,
            width=20,
            anchor="w",
            bg="#F4F6F7",
            font=("Segoe UI", 9)
        ).pack(side="left")

        lbl = tk.Label(
            frame,
            text="No seleccionado",
            anchor="w",
            bg="white",
            relief="solid",
            bd=1,
            padx=5
        )
        lbl.pack(side="left", fill="x", expand=True, padx=(0, 6))

        tk.Button(
            frame,
            text="Buscar",
            width=8,
            command=command
        ).pack(side="right")

        return lbl

    def row_entry(self, parent, label):
        frame = tk.Frame(parent, bg="#F4F6F7")
        frame.pack(fill="x", pady=4)

        tk.Label(
            frame,
            text=label,
            width=20,
            anchor="w",
            bg="#F4F6F7",
            font=("Segoe UI", 9)
        ).pack(side="left")

        entry = tk.Entry(frame)
        entry.pack(side="left", fill="x", expand=True)

        return entry

    # =====================================================
    # FUNCIONES
    # =====================================================

    def sel_origen(self):
        self.origen = filedialog.askdirectory()
        if self.origen:
            self.lbl_origen.config(text=self.origen)

    def sel_destino(self):
        self.destino = filedialog.askdirectory()
        if self.destino:
            self.lbl_destino.config(text=self.destino)

    def sel_firma(self):
        self.firma = filedialog.askopenfilename(
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg")]
        )
        if self.firma:
            self.lbl_firma.config(text=self.firma)

    def procesar(self):
        if not self.origen or not self.destino or not self.firma:
            messagebox.showerror("Error", "Completa todas las rutas.")
            return

        nombre = self.ent_nombre.get().strip()
        cargo = self.ent_cargo.get().strip()
        fecha = self.ent_fecha.get().strip()

        if not nombre or not cargo or not fecha:
            messagebox.showerror("Error", "Completa todos los datos.")
            return

        reemplazos = {
            "{{NOMBRE_FIRMANTE}}": nombre,
            "{{CARGO_FIRMANTE}}": cargo,
            "{{FECHA_FIRMA}}": fecha
        }

        try:
            carpeta = copiar_documentos(self.origen, self.destino)

            for doc in Path(carpeta).glob("*.docx"):
                editar_documento(doc, reemplazos, Path(self.firma))

            messagebox.showinfo(
                "Proceso completado",
                f"Documentos procesados correctamente:\n{carpeta}"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))
