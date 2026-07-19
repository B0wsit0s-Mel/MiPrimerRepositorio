import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
import mysql.connector
from mysql.connector import Error
import hashlib

# ==========================================
# PALETA DE COLORES - VitalCare Tech
# Tonos claros, azul-verdoso (teal), pensado
# para una app de escritorio de geriatría.
# ==========================================
COLOR_BG = "#F4F9F8"           # Fondo general (blanco menta muy claro)
COLOR_CARD = "#FFFFFF"         # Tarjetas / formularios
COLOR_BORDER = "#DCEDEA"       # Bordes suaves

COLOR_SIDEBAR = "#2F6F6B"      # Sidebar (teal oscuro)
COLOR_SIDEBAR_ACTIVE = "#3AAFA9"  # Item activo del sidebar
COLOR_SIDEBAR_TEXT = "#EAF6F4"

COLOR_PRIMARY = "#3AAFA9"      # Acento principal (teal)
COLOR_PRIMARY_HOVER = "#2F8F89"

COLOR_SUCCESS = "#6FCF97"
COLOR_SUCCESS_HOVER = "#57BD82"
COLOR_WARNING = "#F2C94C"
COLOR_WARNING_HOVER = "#DDB53E"
COLOR_DANGER = "#EB5757"
COLOR_DANGER_HOVER = "#D64545"

COLOR_TEXT = "#17332F"         # Texto principal
COLOR_MUTED = "#5F7C78"        # Texto secundario

# ==========================================
# CONFIGURACIÓN GLOBAL DE CUSTOMTKINTER
# ==========================================
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")


def hash_password(plain_text: str) -> str:
    """Genera un hash SHA-256 de la contraseña (mismo formato que el usuario
    'admin' insertado por defecto en el script SQL)."""
    return hashlib.sha256(plain_text.encode("utf-8")).hexdigest()


# ==========================================
# CLASE DE CONEXIÓN A BASE DE DATOS
# ==========================================
class DatabaseHelper:
    def __init__(self):
        self.host = 'localhost'
        self.database = 'sgipg_db'
        self.user = 'root'      # Cambia por tu usuario
        self.password = 'atem.123'      # Cambia por tu contraseña

    def connect(self):
        try:
            conn = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            return conn
        except Error as e:
            messagebox.showerror("Error de Conexión", f"Error conectando a MySQL: {e}")
            return None


# ==========================================
# VENTANA DE LOGIN
# ==========================================
class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("VitalCare Tech - Iniciar Sesión")
        self.geometry("420x480")
        self.resizable(False, False)
        self.configure(fg_color=COLOR_BG)

        self.db = DatabaseHelper()

        # --- Tarjeta central ---
        card = ctk.CTkFrame(self, corner_radius=20, fg_color=COLOR_CARD,
                             border_width=1, border_color=COLOR_BORDER)
        card.pack(expand=True, fill="both", padx=35, pady=40)

        # Icono circular
        icon_holder = ctk.CTkFrame(card, width=64, height=64, corner_radius=32,
                                    fg_color=COLOR_PRIMARY)
        icon_holder.pack(pady=(35, 15))
        icon_holder.pack_propagate(False)
        ctk.CTkLabel(icon_holder, text="⚕", font=ctk.CTkFont(size=28),
                     text_color="white").pack(expand=True)

        ctk.CTkLabel(card, text="VitalCare Tech", font=ctk.CTkFont(size=22, weight="bold"),
                     text_color=COLOR_TEXT).pack(pady=(0, 2))
        ctk.CTkLabel(card, text="Sistema de Gestión Integral\npara Pacientes Geriátricos",
                     font=ctk.CTkFont(size=12), text_color=COLOR_MUTED,
                     justify="center").pack(pady=(0, 25))

        self.ent_login = ctk.CTkEntry(card, width=260, height=38, corner_radius=10,
                                       placeholder_text="Usuario",
                                       fg_color="#F0F7F6", border_color=COLOR_BORDER,
                                       text_color=COLOR_TEXT)
        self.ent_login.pack(pady=8)

        self.ent_pass = ctk.CTkEntry(card, width=260, height=38, corner_radius=10, show="*",
                                      placeholder_text="Contraseña",
                                      fg_color="#F0F7F6", border_color=COLOR_BORDER,
                                      text_color=COLOR_TEXT)
        self.ent_pass.pack(pady=8)
        self.ent_pass.bind("<Return>", lambda event: self.do_login())

        ctk.CTkButton(card, text="Ingresar", width=260, height=40, corner_radius=10,
                      fg_color=COLOR_PRIMARY, hover_color=COLOR_PRIMARY_HOVER,
                      font=ctk.CTkFont(size=14, weight="bold"),
                      command=self.do_login).pack(pady=(20, 10))

        self.lbl_status = ctk.CTkLabel(card, text="", text_color=COLOR_DANGER,
                                        font=ctk.CTkFont(size=12))
        self.lbl_status.pack(pady=(0, 15))

    def do_login(self):
        login = self.ent_login.get().strip()
        pwd = self.ent_pass.get().strip()

        if not login or not pwd:
            self.lbl_status.configure(text="Ingresa usuario y contraseña.")
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute(
                "SELECT id_usuario, nombre_completo, rol, password_hash FROM usuarios WHERE usuario_login=%s",
                (login,)
            )
            row = cursor.fetchone()

            if not row:
                self.lbl_status.configure(text="Usuario o contraseña incorrectos.")
                return

            id_usuario, nombre_completo, rol, password_hash = row

            if hash_password(pwd) != password_hash:
                self.lbl_status.configure(text="Usuario o contraseña incorrectos.")
                return

            if rol == "Administrador":
                self.destroy()
                app = AdminDashboard(usuario_actual=nombre_completo)
                app.mainloop()
            else:
                messagebox.showinfo(
                    "Acceso limitado",
                    f"Bienvenido {nombre_completo}. El panel para el rol '{rol}' aún no está implementado."
                )

        except Error as e:
            messagebox.showerror("Error", f"Error al iniciar sesión: {e}")
        finally:
            cursor.close()
            conn.close()


