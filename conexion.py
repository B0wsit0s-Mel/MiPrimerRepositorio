import mysql.connector

def conectar():
    conexion = mysql.connector.connect( 
       host="localhost", 
       user="root",
       password="atem.123", 
       database="escuela"  
    )

    return conexion 