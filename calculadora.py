import tkinter as tk
from tkinter import messagebox
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Variable simbólica
x = sp.symbols('x')

def calcular(tipo):
    try:
        funcion_input = entry_funcion.get()
        funcion = sp.sympify(funcion_input)

        if tipo == "derivada":
            resultado = sp.diff(funcion, x)
            label_resultado.config(text=f"Derivada: {resultado}")
            graficar(funcion, resultado)

        elif tipo == "integral":
            resultado = sp.integrate(funcion, x)
            label_resultado.config(text=f"Integral: {resultado}")
            graficar(funcion)

    except Exception as e:
        messagebox.showerror("Error", "Función inválida 😢")

def graficar(funcion, derivada=None):
    f = sp.lambdify(x, funcion, "numpy")
    x_vals = np.linspace(-10, 10, 400)
    y_vals = f(x_vals)

    plt.figure()
    plt.plot(x_vals, y_vals)
    
    if derivada:
        d = sp.lambdify(x, derivada, "numpy")
        plt.plot(x_vals, d(x_vals))
        plt.legend(["Función", "Derivada"])
    else:
        plt.legend(["Función"])
    
    plt.title("Gráfica")
    plt.grid()
    plt.show()

# Ventana principal
ventana = tk.Tk()
ventana.title("Calculadora Stem Girly 💖")
ventana.geometry("400x300")
ventana.configure(bg="#ffc0cb")

# Título
label_titulo = tk.Label(ventana, text="Calculadora de Derivadas e Integrales", 
                        bg="#ffc0cb", fg="#800040", font=("Helvetica", 12, "bold"))
label_titulo.pack(pady=10)

# Entrada
entry_funcion = tk.Entry(ventana, width=30)
entry_funcion.pack(pady=5)
entry_funcion.insert(0, "x**2")

# Botones
btn_derivada = tk.Button(ventana, text="Derivar 💕", bg="#ff69b4",
                         command=lambda: calcular("derivada"))
btn_derivada.pack(pady=5)

btn_integral = tk.Button(ventana, text="Integrar 🌷", bg="#ff69b4",
                         command=lambda: calcular("integral"))
btn_integral.pack(pady=5)

# Resultado
label_resultado = tk.Label(ventana, text="", bg="#ffc0cb",
                           fg="#4b004b", font=("Helvetica", 10))
label_resultado.pack(pady=10)

ventana.mainloop()
