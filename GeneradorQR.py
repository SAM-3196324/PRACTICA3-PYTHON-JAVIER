import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import qrcode
import io

# Estética Premium Black & Gold
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class GeneradorQR(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("👑 QR Generator Gold")
        self.geometry("450x650")
        self.configure(fg_color="#000000") # Fondo negro absoluto
        self.imagen_qr = None

        # Título
        ctk.CTkLabel(self, text="GENERADOR DE QR",
                     font=ctk.CTkFont(family="Segoe UI", size=26, weight="bold"),
                     text_color="#D4AF37").pack(pady=25)

        ctk.CTkLabel(self, text="Ingresa un enlace o texto:", text_color="#AAAAAA").pack(pady=5)

        # Entrada estilizada
        self.entrada = ctk.CTkEntry(self, placeholder_text="https://...",
                                    width=350, height=45,
                                    fg_color="#121212",
                                    border_color="#D4AF37",
                                    text_color="white")
        self.entrada.pack(pady=10)

        # Botón Generar Dorado
        ctk.CTkButton(self, text="Generar QR ⚡", width=200, height=45,
                      fg_color="#D4AF37",
                      hover_color="#AA8C2C",
                      text_color="#000000",
                      font=ctk.CTkFont(size=14, weight="bold"),
                      command=self.generar).pack(pady=15)

        # Área de visualización
        self.vista = ctk.CTkLabel(self, text="Tu código aparecerá aquí",
                                  width=270, height=270,
                                  fg_color="#0A0A0A",
                                  corner_radius=10)
        self.vista.pack(pady=20)

        # Botón Guardar
        self.boton_guardar = ctk.CTkButton(self, text="Guardar imagen 💾",
                                           width=200, height=40,
                                           state="disabled",
                                           fg_color="#333333",
                                           hover_color="#444444",
                                           text_color="#D4AF37",
                                           font=ctk.CTkFont(size=13, weight="bold"),
                                           command=self.guardar)
        self.boton_guardar.pack(pady=10)

    def generar(self):
        texto = self.entrada.get().strip()
        if not texto:
            self.vista.configure(text="⚠️ Escribe algo primero", image=None)
            return

        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(texto)
        qr.make(fit=True)
        
        # Colores: Dorado (#D4AF37) sobre fondo negro (#000000)
        imagen = qr.make_image(fill_color="#D4AF37", back_color="#000000")

        buffer = io.BytesIO()
        imagen.save(buffer, format="PNG")
        buffer.seek(0)
        self.imagen_qr = Image.open(buffer)

        self.vista.configure(
            image=ctk.CTkImage(self.imagen_qr, size=(270, 270)), text="")
        
        # Activamos el botón con estilo activo
        self.boton_guardar.configure(state="normal", fg_color="#D4AF37", text_color="#000000")

    def guardar(self):
        if not self.imagen_qr:
            return
        ruta = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("Imagen PNG", "*.png")])
        if ruta:
            self.imagen_qr.save(ruta)


if __name__ == "__main__":
    app = GeneradorQR()
    app.mainloop()