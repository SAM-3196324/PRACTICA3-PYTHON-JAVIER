import customtkinter as ctk
from datetime import datetime
import threading
import requests

# Estética Premium Black & Gold
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class RastreadorCripto(ctk.CTk):
    API = "https://api.coingecko.com/api/v3/simple/price"
    MONEDAS = {"Bitcoin": "bitcoin", "Ethereum": "ethereum",
               "Solana": "solana", "Cardano": "cardano", "Dogecoin": "dogecoin"}

    def __init__(self):
        super().__init__()
        self.title("👑 Rastreador de Criptomonedas")
        self.geometry("450x550")
        self.configure(fg_color="#000000") # Fondo negro absoluto

        # Título
        ctk.CTkLabel(self, text="₿ Precios en Tiempo Real",
                     font=ctk.CTkFont(family="Segoe UI", size=26, weight="bold"),
                     text_color="#D4AF37").pack(pady=30)

        # Selector estilizado
        self.selector = ctk.CTkComboBox(self, values=list(self.MONEDAS),
                                        width=280, height=45,
                                        fg_color="#121212",
                                        border_color="#D4AF37",
                                        dropdown_fg_color="#1A1A1A",
                                        button_color="#D4AF37",
                                        button_hover_color="#AA8C2C",
                                        command=lambda _: self.consultar())
        self.selector.set("Bitcoin")
        self.selector.pack(pady=10)

        # Precio
        self.precio = ctk.CTkLabel(self, text="$ ---",
                                   font=ctk.CTkFont(family="Segoe UI", size=48, weight="bold"),
                                   text_color="#FFFFFF")
        self.precio.pack(pady=30)

        # Cambio
        self.cambio = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=18, weight="bold"))
        self.cambio.pack(pady=5)

        # Hora
        self.hora = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=12),
                                 text_color="gray")
        self.hora.pack(pady=10)

        # Botón Dorado
        ctk.CTkButton(self, text="Actualizar Datos", width=200, height=45,
                      fg_color="#D4AF37", 
                      hover_color="#AA8C2C",
                      text_color="#000000",
                      font=ctk.CTkFont(size=14, weight="bold"),
                      command=self.consultar).pack(pady=30)

        self.consultar()

    def consultar(self):
        self.precio.configure(text="Cargando...", text_color="#D4AF37")
        threading.Thread(target=self._descargar, daemon=True).start()

    def _descargar(self):
        moneda = self.MONEDAS[self.selector.get()]
        parametros = {"ids": moneda, "vs_currencies": "usd",
                      "include_24hr_change": "true"}
        try:
            datos = requests.get(self.API, params=parametros, timeout=10).json()
            precio = datos[moneda]["usd"]
            cambio = datos[moneda]["usd_24h_change"]
            self.after(0, lambda: self._mostrar(precio, cambio))
        except Exception:
            self.after(0, self._error)

    def _mostrar(self, precio, cambio):
        self.precio.configure(text=f"${precio:,.2f}", text_color="#FFFFFF")
        if cambio >= 0:
            self.cambio.configure(text=f"▲ +{cambio:.2f}%", text_color="#4ade80")
        else:
            self.cambio.configure(text=f"▼ {cambio:.2f}%", text_color="#ff2d78")
        self.hora.configure(text=f"Última actualización: {datetime.now():%H:%M:%S}")

    def _error(self):
        self.precio.configure(text="Error", text_color="#ff2d78")
        self.cambio.configure(text="Revisa la conexión", text_color="#ff2d78")


if __name__ == "__main__":
    app = RastreadorCripto()
    app.mainloop()