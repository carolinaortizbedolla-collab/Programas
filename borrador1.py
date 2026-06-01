import tkinter as tk

class PadresPrimerizos:
    def _init_(self, nombre):
        self.nombre = nombre

class AdultosMayores:
    def _init_(self, nombre):
        self.nombre = nombre

def ventana_padres():
    ven_sec = tk.Toplevel()
    ven_sec.title("Padres Primerizos")
    ven_sec.geometry("400x300")

    texto1 = tk.Label(ven_sec, text="Esquema de vacunación")
    texto1.pack()

    texto2 = tk.Label(ven_sec, text="0 meses: BCG y Hepatitis B")
    texto2.pack()

    texto3 = tk.Label(ven_sec, text="2 meses: Hexavalente")
    texto3.pack()

def ventana_adultos():
    ven_sec = tk.Toplevel()
    ven_sec.title("Adultos Mayores")
    ven_sec.geometry("400x300")

    texto = tk.Label(ven_sec, text="Orientación médica")
    texto1.pack()

    texto2 = tk.Label(ven_sec, text="Tomar suficiente agua")
    texto2.pack()

    texto3 = tk.Label(ven_sec, text="Realizar actividad física")
    texto3.pack()

ven_prin = tk.Tk()
ven_prin.title("SaludMx")
ven_prin.geometry("500x400")

titulo = tk.Label(ven_prin, text="Bienvenido a SaludMx")
titulo.pack()

mensaje = tk.Label(ven_prin, text="Seleccione una opción")
mensaje.pack()

boton1 = tk.Button(
    ven_prin,
    text="Padres Primerizos",
    command=ventana_padres
)
boton1.pack()

boton2 = tk.Button(
    ven_prin,
    text="Adultos Mayores",
    command=ventana_adultos
)
boton2.pack()

ven_prin.mainloop()
