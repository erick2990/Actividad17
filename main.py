import tkinter as tk

ventana = tk.Tk()
ventana.title("Calculadora gráfica")
ventana.geometry("400x350")

numero1 = tk.Entry(ventana)
numero1.pack(padx=5)
numero2 = tk.Entry(ventana)
numero2.pack(padx=5)


def sumar():
    res = int(numero1.get()) + int(numero2.get())
    etiqueta_resultado.config(text=f'Resultado Suma: {res}')

def restar():
    res = int(numero1.get()) - int(numero2.get())
    etiqueta_resultado.config(text=f'Resultado Resta: {res}')
def multiplicacion():
    res = int(numero1.get()) * int(numero2.get())
    etiqueta_resultado.config(text=f'Resultado multiplicación: {res}')
def division():
    if int(numero2.get()) >0:
        res = int(numero1.get()) / int(numero2.get())
        etiqueta_resultado.config(text=f'Resultado división: {res}')
    else:
        etiqueta_resultado.config(text=f'No se puede realizar la división')


etiqueta = tk.Label(ventana, text="Selecciona una opción:")
etiqueta.pack(pady=5)

boton_suma = tk.Button(ventana, text="SUMAR", command=sumar)
boton_suma.pack(pady=5)

boton_resta = tk.Button(ventana, text="RESTA")
boton_resta.pack(pady=5)

boton_multiplicacion = tk.Button(ventana, text="Multiplicar", command=ventana.quit)
boton_multiplicacion.pack(pady=5)

boton_division = tk.Button(ventana, text="Dividir")
boton_division.pack(pady=5)

boton_salir = tk.Button(ventana, text="Salir", command=ventana.quit)
boton_salir.pack(pady=5)

etiqueta_resultado = tk.Label(ventana, text=f"Resultado")
etiqueta_resultado.pack(pady=5)

ventana.mainloop()