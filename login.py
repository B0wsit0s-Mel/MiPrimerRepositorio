import tkinter as tk
from tkinter import messagebox
from conexion import conectar 

class Login():
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Inicio de sesión")
        self.ventana.geometry("350x250")
        self.crear_interfaz()

    def crear_interfaz(self):
        tk.Label(self.ventana, text="Usuario").pack(pady=5)
        self.entry_usuario = tk.Entry(self.ventana)
        self.entry_usuario.pack()

        tk.Label(self.ventana, text="Contraseña").pack(pady=5)
        self.entry_password = tk.Entry(self.ventana, show="*")
        self.entry_password.pack()

        tk.Button(self.ventana, text="Ingresar", command=self.validar_login).pack(pady=20)

    def validar_login(self):
        usuario = self.entry_usuario.get()
        password = self.entry_password.get()

        if usuario == "" or password == "":
            messagebox.showwarning("Campos vacíos", "Debe llenar todos los campos")
            return 
        
        try:
            conexion = conectar()
            cursor = conexion.cursor()

            consulta = """
                SELECT * FROM usuarios
                WHERE usuario = %s AND password = %s
            """
            cursor.execute(consulta, (usuario, password))
            resultado = cursor.fetchone()

            if resultado:
                messagebox.showinfo("Acceso correcto", "Bienvenido al sistema")
                cursor.close()
                conexion.close()
                self.ventana.destroy()
                self.abrir_menu()
            else:
                messagebox.showerror("Error", "Usuario o contraseña incorrectos")
                cursor.close()
                conexion.close()  
        except Exception as e:
            messagebox.showerror("Error de conexión", f"No se puede conectar a la BD\n{e}")

    def abrir_menu(self):
        ventana_menu = tk.Tk()
        ventana_menu.title("Menu principal")
        ventana_menu.geometry("400x300")

        tk.Label(ventana_menu, text="Sistema Escuela", font=("Arial", 16)).pack(pady=30)
        tk.Label(ventana_menu, text="Aqui ira el menu principal").pack()
        
        ventana_menu.mainloop()