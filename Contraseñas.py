import customtkinter as ctk
import string
import math

# Configuración del sistema con el modo oscuro real
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")  # Tema base


class AnalizadorContrasenas(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("👑 Gold Security Analyzer")
        self.geometry("480x620")
        
        # Fondo negro puro para toda la ventana
        self.configure(fg_color="#000000")

        # Título Principal
        ctk.CTkLabel(
            self, 
            text="Analizador de Seguridad",
            text_color="#D4AF37",  # Título en dorado premium
            font=ctk.CTkFont(size=26, weight="bold")
        ).pack(pady=25)

        # Campo de entrada estilizado
        self.entrada = ctk.CTkEntry(
            self, 
            placeholder_text="Escribe tu contraseña aquí...",
            width=340, 
            height=45, 
            show="•",
            fg_color="#121212",
            text_color="#FFFFFF",
            border_color="#333333",
            placeholder_text_color="#666666",
            font=ctk.CTkFont(size=14)
        )
        self.entrada.pack(pady=10)
        self.entrada.bind("<KeyRelease>", self.analizar)

        # Checkbox estilizado en dorado
        self.mostrar = ctk.CTkCheckBox(
            self, 
            text="Mostrar contraseña",
            command=self.toggle_mostrar,
            text_color="#FFFFFF",
            fg_color="#D4AF37",
            hover_color="#AA8C2C"
        )
        self.mostrar.pack(pady=10)

        # Barra de progreso
        self.barra = ctk.CTkProgressBar(self, width=340, fg_color="#1A1A1A")
        self.barra.pack(pady=20)
        self.barra.set(0)

        # Labels de respuesta dinámicos
        self.nivel = ctk.CTkLabel(
            self, 
            text="Esperando que escribas algo... 👀",
            text_color="#888888",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        self.nivel.pack(pady=5)

        # ¡AQUÍ ESTÁ LA CORRECCIÓN! (family="Courier" en lugar de font="Courier")
        self.tiempo = ctk.CTkLabel(
            self, 
            text="", 
            text_color="#E0E0E0", 
            font=ctk.CTkFont(family="Courier", size=14) 
        )
        self.tiempo.pack(pady=5)

        # Caja de tips con fondo sutil
        self.frame_tips = ctk.CTkFrame(self, fg_color="#0A0A0A", width=340, height=120, corner_radius=10)
        self.frame_tips.pack(pady=20, fill="x", padx=40)
        self.frame_tips.pack_propagate(False)

        self.tips = ctk.CTkLabel(
            self.frame_tips, 
            text="Introduce caracteres para evaluar los riesgos.", 
            justify="left",
            text_color="#A0A0A0",
            font=ctk.CTkFont(size=13)
        )
        self.tips.pack(pady=15, padx=15)

    def toggle_mostrar(self):
        self.entrada.configure(show="" if self.mostrar.get() else "•")

    def calcular_entropia(self, clave):
        alfabeto = 0
        if any(c in string.ascii_lowercase for c in clave): alfabeto += 26
        if any(c in string.ascii_uppercase for c in clave): alfabeto += 26
        if any(c in string.digits for c in clave):          alfabeto += 10
        if any(c in string.punctuation for c in clave):     alfabeto += 32
        if alfabeto == 0:
            return 0
        return len(clave) * math.log2(alfabeto)

    def formatear_tiempo(self, segundos):
        if segundos < 0.001:
            return "lo que tardas en parpadear ⚡"
        if segundos < 1:
            return "literalmente un suspiro 🕒"
        
        unidades = [("siglos", 3_153_600_000), ("años", 31_536_000),
                    ("días", 86_400), ("horas", 3_600),
                    ("minutos", 60), ("segundos", 1)]
        
        for nombre, valor in unidades:
            if segundos >= valor:
                cantidad = segundos / valor
                if cantidad > 1_000_000:
                    return f"{cantidad:.1e} {nombre} (Básicamente el fin del universo 🌌)"
                return f"{cantidad:,.1f} {nombre}"
        return "un par de instantes"

    def analizar(self, evento=None):
        clave = self.entrada.get()
        if not clave:
            self.barra.set(0)
            self.nivel.configure(text="Esperando que escribas algo... 👀", text_color="#888888")
            self.tiempo.configure(text="")
            self.tips.configure(text="Introduce caracteres para evaluar los riesgos.")
            return

        entropia = self.calcular_entropia(clave)
        segundos = (2 ** entropia) / 15_000_000_000

        if entropia < 28:
            nivel, color, valor = "Nivel: El FBI se está riendo 💀", "#ff2d78", 0.15
        elif entropia < 40:
            nivel, color, valor = "Nivel: Tu ex te la adivina al tercer intento ⚠️", "#ff8c42", 0.35
        elif entropia < 65:
            nivel, color, valor = "Nivel: Chafa, pero no te ariesgues... 👍", "#fbbf24", 0.60
        elif entropia < 95:
            nivel, color, valor = "Nivel: Modo Tryhard Activado 💪", "#4ade80", 0.85
        else:
            nivel, color, valor = "Nivel: ¡DIOS DEL CIFRADO! 👑🛡️", "#D4AF37", 1.0

        self.barra.set(valor)
        self.barra.configure(progress_color=color)
        self.nivel.configure(text=nivel, text_color=color)
        self.tiempo.configure(text=f"Crackearla tomaría:\n{self.formatear_tiempo(segundos)}")

        consejos = []
        if len(clave) < 12:
            consejos.append("• Dale más longitud, que parece un tweet corto.")
        if not any(c in string.ascii_uppercase for c in clave):
            consejos.append("• Ponle alguna MAYÚSCULA, no seas flojo.")
        if not any(c in string.digits for c in clave):
            consejos.append("• Agrégale números (que no sean tu fecha de nacimiento).")
        if not any(c in string.punctuation for c in clave):
            consejos.append("• Métele símbolos (! @ # $), haz sufrir a los bots.")
            
        self.tips.configure(text="\n".join(consejos) or "¡Contraseña épica! Almacenada con éxito. 😎")


if __name__ == "__main__":
    AnalizadorContrasenas().mainloop()