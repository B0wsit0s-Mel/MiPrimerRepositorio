#DAO Data Access Object
#Objeto de accesp de datos
#Es el patrón de diseño que se utiliza para separar el acceso a la base de datos de la lógica del programa
#Es la clase que se encarga de realizar las operaciones CRUD (Create, Read, Upadte, Delete) sobre la base de datos

#importamos la clase ObjectId para poder trabajar con los identificadores de MongoDB
from bson.objectid import ObjectId
#Siempre hay que saber quien esta conectado 
#Importamos la clase Conexion para poder conectarnos a la base de datos
from conexionMongoDB import Conexion
class AlumnosDAO:
    def __init__(self):
        #Crear un objeto de la clase Conexion para poder conectarnos a la base de datos
        conexion= Conexion()
        
        #Obtener la colección de MongoDB donde se almacenana los alumnos
        self.coleccion=conexion.obtener_coleccion()
        
    #Método para insertar un alumno de la base de datos
    def insertar(self,alumno):
        #Convertir el objeto Alumno en un diccionario para insertar el documento MongoDB
        #Documento son los archivos de la coleccion 
        self.coleccion.insert_one(alumno.convertir_diccionario())
        #Los datos se parecen a los diccionarios de Python, es por esa razon 
        #Que se guarda de esa manera, pues es asi como lo entiende 
    
    #Metodo para consultar todos los alumnos de la base de datos
    def consultar(self):
        #Devuelve un cursos con todos los documentos de la coleccion de alumnos
        return self.coleccion.find()
    
    #Metodo para actualizar la informacion de un alumno de la base de datos
    def actualizar(self, id_alumno,alumno):
        #Actualizar el documetno cuyo id coincide con el recibido
        self.coleccion.update_one(
            #Documento utilizando el ObjectId correspondiente
            {"_id":ObjectId(id_alumno)},
            #Remplaza unicamente los campos enviados en el diccionario 
            {"$set": alumno.convertur_diccionario()}
        )
        
        #Metodo para eliminar un alumno de la base de datos
        def eliminar(self,id_alumno): 
            #Elimina el documento cuyo id coincida con el recibido
            self.coleccion.delete_one({"_id": ObjectId(id_alumno)})
            
            
#Este el procedimiento para realizar el CRUD con la Base de datos Mongo
#Sin embargo, aun no se encuentra las partes de las validaciones
        