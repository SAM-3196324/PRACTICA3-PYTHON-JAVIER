import customtkinter as ctk
import random

# Configuración de apariencia moderna
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green")


class JuegoSnake(ctk.CTk):
    ANCHO, ALTO, CELDA, VELOCIDAD = 600, 400, 20, 110

    def __init__(self):
        super().__init__()
        self.title("🐍 Cyber Snake Premium")
        self.geometry("660x520")
        self.resizable(False, False)
        
        # Fondo negro absoluto para un contraste brutal
        self.configure(fg_color="#000000")

        self.puntaje = 0
        self.direccion = "Right"

        # Marcador Estilizado (Estilo retro-futurista)
        self.marcador = ctk.CTkLabel(
            self, 
            text="SCORE • 000",
            font=ctk.CTkFont(family="Courier", size=26, weight="bold"),
            text_color="#00FF66"  # Verde neón de alta visibilidad
        )
        self.marcador.pack(pady=15)

        # Lienzo del juego con un sutil borde oscuro
        self.lienzo = ctk.CTkCanvas(
            self, 
            width=self.ANCHO, 
            height=self.ALTO,
            bg="#050505",  # Negro profundo para el área de juego
            highlightthickness=1,
            highlightbackground="#1A1A1A"
        )
        self.lienzo.pack(pady=5)

        self.serpiente = [(100, 100), (80, 100), (60, 100)]
        self.comida = self.nueva_comida()

        # Mapeo de controles directo a la ventana principal
        for tecla in ("Left", "Right", "Up", "Down"):
            self.bind(f"<{tecla}>", lambda e, t=tecla: self.girar(t))

        self.actualizar()

    def nueva_comida(self):
        x = random.randint(0, (self.ANCHO - self.CELDA) // self.CELDA) * self.CELDA
        y = random.randint(0, (self.ALTO - self.CELDA) // self.CELDA) * self.CELDA
        return (x, y)

    def girar(self, nueva):
        opuestos = {"Left": "Right", "Right": "Left", "Up": "Down", "Down": "Up"}
        if nueva != opuestos[self.direccion]:
            self.direccion = nueva

    def mover(self):
        x, y = self.serpiente[0]
        if   self.direccion == "Right": x += self.CELDA
        elif self.direccion == "Left":  x -= self.CELDA
        elif self.direccion == "Up":    y -= self.CELDA
        elif self.direccion == "Down":  y += self.CELDA

        cabeza = (x, y)
        self.serpiente.insert(0, cabeza)

        if cabeza == self.comida:
            self.puntaje += 10
            # Formateo visual limpio para el score
            self.marcador.configure(text=f"SCORE • {self.puntaje:03d}")
            self.comida = self.nueva_comida()
        else:
            self.serpiente.pop()

    def hay_choque(self):
        x, y = self.serpiente[0]
        fuera = x < 0 or x >= self.ANCHO or y < 0 or y >= self.ALTO
        se_muerte = self.serpiente[0] in self.serpiente[1:]
        return fuera or se_muerte

    def dibujar(self):
        self.lienzo.delete("all")
        
        # Comida: Ahora es un orbe de energía carmesí brillante
        cx, cy = self.comida
        self.lienzo.create_oval(
            cx + 2, cy + 2, cx + self.CELDA - 2, cy + self.CELDA - 2,
            fill="#FF2D78", outline=""
        )
        
        # Renderizado de la serpiente
        for i, (x, y) in enumerate(self.serpiente):
            if i == 0:
                # Cabeza de la serpiente: Oro premium para marcar liderazgo
                color = "#D4AF37"
                borde = "#AA8C2C"
            else:
                # Cuerpo: Verde Neón ultra-brillante
                color = "#00FF66"
                borde = "#003311"
                
            self.lienzo.create_rectangle(
                x, y, x + self.CELDA, y + self.CELDA,
                fill=color, outline=borde, width=1
            )

    def game_over(self):
        # Fondo semi-transparente simulado para oscurecer la pantalla
        self.lienzo.create_rectangle(
            0, 0, self.ANCHO, self.ALTO, 
            fill="#000000", stipple="gray50", outline=""
        )
        
        # Textos de fin de partida impactantes
        self.lienzo.create_text(
            self.ANCHO // 2, self.ALTO // 2 - 20,
            text="F EN EL CHAT 💀", 
            fill="#FF2D78",
            font=("Courier", 38, "bold")
        )
        self.lienzo.create_text(
            self.ANCHO // 2, self.ALTO // 2 + 30,
            text=f"Liquidaste tu racha con: {self.puntaje} PTS",
            fill="#FFFFFF", 
            font=("Courier", 16, "bold")
        )

    def actualizar(self):
        if self.hay_choque():
            self.game_over()
            return
        self.mover()
        self.dibujar()
        self.after(self.VELOCIDAD, self.actualizar)


if __name__ == "__main__":
    app = JuegoSnake()
    app.mainloop()