#Conectar con MongoDB
from pymongo import MongoClient
class Conexion: 
    def __init__(self):
        self.url="mongodb+srv://2017313091_db_user:3RohICxPjxJNMCjB@cluster0.m7fh1ji.mongodb.net/?appName=Cluster0"
        self.cliente=MongoClient(self.url)
        self.bd=self.cliente["Escuela"]
        self.coleccion=self.bd["alumnos"]
        
    def obtener_coleccion(self):
        return self.coleccion
    
    