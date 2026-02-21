"""
Language Detector PRO
Aplicación GUI en Tkinter para detectar idioma utilizando langdetect.
Autor: Damián
"""

import tkinter as tk
from tkinter import messagebox
from langdetect import detect, detect_langs, LangDetectException


# ----------------------------
# LÓGICA DE NEGOCIO
# ----------------------------

def detectar_idioma(texto: str):
    """
    Recibe un texto y devuelve:
    - Código de idioma principal
    - Lista de posibles idiomas con probabilidad
    """
    if not texto.strip():
        raise ValueError("El texto está vacío.")

    try:
        idioma_principal = detect(texto)
        probabilidades = detect_langs(texto)
        return idioma_principal, probabilidades
    except LangDetectException:
        raise ValueError("No se pudo determinar el idioma con el texto proporcionado.")


# ----------------------------
# INTERFAZ GRÁFICA
# ----------------------------

def procesar_deteccion():
    texto_usuario = campo_texto.get("1.0", tk.END)

    try:
        idioma, probabilidades = detectar_idioma(texto_usuario)

        resultado = f"Idioma principal: {idioma.upper()}\n\nProbabilidades:\n"

        for item in probabilidades:
            resultado += f"- {item.lang.upper()} ({round(item.prob * 100, 2)}%)\n"

        etiqueta_resultado.config(text=resultado, fg="#007ACC")

    except ValueError as e:
        messagebox.showwarning("Aviso", str(e))
    except Exception:
        messagebox.showerror("Error", "Ocurrió un error inesperado.")


# ----------------------------
# CONFIGURACIÓN DE VENTANA
# ----------------------------

ventana = tk.Tk()
ventana.title("Language Detector PRO")
ventana.geometry("500x400")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana,
    text="Detector de Idioma",
    font=("Arial", 16, "bold")
)
titulo.pack(pady=10)

instruccion = tk.Label(
    ventana,
    text="Ingrese el texto a analizar:",
    font=("Arial", 10)
)
instruccion.pack()

campo_texto = tk.Text(
    ventana,
    height=6,
    width=55
)
campo_texto.pack(pady=10)

boton = tk.Button(
    ventana,
    text="Detectar Idioma",
    command=procesar_deteccion,
    bg="#007ACC",
    fg="white",
    font=("Arial", 10, "bold")
)
boton.pack(pady=10)

etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 10),
    justify="left"
)
etiqueta_resultado.pack(pady=10)

if __name__ == "__main__":
    ventana.mainloop()