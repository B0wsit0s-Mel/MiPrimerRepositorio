import tkinter as tk
from tkinter import ttk, messagebox
from alumno import Alumno
from alumnoDAO import AlumnosDAO

class CRUDAlumnos:
    def __init__(self, ventana):
        self.ventana=ventana
        ventana.geometry("500x300")
        ventana.title("CRUD Alumnos - MongoDB Atlas")
        
        self.dao=AlumnosDAO()
        self.id_seleccionado=None
        
        self.crear_interfaz()
        self.mostrar_alumnos()
    
    def crear_interfaz(self):
        frame_formulario=tk.Frame(self.ventana)
        frame_formulario.pack(pady=15)
        
        tk.Label(frame_formulario,text="Nombre").grid(row=0,column=0,padx=5,pady=5)
        self.entry_nombre=tk.Entry(frame_formulario, width=30)
        self.entry_nombre.grid(row=0,column=1,padx=5,pady=5)

        tk.Label(frame_formulario,text="Carrera").grid(row=0,column=2,padx=5,pady=5)
        self.entry_carrera=tk.Entry(frame_formulario, width=30)
        self.entry_carrera.grid(row=0,column=3,padx=5,pady=5)
        
        tk.Label(frame_formulario,text="Cuatrimestre").grid(row=1,column=0,padx=5,pady=5)
        self.entry_cuatrimestre=tk.Entry(frame_formulario, width=30)
        self.entry_cuatrimestre.grid(row=1,column=1,padx=5,pady=5)
        
        tk.Label(frame_formulario,text="Correo").grid(row=1,column=2,padx=5,pady=5)
        self.entry_correo=tk.Entry(frame_formulario, width=30)
        self.entry_correo.grid(row=1,column=3,padx=5,pady=5)
        
        tk.Label(frame_formulario,text="Edad").grid(row=2,column=0,padx=5,pady=5)
        self.entry_edad=tk.Entry(frame_formulario, width=30)
        self.entry_edad.grid(row=2,column=1,padx=5,pady=5)
        
        frame_botones=tk.Frame(self.ventana)
        frame_botones.pack(pady=10)
        
        tk.Button(frame_botones,text="Guardar",width=15,command=self.guardar).grid(row=0,column=0,padx=5)
        tk.Button(frame_botones,text="Actualizar",width=15,command=self.actualizar).grid(row=0,column=1,padx=5)
        tk.Button(frame_botones,text="Eliminar",width=15,command=self.eliminar).grid(row=0,column=2,padx=5)
        tk.Button(frame_botones,text="Limpiar",width=15,command=self.limpiar).grid(row=0,column=3,padx=5)        
        
        self.tabla=ttk.Treeview(
            self.ventana,
            columns=("ID","Nombre","Carrera","Cuatrimestre","Correo","Edad"),
            show="headings"
        )
        
        self.tabla.heading("ID",text="ID")
        self.tabla.heading("Nombre",text="Nombre")
        self.tabla.heading("Carrera",text="Carrera")
        self.tabla.heading("Cuatrimestre",text="Cuatrimestre")
        self.tabla.heading("Correo",text="Correo")
        self.tabla.heading("Edad",text="Edad")
        
        self.tabla.column("ID",width=220)
        self.tabla.column("Nombre",width=150)
        self.tabla.column("Carrera",width=100)
        self.tabla.column("Cuatrimestre",width=100)
        self.tabla.column("Correo",width=220)
        self.tabla.column("Edad",width=80)
        
        self.tabla.pack(fill="both",expand=True, padx=20,pady=10)
        
        self.tabla.bind("<<TreeviewSelect>>",self.seleccionar)
        
    def guardar(self):
        if not self.validar_campos():
            messagebox.showerror("Error","Por favor, complete todos los campos.")
            return
        
        alumno=Alumno(
            self.entry_nombre.get(),
            self.entry_carrera.get(),
            int(self.entry_cuatrimestre.get()),
            self.entry_correo.get(),
            int(self.entry_edad.get())
        )
        self.dao.insertar(alumno) #Insertamos el alumno en la base de datos utilizando el metodo insertar del DAO
        messagebox.showinfo("Exito","Alumno guardado correctamente") #Mostramos un mensaje de exito
        self.limpiar() #Limpiamos los campos del formulario
        self.mostrar_alumnos() #Mostramos los alumnos actualizados en la tabla
        
    def mostrar_alumnos(self):
        for fila in self.tabla.get_children(): #Eliminamos todas las filas de la tabla para evitar duplicados
            self.tabla.delete(fila)
        alumnos = self.dao.consultar() #Consultamos todos los alumnos de la base de datos utilizando el metodo consultar
        
        for alumno in alumnos:
            self.tabla.insert(
                "",#Desde el inicio
                "end", #Hata el final 
                values=( #Muestrame todos estos datos
                    str(alumno["_id"]),
                    alumno.get("nombre",""),
                    alumno.get("carrera",""),
                    alumno.get("cuatrimestre",""),
                    alumno.get("correo",""),
                    alumno.get("edad","")
                )
            )
    def seleccionar(self,evento):
        fila=self.tabla.focus() #Tomar la fila que el usuario selecciono
        if fila:
            datos=self.tabla.item(fila,"values") 
                
            self.id_seleccionado=datos[0]
            
            self.entry_nombre.delete(0,tk.END)
            self.entry_nombre.insert(0,tk.datos[1])
            
            self.entry_carrera.delete(0,tk.END)
            self.entry_carrera.insert(0,tk.datos[2])
            
            self.entry_cuatrimestre.delete(0,tk.END)
            self.entry_cuatrimestre.insert(0,tk.datos[3])
            
            self.entry_correo.delete(0,tk.END)
            self.entry_correo.insert(0,tk.datos[4])
            
            self.entry_edad.delete(0,tk.END)
            self.entry_edad.insert(0,tk.datos[1])
                
    def actualizar(self):
         if self.id_seleccionado is None:
             messagebox.showwarning("Advertencia","Selecciona un alumno.")
             return
         if not self.validar_campos():
             return 
         alumno=Alumno(
            self.entry_nombre.get(),
            self.entry_carrera.get(),
            int(self.entry_cuatrimestre.get()),
            self.entry_correo.get(),
            int(self.entry_edad.get())
         )
         self.dao.actualizar(self.id_seleccionado,alumno)
         messagebox.showinfo("Éxito", "Alumno actualizado correctamente")
         self.limpiar()
         self.mostrar_alumnos()
         
    def eliminar(self):
        if self.id_seleccionado is None:
             messagebox.showwarning("Advertencia","Selecciona un alumno.")
             return
        respuesta=messagebox.askyesno("Confirmar","¿Desea eliminar este alumno?")
        if respuesta:
            self.dao.eliminar(self.id_seleccionado)
            messagebox.showinfo("Éxito", "Alumno eliminado correctamente")
            self.limpiar()
            self.mostrar_alumnos()
    
    def limpiar(self):
        self.entry_nombre.delete(0,tk.END)
        self.entry_carrera.delete(0,tk.END)
        self.entry_cuatrimestre.delete(0,tk.END)
        self.entry_correo.delete(0,tk.END)
        self.entry_edad.delete(0,tk.END)
        self.id_seleccionado=None
        
    def validar_campos(self):
        if(
            self.entry_nombre.get() == "" or
            self.entry_carrera.get() == "" or
            self.entry_cuatrimestre.get() == "" or
            self.entry_correo.get() == "" or
            self.entry_edad.get() == ""
        ):
            
            messagebox.showwarning("Campos vacíos","Todos los campos son obligatorios")
            return False
        
        if not self.entry_cuatrimestre.get().isdigit():
            messagebox.showwarning("Error","El cuatrimestre debe de ser numérico")
            return False
        if not self.entry_edad.get().isdigit():
            messagebox.showwarning("Error","La edad debe de ser numérico")
            return False
        return True
         