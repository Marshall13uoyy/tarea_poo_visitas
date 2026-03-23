import tkinter as tk
from tkinter import ttk, messagebox
from modelos.visitante import Visitante

class AppTkinter:
    def __init__(self, servicio):
        self.servicio = servicio
        self.root = tk.Tk()
        self.root.title("Sistema de Registro de Visitantes")
        self.root.geometry("650x450")

        self.crear_widgets()

    def crear_widgets(self):
        # ===== FORMULARIO =====
        tk.Label(self.root, text="Cédula").grid(row=0, column=0, padx=10, pady=5)
        self.entry_cedula = tk.Entry(self.root)
        self.entry_cedula.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Nombre").grid(row=1, column=0, padx=10, pady=5)
        self.entry_nombre = tk.Entry(self.root)
        self.entry_nombre.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Motivo").grid(row=2, column=0, padx=10, pady=5)
        self.entry_motivo = tk.Entry(self.root)
        self.entry_motivo.grid(row=2, column=1, padx=10, pady=5)

        # ===== BOTONES =====
        tk.Button(self.root, text="Registrar", command=self.registrar).grid(row=3, column=0, pady=10)
        tk.Button(self.root, text="Eliminar", command=self.eliminar).grid(row=3, column=1, pady=10)
        tk.Button(self.root, text="Limpiar", command=self.limpiar).grid(row=3, column=2, pady=10)

        # ===== TABLA =====
        self.tree = ttk.Treeview(self.root, columns=("cedula", "nombre", "motivo"), show="headings")

        self.tree.heading("cedula", text="Cédula")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("motivo", text="Motivo")

        self.tree.column("cedula", width=120)
        self.tree.column("nombre", width=180)
        self.tree.column("motivo", width=200)

        self.tree.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

        # Scroll
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=4, column=3, sticky="ns")

    def registrar(self):
        cedula = self.entry_cedula.get().strip()
        nombre = self.entry_nombre.get().strip()
        motivo = self.entry_motivo.get().strip()

        if not cedula or not nombre or not motivo:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        visitante = Visitante(cedula, nombre, motivo)

        if self.servicio.registrar(visitante):
            messagebox.showinfo("Éxito", "Visitante registrado correctamente")
            self.actualizar_tabla()
            self.limpiar()
        else:
            messagebox.showerror("Error", "La cédula ya existe")

    def eliminar(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Error", "Seleccione un registro")
            return

        confirm = messagebox.askyesno("Confirmar", "¿Desea eliminar este visitante?")
        if not confirm:
            return

        cedula = self.tree.item(selected[0])["values"][0]
        self.servicio.eliminar(cedula)

        messagebox.showinfo("Eliminado", "Registro eliminado correctamente")
        self.actualizar_tabla()

    def actualizar_tabla(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for v in self.servicio.listar():
            self.tree.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

    def limpiar(self):
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_motivo.delete(0, tk.END)

    def run(self):
        self.root.mainloop()