import tkinter as tk
from PIL import Image, ImageTk

# Crear ventana
ventana = tk.Tk()
ventana.title("Mensaje de Agradecimiento")
ventana.geometry("600x400")
ventana.configure(bg="#f5f5f5")  # fondo claro elegante

# Cargar logo (asegúrate de tener el archivo "logo.png" en la misma carpeta)
logo_img = Image.open("logo.png")
logo_img = logo_img.resize((200, 80))  # ajustar tamaño del logo
logo = ImageTk.PhotoImage(logo_img)

# Mostrar logo
logo_label = tk.Label(ventana, image=logo, bg="#f5f5f5")
logo_label.pack(pady=20)

# Texto principal
texto = tk.Label(
    ventana,
    text="💜 Gracias por la oportunidad 💜\nFeliz tarde ✨",
    font=("Helvetica", 16, "bold"),
    fg="#5c32a8",  # morado corporativo
    bg="#f5f5f5",
    justify="center"
)
texto.pack(pady=30)

# Animación suave: parpadeo elegante del texto
def animacion():
    actual = texto.cget("fg")
    nuevo = "#5c32a8" if actual == "#a05cf7" else "#a05cf7"
    texto.config(fg=nuevo)
    ventana.after(600, animacion)

animacion()

# Ejecutar
ventana.mainloop()



