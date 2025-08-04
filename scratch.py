import tkinter as tk
from tkinter import filedialog, messagebox, Listbox, MULTIPLE
import pandas as pd
import os

class DuplicateRemoverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Eliminador de Duplicados")
        self.df = None

        self.upload_btn = tk.Button(root, text="📁 Cargar Excel/CSV", command=self.load_file)
        self.upload_btn.pack(pady=10)

        self.listbox = Listbox(root, selectmode=MULTIPLE, width=50)
        self.listbox.pack(pady=10)

        self.process_btn = tk.Button(root, text="🔍 Buscar Duplicados y Guardar", command=self.process_file, state=tk.DISABLED)
        self.process_btn.pack(pady=10)

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Excel o CSV", "*.xlsx *.csv")])
        if not file_path:
            return

        ext = os.path.splitext(file_path)[1].lower()
        try:
            if ext == '.csv':
                self.df = pd.read_csv(file_path)
            elif ext == '.xlsx':
                self.df = pd.read_excel(file_path)
            else:
                messagebox.showerror("Error", "Formato no soportado")
                return
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{str(e)}")
            return

        self.listbox.delete(0, tk.END)
        for col in self.df.columns:
            self.listbox.insert(tk.END, col)

        self.process_btn.config(state=tk.NORMAL)

    def process_file(self):
        selected_indices = self.listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Atención", "Selecciona al menos una columna")
            return

        selected_columns = [self.listbox.get(i) for i in selected_indices]

        duplicates = self.df.drop_duplicates(subset=selected_columns, keep='first')

        if duplicates.empty:
            messagebox.showinfo("Resultado", "No se encontraron duplicados.")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")])
        if save_path:
            try:
                duplicates.to_excel(save_path, index=False)
                messagebox.showinfo("Guardado", f"Duplicados guardados en:\n{save_path}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = DuplicateRemoverApp(root)
    root.mainloop()
