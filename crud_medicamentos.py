import tkinter as tk
from tkinter import messagebox
from conexion2 import conectar1 

class CRUDMedicamentos:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("VitalCare - Gestión de Medicamentos")
        self.ventana.geometry("500x700")

        tk.Label(self.ventana, text="ID Medicamento:").pack()
        self.ent_id = tk.Entry(self.ventana)
        self.ent_id.pack()

        tk.Label(self.ventana, text="Nombre:").pack()
        self.ent_nombre = tk.Entry(self.ventana)
        self.ent_nombre.pack()

        tk.Label(self.ventana, text="Gramaje:").pack()
        self.ent_gramaje = tk.Entry(self.ventana)
        self.ent_gramaje.pack()

        tk.Label(self.ventana, text="Stock:").pack()
        self.ent_stock = tk.Entry(self.ventana)
        self.ent_stock.pack()

        tk.Label(self.ventana, text="Precio:").pack()
        self.ent_precio = tk.Entry(self.ventana)
        self.ent_precio.pack()

        frame_btn = tk.Frame(self.ventana)
        frame_btn.pack(pady=20)
        tk.Button(frame_btn, text="Crear", command=self.crear).grid(row=0, column=0, padx=5)
        tk.Button(frame_btn, text="Leer", command=self.leer).grid(row=0, column=1, padx=5)
        tk.Button(frame_btn, text="Eliminar", command=self.eliminar).grid(row=0, column=2, padx=5)

        self.lista = tk.Listbox(self.ventana, width=60)
        self.lista.pack(pady=10)
        
        self.leer()

    def crear(self):
        try:
            conexion = conectar1()
            cursor = conexion.cursor()
            sql = "INSERT INTO medicamentos (id_med, nombre_med, gramaje, stock, precio) VALUES (%s, %s, %s, %s, %s)"
            datos = (self.ent_id.get(), self.ent_nombre.get(), self.ent_gramaje.get(), self.ent_stock.get(), self.ent_precio.get())
            cursor.execute(sql, datos)
            conexion.commit()
            
            # Limpiar campos
            self.ent_id.delete(0, tk.END)
            self.ent_nombre.delete(0, tk.END)
            self.ent_gramaje.delete(0, tk.END)
            self.ent_stock.delete(0, tk.END)
            self.ent_precio.delete(0, tk.END)
            
            messagebox.showinfo("Éxito", "Medicamento registrado")
            cursor.close()
            conexion.close()
            self.leer() 
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar: {e}")

    def leer(self):
        self.lista.delete(0, tk.END)
        try:
            conexion = conectar1()
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM medicamentos")
            for fila in cursor.fetchall():
                self.lista.insert(tk.END, f"ID: {fila[0]} | Nom: {fila[1]} | Stock: {fila[3]} | Precio: ${fila[4]}")
            cursor.close()
            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error al leer: {e}")

    def eliminar(self):
        id_a_borrar = self.ent_id.get()
        if messagebox.askyesno("Confirmar", "¿Eliminar medicamento?"):
            try:
                conexion = conectar1()
                cursor = conexion.cursor()
                cursor.execute("DELETE FROM medicamentos WHERE id_med = %s", (id_a_borrar,))
                conexion.commit()
                messagebox.showinfo("Éxito", "Eliminado correctamente")
                cursor.close()
                conexion.close()
                self.leer()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CRUDMedicamentos(root)
    root.mainloop()