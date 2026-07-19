import mysql.connector

def conectar1():
    conexion = mysql.connector.connect( 
       host="localhost", 
       user="root",
       password="atem.123", 
       database="vitalcare_db"  
    )

    return conexion 