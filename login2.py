import tkinter as tk
from tkinter import messagebox
import hashlib 
from conexion import conectar 

class Login:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Inicio de sesión")
        
        # 1. Configurar pantalla completa
        self.ventana.attributes('-fullscreen', True)
        
        # 2. Interceptar y bloquear el botón "X" o Alt+F4
        self.ventana.protocol("WM_DELETE_WINDOW", self.bloquear_cierre)

        self.crear_interfaz()

    def bloquear_cierre(self):
        # Función que se activa si el usuario intenta forzar el cierre
        messagebox.showwarning("Acción bloqueada", "Debes usar el botón 'Salir' para cerrar el sistema.")

    def crear_interfaz(self):
        tk.Label(self.ventana, text="Usuario").pack(pady=5)
        self.entry_usuario = tk.Entry(self.ventana)
        self.entry_usuario.pack()

        tk.Label(self.ventana, text="Contraseña").pack(pady=5)
        self.entry_password = tk.Entry(self.ventana, show="*")
        self.entry_password.pack()

        tk.Button(self.ventana, text="Ingresar", command=self.validar_login).pack(pady=20)
        
        # Botón seguro para salir, ya que la "X" está bloqueada
        tk.Button(self.ventana, text="Salir", command=self.ventana.destroy).pack(pady=10)

    def validar_login(self):
        usuario = self.entry_usuario.get()
        password = self.entry_password.get()

        if usuario == "" or password == "":
            messagebox.showwarning("Campos vacíos", "Debe llenar todos los campos")
            return 
        
        # 3. Convertir la contraseña ingresada a texto cifrado SHA-256
        password_cifrada = hashlib.sha256(password.encode('utf-8')).hexdigest()

        try:
            # Invoca a la función conectar() 
            conexion = conectar()
            cursor = conexion.cursor()

            # 4. Solicitamos el rol (nivel) desde la tabla usuarios
            consulta = """
                SELECT usuario, password, rol FROM usuarios
                WHERE usuario = %s AND password = %s
            """
            cursor.execute(consulta, (usuario, password_cifrada))
            resultado = cursor.fetchone()

            if resultado:
                # Extraemos el rol (índice 2 porque es la tercera columna en el SELECT)
                nivel_obtenido = resultado[2] 
                
                messagebox.showinfo("Acceso correcto", f"Bienvenido.\nNivel: {nivel_obtenido}")
                cursor.close()
                conexion.close()
                self.ventana.destroy()
                
                # Le enviamos el rol validado al menú principal
                self.abrir_menu(nivel_obtenido)
            else:
                messagebox.showerror("Error", "Usuario o contraseña incorrectos")
                cursor.close()
                conexion.close()  
        except Exception as e:
            messagebox.showerror("Error de conexión", f"No se puede conectar a la BD\n{e}")

    def abrir_menu(self, nivel):
        ventana_menu = tk.Tk()
        ventana_menu.title("Menú principal")
        
        # Mantener protección y pantalla completa en el nuevo menú
        ventana_menu.attributes('-fullscreen', True)
        ventana_menu.protocol("WM_DELETE_WINDOW", self.bloquear_cierre)

        tk.Label(ventana_menu, text="Sistema Escuela", font=("Arial", 16)).pack(pady=30)
        
        # 5. Lógica de 2 niveles de usuario (Roles)
        if nivel == "Administrador":
            tk.Label(ventana_menu, text="Menú de Administrador", fg="red").pack(pady=10)
            tk.Button(ventana_menu, text="Gestionar Usuarios").pack(pady=5)
            tk.Button(ventana_menu, text="Configuración del Sistema").pack(pady=5)
        elif nivel == "Estudiante":
            tk.Label(ventana_menu, text="Menú de Estudiante", fg="blue").pack(pady=10)
            tk.Button(ventana_menu, text="Consultar Calificaciones").pack(pady=5)
            tk.Button(ventana_menu, text="Ver Horario").pack(pady=5)
        
        # Botón para cerrar la aplicación desde el menú
        tk.Button(ventana_menu, text="Cerrar Sesión y Salir", command=ventana_menu.destroy).pack(pady=50)
        
        ventana_menu.mainloop()