# ==========================================
# INTERFAZ Y LÓGICA DEL ADMINISTRADOR
# ==========================================
class AdminDashboard(ctk.CTk):
    def __init__(self, usuario_actual="Administrador"):
        super().__init__()
        self.title("VitalCare Tech - Panel de Administrador")
        self.geometry("1100x700")
        self.minsize(950, 600)
        self.configure(fg_color=COLOR_BG)

        self.db = DatabaseHelper()
        self.usuario_actual = usuario_actual

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main_area()

        self.frames = {}
        self._build_usuarios_view()
        self._build_medicamentos_view()

        self.show_view("usuarios")

    # ---------------------------------------------------------
    # SIDEBAR
    # ---------------------------------------------------------
    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=230, corner_radius=0, fg_color=COLOR_SIDEBAR)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        # Logo / marca
        logo_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        logo_frame.pack(pady=(30, 10), padx=20, fill="x")
        ctk.CTkLabel(logo_frame, text="⚕ VitalCare", font=ctk.CTkFont(size=19, weight="bold"),
                     text_color="white").pack(anchor="w")
        ctk.CTkLabel(logo_frame, text="Tech · Panel Admin", font=ctk.CTkFont(size=11),
                     text_color=COLOR_SIDEBAR_TEXT).pack(anchor="w")

        ctk.CTkFrame(sidebar, height=1, fg_color="#3D8781").pack(fill="x", padx=20, pady=15)

        # Botones de navegación
        self.btn_nav_usuarios = ctk.CTkButton(
            sidebar, text="👥  Usuarios", anchor="w", corner_radius=10, height=42,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="transparent", hover_color=COLOR_SIDEBAR_ACTIVE, text_color="white",
            command=lambda: self.show_view("usuarios")
        )
        self.btn_nav_usuarios.pack(fill="x", padx=15, pady=4)

        self.btn_nav_meds = ctk.CTkButton(
            sidebar, text="💊  Medicamentos", anchor="w", corner_radius=10, height=42,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="transparent", hover_color=COLOR_SIDEBAR_ACTIVE, text_color="white",
            command=lambda: self.show_view("medicamentos")
        )
        self.btn_nav_meds.pack(fill="x", padx=15, pady=4)

        # Espaciador y usuario / logout hasta abajo
        ctk.CTkLabel(sidebar, text="", fg_color="transparent").pack(expand=True, fill="both")

        ctk.CTkFrame(sidebar, height=1, fg_color="#3D8781").pack(fill="x", padx=20, pady=10)

        user_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        user_frame.pack(fill="x", padx=20, pady=(0, 10))
        ctk.CTkLabel(user_frame, text="Sesión activa", font=ctk.CTkFont(size=10),
                     text_color=COLOR_SIDEBAR_TEXT).pack(anchor="w")
        ctk.CTkLabel(user_frame, text=self.usuario_actual, font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="white").pack(anchor="w")

        ctk.CTkButton(sidebar, text="Cerrar sesión", corner_radius=10, height=36,
                      fg_color="transparent", hover_color=COLOR_DANGER, text_color="white",
                      border_width=1, border_color=COLOR_SIDEBAR_TEXT,
                      font=ctk.CTkFont(size=12),
                      command=self.logout).pack(fill="x", padx=20, pady=(0, 25))

    def logout(self):
        self.destroy()
        login = LoginWindow()
        login.mainloop()

    # ---------------------------------------------------------
    # ÁREA PRINCIPAL
    # ---------------------------------------------------------
    def _build_main_area(self):
        main = ctk.CTkFrame(self, fg_color=COLOR_BG, corner_radius=0)
        main.grid(row=0, column=1, sticky="nsew")
        main.grid_rowconfigure(1, weight=1)
        main.grid_columnconfigure(0, weight=1)

        self.lbl_page_title = ctk.CTkLabel(
            main, text="Gestión de Usuarios", font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLOR_TEXT, anchor="w"
        )
        self.lbl_page_title.grid(row=0, column=0, sticky="w", padx=30, pady=(25, 10))

        self.content_container = ctk.CTkFrame(main, fg_color=COLOR_BG)
        self.content_container.grid(row=1, column=0, sticky="nsew", padx=30, pady=(0, 20))
        self.content_container.grid_rowconfigure(0, weight=1)
        self.content_container.grid_columnconfigure(0, weight=1)

        # Estilo claro para las tablas (Treeview)
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("Treeview",
                         background="white",
                         foreground=COLOR_TEXT,
                         rowheight=30,
                         fieldbackground="white",
                         borderwidth=0,
                         font=("Segoe UI", 10))
        style.configure("Treeview.Heading",
                         background=COLOR_PRIMARY,
                         foreground="white",
                         font=("Segoe UI", 10, "bold"),
                         borderwidth=0)
        style.map("Treeview.Heading", background=[("active", COLOR_PRIMARY_HOVER)])
        style.map("Treeview", background=[("selected", COLOR_PRIMARY)],
                  foreground=[("selected", "white")])

    def show_view(self, name):
        for frame in self.frames.values():
            frame.grid_forget()

        active_style = dict(fg_color=COLOR_SIDEBAR_ACTIVE)
        inactive_style = dict(fg_color="transparent")
        self.btn_nav_usuarios.configure(**(active_style if name == "usuarios" else inactive_style))
        self.btn_nav_meds.configure(**(active_style if name == "medicamentos" else inactive_style))

        if name == "usuarios":
            self.lbl_page_title.configure(text="Gestión de Usuarios")
            self.frames["usuarios"].grid(row=0, column=0, sticky="nsew")
            self.read_usuarios()
        else:
            self.lbl_page_title.configure(text="Catálogo de Medicamentos")
            self.frames["medicamentos"].grid(row=0, column=0, sticky="nsew")
            self.read_medicamentos()

    # ---------------------------------------------------------
    # VISTA: GESTIÓN DE USUARIOS (CRUD)
    # ---------------------------------------------------------
    def _build_usuarios_view(self):
        frame = ctk.CTkFrame(self.content_container, fg_color=COLOR_BG)
        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)
        self.frames["usuarios"] = frame

        # --- Tarjeta de formulario ---
        card = ctk.CTkFrame(frame, corner_radius=15, fg_color=COLOR_CARD,
                             border_width=1, border_color=COLOR_BORDER)
        card.grid(row=0, column=0, sticky="ew", pady=(0, 15))

        form = ctk.CTkFrame(card, fg_color="transparent")
        form.pack(fill="x", padx=20, pady=20)

        self._campo(form, "Nombre Completo", 0, 0)
        self.ent_nombre_usu = self._entry(form, "Ej. Juan Pérez", 0, 1)

        self._campo(form, "Usuario (Login)", 0, 2)
        self.ent_login = self._entry(form, "Ej. juanp123", 0, 3)

        self._campo(form, "Contraseña", 1, 0)
        self.ent_pass = self._entry(form, "********", 1, 1, show="*")

        self._campo(form, "Rol", 1, 2)
        self.cmb_rol = ctk.CTkComboBox(form, values=["Paciente", "Cuidador", "Medico", "Administrador"],
                                        state="readonly", width=220, height=36, corner_radius=10,
                                        fg_color="#F0F7F6", border_color=COLOR_BORDER,
                                        text_color=COLOR_TEXT, button_color=COLOR_PRIMARY,
                                        button_hover_color=COLOR_PRIMARY_HOVER)
        self.cmb_rol.grid(row=1, column=3, padx=10, pady=8, sticky="w")
        self.cmb_rol.set("Paciente")

        btns = ctk.CTkFrame(card, fg_color="transparent")
        btns.pack(fill="x", padx=20, pady=(0, 20))

        self._boton(btns, "＋  Crear Usuario", COLOR_SUCCESS, COLOR_SUCCESS_HOVER, self.create_usuario)
        self._boton(btns, "✎  Actualizar", COLOR_WARNING, COLOR_WARNING_HOVER, self.update_usuario, text_dark=True)
        self._boton(btns, "🗑  Eliminar", COLOR_DANGER, COLOR_DANGER_HOVER, self.delete_usuario)
        self._boton_outline(btns, "Limpiar", self.clear_user_form)

        # --- Tabla ---
        table_card = ctk.CTkFrame(frame, corner_radius=15, fg_color=COLOR_CARD,
                                   border_width=1, border_color=COLOR_BORDER)
        table_card.grid(row=1, column=0, sticky="nsew")
        table_card.grid_rowconfigure(0, weight=1)
        table_card.grid_columnconfigure(0, weight=1)

        columns = ("ID", "Nombre", "Usuario", "Rol")
        self.tv_usuarios = ttk.Treeview(table_card, columns=columns, show="headings")
        for col in columns:
            self.tv_usuarios.heading(col, text=col)
            self.tv_usuarios.column(col, width=200, anchor="center")
        self.tv_usuarios.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
        self.tv_usuarios.bind("<Double-1>", self.select_usuario)

    # ---------------------------------------------------------
    # MÉTODOS CRUD - USUARIOS
    # ---------------------------------------------------------
    def create_usuario(self):
        nom = self.ent_nombre_usu.get().strip()
        log = self.ent_login.get().strip()
        pwd = self.ent_pass.get().strip()
        rol = self.cmb_rol.get()

        if not nom or not log or not pwd:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            sql = "INSERT INTO usuarios (nombre_completo, usuario_login, password_hash, rol) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (nom, log, hash_password(pwd), rol))
            conn.commit()
            messagebox.showinfo("Éxito", "Usuario creado correctamente.")
            self.clear_user_form()
            self.read_usuarios()
        except Error as e:
            messagebox.showerror("Error", f"Error al guardar: {e}")
        finally:
            cursor.close()
            conn.close()

    def read_usuarios(self):
        for item in self.tv_usuarios.get_children():
            self.tv_usuarios.delete(item)

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_usuario, nombre_completo, usuario_login, rol FROM usuarios")
            rows = cursor.fetchall()
            for row in rows:
                self.tv_usuarios.insert("", tk.END, values=row)
        except Error as e:
            messagebox.showerror("Error", f"Error al consultar usuarios: {e}")
        finally:
            cursor.close()
            conn.close()

    def select_usuario(self, event):
        selected = self.tv_usuarios.focus()
        values = self.tv_usuarios.item(selected, 'values')
        if values:
            self.clear_user_form()
            self.selected_user_id = values[0]
            self.ent_nombre_usu.insert(0, values[1])
            self.ent_login.insert(0, values[2])
            self.cmb_rol.set(values[3])

    def update_usuario(self):
        if not hasattr(self, 'selected_user_id'):
            messagebox.showwarning("Advertencia", "Seleccione un usuario de la lista con doble clic.")
            return

        nom = self.ent_nombre_usu.get().strip()
        rol = self.cmb_rol.get()

        if not nom:
            messagebox.showwarning("Advertencia", "El nombre no puede estar vacío.")
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            sql = "UPDATE usuarios SET nombre_completo=%s, rol=%s WHERE id_usuario=%s"
            cursor.execute(sql, (nom, rol, self.selected_user_id))
            conn.commit()
            messagebox.showinfo("Éxito", "Usuario actualizado.")
            self.clear_user_form()
            self.read_usuarios()
            del self.selected_user_id
        except Error as e:
            messagebox.showerror("Error", f"Error al actualizar: {e}")
        finally:
            cursor.close()
            conn.close()

    def delete_usuario(self):
        if not hasattr(self, 'selected_user_id'):
            messagebox.showwarning("Advertencia", "Seleccione un usuario de la lista.")
            return

        resp = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este usuario?")
        if not resp:
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM usuarios WHERE id_usuario=%s", (self.selected_user_id,))
            conn.commit()
            messagebox.showinfo("Éxito", "Usuario eliminado.")
            self.clear_user_form()
            self.read_usuarios()
            del self.selected_user_id
        except Error as e:
            messagebox.showerror("Error", f"Error al eliminar: {e}")
        finally:
            cursor.close()
            conn.close()

    def clear_user_form(self):
        self.ent_nombre_usu.delete(0, tk.END)
        self.ent_login.delete(0, tk.END)
        self.ent_pass.delete(0, tk.END)
        self.cmb_rol.set("Paciente")
        if hasattr(self, 'selected_user_id'):
            del self.selected_user_id

    # ---------------------------------------------------------
    # VISTA: CATÁLOGO DE MEDICAMENTOS (CRUD)
    # ---------------------------------------------------------
    def _build_medicamentos_view(self):
        frame = ctk.CTkFrame(self.content_container, fg_color=COLOR_BG)
        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)
        self.frames["medicamentos"] = frame

        card = ctk.CTkFrame(frame, corner_radius=15, fg_color=COLOR_CARD,
                             border_width=1, border_color=COLOR_BORDER)
        card.grid(row=0, column=0, sticky="ew", pady=(0, 15))

        form = ctk.CTkFrame(card, fg_color="transparent")
        form.pack(fill="x", padx=20, pady=20)

        self._campo(form, "Nombre Comercial", 0, 0)
        self.ent_med_nom = self._entry(form, "Ej. Aspirina", 0, 1)

        self._campo(form, "Sustancia Activa", 0, 2)
        self.ent_med_sus = self._entry(form, "Ej. Ácido acetilsalicílico", 0, 3)

        self._campo(form, "Dosis/Gramaje", 1, 0)
        self.ent_med_dos = self._entry(form, "Ej. 500mg", 1, 1)

        btns = ctk.CTkFrame(card, fg_color="transparent")
        btns.pack(fill="x", padx=20, pady=(0, 20))

        self._boton(btns, "＋  Agregar al Catálogo", COLOR_SUCCESS, COLOR_SUCCESS_HOVER, self.create_medicamento)
        self._boton(btns, "✎  Actualizar", COLOR_WARNING, COLOR_WARNING_HOVER, self.update_medicamento, text_dark=True)
        self._boton(btns, "🗑  Eliminar", COLOR_DANGER, COLOR_DANGER_HOVER, self.delete_medicamento)
        self._boton_outline(btns, "Limpiar", self.clear_med_form)

        table_card = ctk.CTkFrame(frame, corner_radius=15, fg_color=COLOR_CARD,
                                   border_width=1, border_color=COLOR_BORDER)
        table_card.grid(row=1, column=0, sticky="nsew")
        table_card.grid_rowconfigure(0, weight=1)
        table_card.grid_columnconfigure(0, weight=1)

        columns = ("ID", "Nombre Comercial", "Sustancia Activa", "Dosis")
        self.tv_meds = ttk.Treeview(table_card, columns=columns, show="headings")
        for col in columns:
            self.tv_meds.heading(col, text=col)
            self.tv_meds.column(col, width=200, anchor="center")
        self.tv_meds.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
        self.tv_meds.bind("<Double-1>", self.select_medicamento)

    # ---------------------------------------------------------
    # MÉTODOS CRUD - MEDICAMENTOS
    # ---------------------------------------------------------
    def create_medicamento(self):
        nom = self.ent_med_nom.get().strip()
        sus = self.ent_med_sus.get().strip()
        dos = self.ent_med_dos.get().strip()

        if not nom or not sus or not dos:
            messagebox.showwarning("Advertencia", "Llene todos los datos del medicamento.")
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO medicamentos (nombre_comercial, sustancia_activa, dosis_gramaje) VALUES (%s, %s, %s)",
                (nom, sus, dos)
            )
            conn.commit()
            messagebox.showinfo("Éxito", "Medicamento agregado correctamente.")
            self.clear_med_form()
            self.read_medicamentos()
        except Error as e:
            messagebox.showerror("Error", f"Error al guardar el medicamento: {e}")
        finally:
            cursor.close()
            conn.close()

    def read_medicamentos(self):
        for item in self.tv_meds.get_children():
            self.tv_meds.delete(item)

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_medicamento, nombre_comercial, sustancia_activa, dosis_gramaje FROM medicamentos")
            for row in cursor.fetchall():
                self.tv_meds.insert("", tk.END, values=row)
        except Error as e:
            messagebox.showerror("Error", f"Error al consultar medicamentos: {e}")
        finally:
            cursor.close()
            conn.close()

    def select_medicamento(self, event):
        selected = self.tv_meds.focus()
        values = self.tv_meds.item(selected, 'values')
        if values:
            self.clear_med_form()
            self.selected_med_id = values[0]
            self.ent_med_nom.insert(0, values[1])
            self.ent_med_sus.insert(0, values[2])
            self.ent_med_dos.insert(0, values[3])

    def update_medicamento(self):
        if not hasattr(self, 'selected_med_id'):
            messagebox.showwarning("Advertencia", "Seleccione un medicamento de la lista con doble clic.")
            return

        nom = self.ent_med_nom.get().strip()
        sus = self.ent_med_sus.get().strip()
        dos = self.ent_med_dos.get().strip()

        if not nom or not sus or not dos:
            messagebox.showwarning("Advertencia", "Llene todos los datos del medicamento.")
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE medicamentos SET nombre_comercial=%s, sustancia_activa=%s, dosis_gramaje=%s WHERE id_medicamento=%s",
                (nom, sus, dos, self.selected_med_id)
            )
            conn.commit()
            messagebox.showinfo("Éxito", "Medicamento actualizado.")
            self.clear_med_form()
            self.read_medicamentos()
        except Error as e:
            messagebox.showerror("Error", f"Error al actualizar el medicamento: {e}")
        finally:
            cursor.close()
            conn.close()

    def delete_medicamento(self):
        if not hasattr(self, 'selected_med_id'):
            messagebox.showwarning("Advertencia", "Seleccione un medicamento de la lista.")
            return

        resp = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este medicamento del catálogo?")
        if not resp:
            return

        conn = self.db.connect()
        if not conn:
            return
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM medicamentos WHERE id_medicamento=%s", (self.selected_med_id,))
            conn.commit()
            messagebox.showinfo("Éxito", "Medicamento eliminado.")
            self.clear_med_form()
            self.read_medicamentos()
        except Error as e:
            messagebox.showerror("Error", f"Error al eliminar el medicamento: {e}")
        finally:
            cursor.close()
            conn.close()

    def clear_med_form(self):
        self.ent_med_nom.delete(0, tk.END)
        self.ent_med_sus.delete(0, tk.END)
        self.ent_med_dos.delete(0, tk.END)
        if hasattr(self, 'selected_med_id'):
            del self.selected_med_id

    # ---------------------------------------------------------
    # HELPERS DE UI (para no repetir estilos)
    # ---------------------------------------------------------
    def _campo(self, parent, texto, row, col):
        ctk.CTkLabel(parent, text=texto, font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=COLOR_TEXT).grid(row=row, column=col, padx=10, pady=(8, 0), sticky="w")

    def _entry(self, parent, placeholder, row, col, show=None):
        ent = ctk.CTkEntry(parent, width=220, height=36, corner_radius=10,
                            placeholder_text=placeholder, show=show,
                            fg_color="#F0F7F6", border_color=COLOR_BORDER,
                            text_color=COLOR_TEXT)
        ent.grid(row=row, column=col, padx=10, pady=8, sticky="w")
        return ent

    def _boton(self, parent, texto, color, color_hover, comando, text_dark=False):
        ctk.CTkButton(parent, text=texto, corner_radius=10, height=38,
                      fg_color=color, hover_color=color_hover,
                      text_color=COLOR_TEXT if text_dark else "white",
                      font=ctk.CTkFont(size=12, weight="bold"),
                      command=comando).pack(side="left", padx=(0, 10))

    def _boton_outline(self, parent, texto, comando):
        ctk.CTkButton(parent, text=texto, corner_radius=10, height=38,
                      fg_color="transparent", hover_color="#E8F3F1",
                      text_color=COLOR_MUTED, border_width=1, border_color=COLOR_MUTED,
                      font=ctk.CTkFont(size=12),
                      command=comando).pack(side="left", padx=(0, 10))


# --- Arranque de la Aplicación ---
if __name__ == "__main__":
    login = LoginWindow()
    login.mainloop()