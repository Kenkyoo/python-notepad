import tkinter as tk
from tkinter import filedialog, messagebox

class Notepad(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Editor de Notas")
        self.geometry("600x400")
        self.archivo_actual = None

        # Área de texto con scrollbar
        frame = tk.Frame(self)
        frame.pack(expand=True, fill=tk.BOTH)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.text_area = tk.Text(frame, undo=True, yscrollcommand=scrollbar.set)
        self.text_area.pack(expand=True, fill=tk.BOTH)
        scrollbar.config(command=self.text_area.yview)

        # Menú
        self.menu()

    def menu(self):
        menubar = tk.Menu(self)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Nuevo", command=self.nuevo_archivo)
        filemenu.add_command(label="Abrir", command=self.abrir_archivo)
        filemenu.add_command(label="Guardar", command=self.guardar_archivo)
        filemenu.add_separator()
        filemenu.add_command(label="Salir", command=self.quit)

        editmenu = tk.Menu(menubar, tearoff=0)
        editmenu.add_command(label="Deshacer", command=self.text_area.edit_undo)
        editmenu.add_command(label="Rehacer", command=self.text_area.edit_redo)

        menubar.add_cascade(label="Archivo", menu=filemenu)
        menubar.add_cascade(label="Editar", menu=editmenu)
        self.config(menu=menubar)

    def nuevo_archivo(self):
        self.text_area.delete(1.0, tk.END)
        self.archivo_actual = None
        self.title("Editor de Notas")

    def abrir_archivo(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Archivos de texto","*.txt"), ("Todos los archivos","*.*")]
        )
        if not filepath:
            return
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
            self.archivo_actual = filepath
            self.title(f"Editor de Notas - {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def guardar_archivo(self):
        if self.archivo_actual:
            filepath = self.archivo_actual
        else:
            filepath = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Archivos de texto","*.txt"), ("Todos los archivos","*.*")]
            )
        if not filepath:
            return
        try:
            contenido = self.text_area.get(1.0, tk.END)
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(contenido)
            self.archivo_actual = filepath
            self.title(f"Editor de Notas - {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

if __name__ == "__main__":
    app = Notepad()
    app.mainloop()
