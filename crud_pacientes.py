import tkinter as tk
from tkinter import messagebox
from conexion2 import conectar1

class CRUDPacientes:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("VitalCare - Gestión de Pacientes")
        self.ventana.geometry("500x700")

        # Interfaz de captura
        tk.Label(self.ventana, text="ID Paciente:").pack()
        self.ent_id = tk.Entry(self.ventana)
        self.ent_id.pack()

        tk.Label(self.ventana, text="Nombre:").pack()
        self.ent_nombre = tk.Entry(self.ventana)
        self.ent_nombre.pack()

        tk.Label(self.ventana, text="Edad:").pack()
        self.ent_edad = tk.Entry(self.ventana)
        self.ent_edad.pack()

        tk.Label(self.ventana, text="Usuario:").pack()
        self.ent_usuario = tk.Entry(self.ventana)
        self.ent_usuario.pack()

        tk.Label(self.ventana, text="Contraseña:").pack()
        self.ent_password = tk.Entry(self.ventana, show="*")
        self.ent_password.pack()

        # Botones
        frame_btn = tk.Frame(self.ventana)
        frame_btn.pack(pady=20)
        tk.Button(frame_btn, text="Crear", command=self.crear).grid(row=0, column=0, padx=5)
        tk.Button(frame_btn, text="Leer", command=self.leer).grid(row=0, column=1, padx=5)
        tk.Button(frame_btn, text="Eliminar", command=self.eliminar).grid(row=0, column=2, padx=5)

        self.lista = tk.Listbox(self.ventana, width=60)
        self.lista.pack(pady=10)

    def crear(self):
        try:
            conexion = conectar1()
            cursor = conexion.cursor()
            # Insertamos los 5 campos que definiste en MySQL
            sql = "INSERT INTO pacientes (id_pac, nombre, edad, usuario, password) VALUES (%s, %s, %s, %s, %s)"
            datos = (self.ent_id.get(), self.ent_nombre.get(), self.ent_edad.get(), self.ent_usuario.get(), self.ent_password.get())
            cursor.execute(sql, datos)
            conexion.commit()
            messagebox.showinfo("Éxito", "Paciente registrado correctamente")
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
            cursor.execute("SELECT * FROM pacientes")
            for fila in cursor.fetchall():
                # Mostramos los datos recuperados de MySQL
                self.lista.insert(tk.END, f"ID: {fila[0]} | Nombre: {fila[1]} | Edad: {fila[2]} | User: {fila[3]}")
            cursor.close()
            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error al leer: {e}")
    def crear(self):
        try:
            conexion = conectar1()
            cursor = conexion.cursor()
            sql = "INSERT INTO pacientes (id_pac, nombre, edad, usuario, password) VALUES (%s, %s, %s, %s, %s)"
            datos = (self.ent_id.get(), self.ent_nombre.get(), self.ent_edad.get(), self.ent_usuario.get(), self.ent_password.get())
            cursor.execute(sql, datos)
            conexion.commit()

            self.ent_id.delete(0, tk.END)
            self.ent_nombre.delete(0, tk.END)
            self.ent_edad.delete(0, tk.END)
            self.ent_usuario.delete(0, tk.END)
            self.ent_password.delete(0, tk.END)
            
            messagebox.showinfo("Éxito", "Paciente registrado correctamente")
            cursor.close()
            conexion.close()
            self.leer() 
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar: {e}")
   
    def eliminar(self):
        id_a_borrar = self.ent_id.get()
        
        if id_a_borrar == "":
            messagebox.showwarning("Atención", "Debes escribir el ID del paciente que deseas eliminar")
            return

        confirmacion = messagebox.askyesno("Confirmar", f"¿Estás seguro de eliminar al paciente {id_a_borrar}?")
        
        if confirmacion:
            try:
                conexion = conectar1()
                cursor = conexion.cursor()
                sql = "DELETE FROM pacientes WHERE id_pac = %s"
                cursor.execute(sql, (id_a_borrar,))
                conexion.commit()
                
                messagebox.showinfo("Éxito", "Paciente eliminado correctamente")
                
                self.ent_id.delete(0, tk.END)
                self.ent_nombre.delete(0, tk.END)
                self.ent_edad.delete(0, tk.END)
                self.ent_usuario.delete(0, tk.END)
                self.ent_password.delete(0, tk.END)
                
                cursor.close()
                conexion.close()
                self.leer()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CRUDPacientes(root)
    root.mainloop()