import tkinter as tk
from interfaz import CRUDAlumnos

if __name__ =="__main__":
    ventana=tk.Tk()
    app=CRUDAlumnos(ventana)
    ventana.mainloop()