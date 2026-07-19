import tkinter as tk # importamos la libreria para hacer la interfaz grafica
from tkinter import ttk, messagebox # traemos herramientas para la tabla y ventanas de alerta
import csv # esto es para el reto de exportar a excel/csv
from conexion import conectar # jalamos la conexion a mysql que ya teniamos en otra actv

class ReportesAlumnos: # creamos la clase principal de nuestra pantalla
    def __init__(self, ventana): # funcion que arranca todo al inicio
        self.ventana = ventana # guardamos la ventana en una variable propia
        self.ventana.title("Reportes de Alumnos") # le ponemos titulo a la barrita de arriba
        self.ventana.geometry("950x650") # definimos el tamaño a lo ancho y alto
        
        self.crear_interfaz() # llamamos a la funcion que dibuja los botones
        self.mostrar_todos() # cargamos la lista de alumnos en cuanto abre

    def crear_interfaz(self): # aqui armamos todo lo visual
        # ponemos el titulo grandote en la ventana
        titulo = tk.Label(self.ventana, text="REPORTES DE ALUMNOS", font=("Arial", 16, "bold"))
        titulo.pack(pady=10) # lo acomodamos con un poco de espacio arriba y abajo

        # creamos un espacio (frame) para agrupar lo del buscador
        frame_busqueda = tk.Frame(self.ventana)
        frame_busqueda.pack(pady=10) # lo ponemos en la pantalla

        # letrero que dice Buscar nombre
        tk.Label(frame_busqueda, text="Buscar nombre:").grid(row=0, column=0, padx=5)
        self.entry_nombre = tk.Entry(frame_busqueda, width=25) # cajita para escribir el nombre
        self.entry_nombre.grid(row=0, column=1, padx=5) # acomodamos la cajita
        
        # boton que activa la funcion de buscar
        tk.Button(frame_busqueda, text="Buscar", command=self.buscar_nombre).grid(row=0, column=2, padx=5)

        # letrero que dice Carrera
        tk.Label(frame_busqueda, text="Carrera:").grid(row=0, column=3, padx=5)
        self.entry_carrera = tk.Entry(frame_busqueda, width=25) # cajita para escribir la carrera
        self.entry_carrera.grid(row=0, column=4, padx=5) # acomodamos la cajita
        
        # boton que activa el filtro por carrera
        tk.Button(frame_busqueda, text="Filtrar", command=self.filtrar_carrera).grid(row=0, column=5, padx=5)

        # creamos otro espacio para los botones de abajo
        frame_botones = tk.Frame(self.ventana)
        frame_botones.pack(pady=10) # lo mostramos en pantalla

        # boton para ver a todos
        tk.Button(frame_botones, text="Mostrar todos", width=15, command=self.mostrar_todos).grid(row=0, column=0, padx=5)
        # boton para ordenar por abecedario
        tk.Button(frame_botones, text="Ordenar A-Z", width=15, command=self.ordenar_nombre).grid(row=0, column=1, padx=5)
        # boton para ver cuantos alumnos hay en total
        tk.Button(frame_botones, text="Total alumnos", width=15, command=self.total_alumnos).grid(row=0, column=2, padx=5)
        # boton para ver la cantidad agrupada por carrera
        tk.Button(frame_botones, text="Alumnos por carrera", width=18, command=self.alumnos_por_carrera).grid(row=0, column=3, padx=5)
        
        # boton del reto 1 para las estadisticas, lo pinto de azul clarito
        tk.Button(frame_botones, text="Estadísticas", width=15, bg="lightblue", command=self.estadisticas).grid(row=1, column=0, pady=10, padx=5)
        # boton del reto 2 para el csv, lo pinto de verde clarito
        tk.Button(frame_botones, text="Exportar a CSV", width=15, bg="lightgreen", command=self.exportar_csv).grid(row=1, column=1, pady=10, padx=5)

        # configuramos la tabla donde se van a ver los datos
        self.tabla = ttk.Treeview(self.ventana, columns=("id", "nombre", "carrera"), show="headings")
        self.tabla.heading("id", text="ID") # titulo de la columna 1
        self.tabla.heading("nombre", text="Nombre") # titulo de la columna 2
        self.tabla.heading("carrera", text="Carrera") # titulo de la columna 3
        self.tabla.pack(pady=20, fill="both", expand=True) # hacemos que la tabla llene el espacio vacio

    def limpiar_tabla(self): # funcion para vaciar la tabla visual
        for fila in self.tabla.get_children(): # recorremos cada fila que exista ahorita
            self.tabla.delete(fila) # la borramos para que no se empalmen datos

    def mostrar_resultados(self, consulta, parametros=None): # funcion general para no repetir codigo sql
        self.limpiar_tabla() # borramos lo de la busqueda anterior
        
        # regresamos las 3 columnas por si estabamos en la vista agrupada
        self.tabla["columns"] = ("id", "nombre", "carrera")
        self.tabla.heading("id", text="ID") # regresamos el titulo id
        self.tabla.heading("nombre", text="Nombre") # regresamos el titulo nombre
        self.tabla.heading("carrera", text="Carrera") # regresamos el titulo carrera
        
        conexion = conectar() # abrimos conexion a mysql
        cursor = conexion.cursor() # preparamos el cursor para mandar comandos
        
        if parametros: # si le mandamos algun dato especifico para buscar...
            cursor.execute(consulta, parametros) # ejecutamos la consulta inyectando los datos
        else: # si no trae parametros...
            cursor.execute(consulta) # ejecutamos la consulta tal cual
            
        resultados = cursor.fetchall() # traemos todos los renglones que encontro
        
        for fila in resultados: # recorremos uno por uno
            self.tabla.insert("", tk.END, values=fila) # los vamos metiendo al final de la tabla
            
        cursor.close() # cerramos cursor
        conexion.close() # cerramos conexion

    def mostrar_todos(self): # boton 1
        consulta = "SELECT id, nombre, carrera FROM alumnos" # query normalito
        self.mostrar_resultados(consulta) # mandamos a ejecutar

    def buscar_nombre(self): # boton 2
        nombre = self.entry_nombre.get().strip() # jalamos lo que escribio y quitamos espacios
        if nombre == "": # si lo dejo en blanco
            messagebox.showwarning("Aviso", "Pon un nombre para buscar") # le avisamos
            return # cortamos la funcion aqui
            
        consulta = "SELECT id, nombre, carrera FROM alumnos WHERE nombre LIKE %s" # usamos LIKE
        self.mostrar_resultados(consulta, ("%" + nombre + "%",)) # mandamos el comodin % para que busque coincidencias

    def filtrar_carrera(self): # boton 3
        carrera = self.entry_carrera.get().strip() # sacamos la carrera de la cajita
        if carrera == "": # si esta vacio
            messagebox.showwarning("Aviso", "Escribe una carrera") # lanzamos alerta
            return # terminamos
            
        consulta = "SELECT id, nombre, carrera FROM alumnos WHERE carrera = %s" # busqueda exacta
        self.mostrar_resultados(consulta, (carrera,)) # mandamos ejecutar

    def ordenar_nombre(self): # boton 4
        consulta = "SELECT id, nombre, carrera FROM alumnos ORDER BY nombre ASC" # query ordenado de la A a la Z
        self.mostrar_resultados(consulta) # ejecutamos

    def total_alumnos(self): # boton 5
        conexion = conectar() # nos conectamos
        cursor = conexion.cursor() # preparamos
        
        cursor.execute("SELECT COUNT(*) FROM alumnos") # contamos desde la base de datos
        total = cursor.fetchone()[0] # sacamos el numero del resultado
        
        cursor.close() # cerramos
        conexion.close() # cerramos
        
        messagebox.showinfo("Total", f"Tenemos registrados: {total} alumnos") # mostramos el pop-up

    def alumnos_por_carrera(self): # boton 6
        self.limpiar_tabla() # borramos datos viejos
        
        self.tabla["columns"] = ("carrera", "total") # ahora solo ocupamos 2 columnas
        self.tabla.heading("carrera", text="Carrera") # titulo 1
        self.tabla.heading("total", text="Total") # titulo 2
        
        conexion = conectar() # abrimos
        cursor = conexion.cursor() # preparamos
        
        cursor.execute("SELECT carrera, COUNT(*) AS total FROM alumnos GROUP BY carrera") # agrupamos y contamos
        resultados = cursor.fetchall() # traemos la tabla temporal
        
        for fila in resultados: # iteramos
            self.tabla.insert("", tk.END, values=fila) # pintamos en pantalla
            
        cursor.close() # limpiamos
        conexion.close() # limpiamos

    def estadisticas(self): # boton del reto 1
        conexion = conectar() # nos conectamos
        cursor = conexion.cursor() # preparamos
        
        try: # intentamos hacer las consultas
            cursor.execute("SELECT COUNT(*) FROM alumnos") # total general
            total_alumnos = cursor.fetchone()[0] # guardamos el numero
            
            cursor.execute("SELECT COUNT(DISTINCT carrera) FROM alumnos") # contamos sin repetir carreras
            total_carreras = cursor.fetchone()[0] # guardamos el total
            
            # sacamos cual es la carrera con mas gente limitando el resultado a 1
            cursor.execute("SELECT carrera, COUNT(*) as total FROM alumnos GROUP BY carrera ORDER BY total DESC LIMIT 1")
            carrera_mayor = cursor.fetchone() # guardamos ese registro
            
            if carrera_mayor: # si encontro algo...
                texto_mayor = f"{carrera_mayor[0]} (con {carrera_mayor[1]} alumnos)" # le damos formato
            else: # si la bd esta vacia...
                texto_mayor = "Sin datos" # ponemos esto
                
            # armamos el mensaje final con saltos de linea
            info = f"Estadísticas:\n\n- Total alumnos: {total_alumnos}\n- Carreras diferentes: {total_carreras}\n- Carrera con más alumnos: {texto_mayor}"
            messagebox.showinfo("Estadísticas", info) # lo lanzamos a pantalla
            
        except Exception as e: # si algo sale mal
            messagebox.showerror("Error", f"Fallo al cargar la info: {e}") # mostramos el error
        finally: # al final pase lo que pase
            cursor.close() # cerramos
            conexion.close() # cerramos

    def exportar_csv(self): # boton del reto 2
        filas = self.tabla.get_children() # sacamos lo que sea que este en la tabla ahorita
        
        if not filas: # si no hay nada
            messagebox.showwarning("Aviso", "La tabla está vacía, no hay nada que exportar") # avisamos al usuario
            return # cortamos la funcion
            
        try: # intentamos crear el archivo
            with open('reporte_alumnos.csv', mode='w', newline='', encoding='utf-8') as archivo: # abrimos modo escritura
                escritor = csv.writer(archivo) # preparamos la herramienta
                
                if len(self.tabla["columns"]) == 3: # si son las 3 columnas de siempre...
                    escritor.writerow(["ID", "Nombre", "Carrera"]) # escribimos esos titulos
                else: # si son 2 columnas (por el boton de agrupar)...
                    escritor.writerow(["Carrera", "Total"]) # escribimos estos otros titulos
                
                datos = [self.tabla.item(fila)["values"] for fila in filas] # sacamos los datos puros en una lista
                escritor.writerows(datos) # los inyectamos de un jalon al excel/csv
                
            messagebox.showinfo("Listo", "Se guardó el archivo reporte_alumnos.csv correctamente") # avisamos que todo chido
        except Exception as e: # por si crashea
            messagebox.showerror("Error", f"No se pudo generar el archivo: {e}") # imprimimos error

if __name__ == "__main__": # esto es para arrancar el programa
    ventana_principal = tk.Tk() # instanciamos la ventana
    app = ReportesAlumnos(ventana_principal) # llamamos a nuestra clase
    ventana_principal.mainloop() # la atoramos en un loop para que no se cierre