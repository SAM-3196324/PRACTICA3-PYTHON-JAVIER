import customtkinter as ctk

# 1. Configuración del sistema (Usamos "Dark" porque "black" no es un comando válido)
ctk.set_appearance_mode("Dark") 
ctk.set_default_color_theme("blue") 

ventana = ctk.CTk()
ventana.title("App Moderna")
ventana.geometry("400x300")

# 2. Forzamos el fondo de la ventana a negro puro
ventana.configure(fg_color="#000000")

# Etiqueta con texto blanco para que resalte perfectamente
etiqueta = ctk.CTkLabel(
    ventana,
    text="¡Diseño moderno! ✨",
    text_color="#FFFFFF",
    font=ctk.CTkFont(size=22, weight="bold")
)
etiqueta.pack(pady=50)

# 3. Botón dorado de alta fidelidad (Hex: #D4AF37)
boton = ctk.CTkButton(
    ventana, 
    text="Botón con estilo",
    fg_color="#D4AF37",       # Color dorado principal
    hover_color="#AA8C2C",    # Dorado más oscuro cuando pasas el cursor
    text_color="#000000",     # Texto negro para un contraste limpio y moderno
    font=ctk.CTkFont(size=14, weight="bold"),
    corner_radius=8,          # Bordes ligeramente suavizados
    command=lambda: etiqueta.configure(text="¡Increíble! 🔥")
)
boton.pack()

ventana.mainloop()