import customtkinter as ctk
from datetime import datetime
import random

# Configuración visual premium
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class ChatBot(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("👑 RobertoCarlos — Asistente Virtual")
        self.geometry("480x620")
        
        # Fondo negro puro para máxima estética
        self.configure(fg_color="#000000")

        # "Cerebro" del bot con su nuevo nombre incorporado
        self.conocimiento = {
            ("hola", "buenas", "hey"): ["¡Hola! ¿En qué te ayudo? 😊",
                                        "¡Qué onda! 👋", "¡Buenas! Aquí estoy."],
            ("como estas", "que tal"): ["¡De maravilla! Listo para ayudarte 🚀",
                                        "Excelente, ¿y vos?"],
            ("nombre",): ["Me llamo RobertoCarlos, tu asistente virtual con estilo 🕶️"],
            ("chiste", "broma"): [
                "¿Por qué los programadores prefieren el modo oscuro? "
                "Porque la luz atrae a los bugs 🐛😂",
                "Hay 10 tipos de personas: las que saben binario y las que no."],
            ("python",): ["Python es ideal para empezar a programar 🐍"],
            ("gracias",): ["¡De nada! 🙌", "¡Para eso estoy! 💪"],
            ("adios", "chao", "bye"): ["¡Hasta luego! 👋", "¡Chao pescao! 🐟"],
        }
        self.por_defecto = ["No entendí eso 🤔 ¿Lo puedes decir de otra forma?",
                            "Pregúntame sobre: hora, fecha, chiste, python..."]

        # Caja de conversación moderna (reemplaza scrolledtext por un CTkTextbox estilizado)
        self.chat = ctk.CTkTextbox(
            self, 
            wrap="word", 
            fg_color="#0A0A0A",  # Gris casi negro para delimitar el área de chat
            text_color="#E8ECF5", 
            font=ctk.CTkFont(family="Segoe UI", size=13),
            border_color="#1A1A1A",
            border_width=1
        )
        self.chat.pack(padx=15, pady=15, fill="both", expand=True)
        self.chat.configure(state="disabled")

        # Contenedor inferior para los controles de entrada
        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.pack(padx=15, pady=(0, 15), fill="x")

        # Campo de entrada de texto oscuro
        self.entrada = ctk.CTkEntry(
            barra, 
            font=ctk.CTkFont(size=14),
            fg_color="#121212", 
            text_color="white", 
            placeholder_text="Escribe un mensaje...",
            placeholder_text_color="#666666",
            border_color="#222222",
            height=42
        )
        self.entrada.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.entrada.bind("<Return>", self.enviar)

        # Botón de envío Dorado Metálico
        self.boton_enviar = ctk.CTkButton(
            barra, 
            text="Enviar ➤", 
            command=self.enviar, 
            fg_color="#D4AF37", 
            hover_color="#AA8C2C",
            text_color="#000000", 
            font=ctk.CTkFont(size=13, weight="bold"),
            width=95,
            height=42
        )
        self.boton_enviar.pack(side="right")

        # Mensaje de bienvenida inicial
        self.responder("¡Hola! Soy RobertoCarlos 🤖 Escribe algo para empezar.")

    def imprimir(self, autor, texto, emoji):
        self.chat.configure(state="normal")
        self.chat.insert("end", f"\n{emoji} {autor}: {texto}\n")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def responder(self, texto):
        self.imprimir("RobertoCarlos", texto, "🤖")

    def pensar(self, mensaje):
        m = mensaje.lower()
        if "hora" in m:
            return f"Son las {datetime.now():%H:%M} ⏰"
        if "fecha" in m:
            return f"Hoy es {datetime.now():%d/%m/%Y} 📅"
        for claves, respuestas in self.conocimiento.items():
            if any(clave in m for clave in claves):
                return random.choice(respuestas)
        return random.choice(self.por_defecto)

    def enviar(self, evento=None):
        mensaje = self.entrada.get().strip()
        if not mensaje:
            return
        self.imprimir("Tú", mensaje, "🧑")
        self.entrada.delete(0, "end")
        respuesta = self.pensar(mensaje)
        self.after(450, lambda: self.responder(respuesta))  # Simulación de respuesta sutil


if __name__ == "__main__":
    app = ChatBot()
    app.mainloop()