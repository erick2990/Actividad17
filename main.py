import tkinter as tk

ventana = tk.Tk()
ventana.title("Calculadora gráfica")
ventana.geometry("400x500")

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

def limpiar():
    numero1.delete(0, tk.END)
    numero2.delete(0, tk.END)
    etiqueta_resultado.config(text="")


etiqueta = tk.Label(ventana, text="Selecciona una opción:")
etiqueta.pack(pady=5)

boton_suma = tk.Button(ventana, text="SUMAR", command=sumar, font=("Arial", 16, "bold"))
boton_suma.pack()

boton_resta = tk.Button(ventana, text="RESTA", command=restar, font=("Arial", 16, "bold"))
boton_resta.pack(pady=5)

boton_multiplicacion = tk.Button(ventana, text="Multiplicar", command=multiplicacion, font=("Arial", 16, "bold"))
boton_multiplicacion.pack(pady=5)

boton_division = tk.Button(ventana, text="Dividir", command=division, font=("Arial", 16, "bold"))
boton_division.pack(pady=5)

boton_salir = tk.Button(ventana, text="Salir", command=ventana.quit, font=("Arial", 16, "bold"))
boton_salir.pack(pady=5)

boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar, font=("Arial", 16, "bold"))
boton_limpiar.pack(pady=5)

etiqueta_resultado = tk.Label(ventana, text=f"Resultado", font=("Arial", 16, "bold"), bg="#000000", fg="#00ff00" )
etiqueta_resultado.pack(pady=5)

ventana.mainloop()