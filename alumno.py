#Se crea la clase Alumno para que sirva de diciconario
#Es la estructura
class Alumno:
    def __init__(self, nombre,carrera, cuatrimestre,correo,edad):
        self.nombre=nombre
        self.carrara=carrera
        self.cuatrimestre=cuatrimestre
        self.correo=correo
        self.edad=edad
    def convertir_diccionario(self):
        return{
            "nombre":self.nombre,
            "carrera":self.carrara,
            "cuatrimestre":self.cuatrimestre,
            "correo": self.correo,
            "edad":self.edad
        }
        