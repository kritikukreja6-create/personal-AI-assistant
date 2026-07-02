"""
JARVIS GUI — modern chat interface using customtkinter.
"""

import customtkinter as ctk
import threading
from utils.voice import speak, listen
from utils.memory import add_conversation

# ---- THEME ----
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class JarvisGUI:
    def __init__(self, process_command_fn):
        """
        process_command_fn: the main function that handles commands
        """
        self.process = process_command_fn
        self.is_listening = False

        # ---- MAIN WINDOW ----
        self.root = ctk.CTk()
        self.root.title("JARVIS — Your AI Assistant 💖")
        self.root.geometry("700x800")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        """Build all UI components"""

        # ---- HEADER ----
        header = ctk.CTkFrame(self.root, fg_color="#1a1a2e", height=80)
        header.pack(fill="x", padx=0, pady=0)

        ctk.CTkLabel(
            header,
            text="⚡ JARVIS",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#00d4ff"
        ).pack(side="left", padx=20, pady=20)

        self.status_label = ctk.CTkLabel(
            header,
            text="● Ready",
            font=ctk.CTkFont(size=13),
            text_color="#00ff88"
        )
        self.status_label.pack(side="right", padx=20)

        # ---- CHAT DISPLAY ----
        self.chat_frame = ctk.CTkScrollableFrame(
            self.root,
            fg_color="#0d0d1a",
            height=550
        )
        self.chat_frame.pack(fill="both", expand=True,
                             padx=15, pady=10)

        # ---- INPUT AREA ----
        input_frame = ctk.CTkFrame(self.root, fg_color="#1a1a2e")
        input_frame.pack(fill="x", padx=15, pady=(0, 15))

        self.input_box = ctk.CTkEntry(
            input_frame,
            placeholder_text="Type a command or click 🎤 to speak...",
            font=ctk.CTkFont(size=14),
            height=45,
            fg_color="#0d0d1a",
            border_color="#00d4ff"
        )
        self.input_box.pack(side="left", fill="x",
                           expand=True, padx=(10, 5), pady=10)
        self.input_box.bind("<Return>", self._on_send)

        # Send button
        self.send_btn = ctk.CTkButton(
            input_frame,
            text="Send",
            width=70,
            height=45,
            fg_color="#00d4ff",
            text_color="#000000",
            font=ctk.CTkFont(weight="bold"),
            command=self._on_send
        )
        self.send_btn.pack(side="left", padx=5, pady=10)

        # Mic button
        self.mic_btn = ctk.CTkButton(
            input_frame,
            text="🎤",
            width=50,
            height=45,
            fg_color="#7c3aed",
            hover_color="#6d28d9",
            font=ctk.CTkFont(size=18),
            command=self._on_mic
        )
        self.mic_btn.pack(side="left", padx=(0, 10), pady=10)

        # ---- QUICK COMMANDS ----
        quick_frame = ctk.CTkFrame(self.root, fg_color="#1a1a2e")
        quick_frame.pack(fill="x", padx=15, pady=(0, 10))

        quick_commands = [
            "Open Chrome", "Weather today",
            "Play music", "Latest news"
        ]

        for cmd in quick_commands:
            ctk.CTkButton(
                quick_frame,
                text=cmd,
                height=30,
                fg_color="#2d2d44",
                hover_color="#3d3d5c",
                font=ctk.CTkFont(size=11),
                command=lambda c=cmd: self._quick_cmd(c)
            ).pack(side="left", padx=5, pady=8)

        # Welcome message
        self.add_message(
            "Hey Kriti! 💖 I am JARVIS, your personal AI assistant! "
            "Type a command or click the mic to speak!",
            "jarvis"
        )

    def add_message(self, text: str, sender: str):
        """Add a message bubble to chat"""

        is_user = sender == "user"

        # Container for alignment
        container = ctk.CTkFrame(
            self.chat_frame,
            fg_color="transparent"
        )
        container.pack(fill="x", pady=4)

        # Message bubble
        bubble = ctk.CTkLabel(
            container,
            text=text,
            wraplength=450,
            justify="left",
            font=ctk.CTkFont(size=13),
            fg_color="#2d4a2d" if is_user else "#1e2d4a",
            text_color="#ffffff",
            corner_radius=12,
            padx=15,
            pady=10
        )

        if is_user:
            bubble.pack(side="right", padx=10)
        else:
            # JARVIS icon + bubble
            ctk.CTkLabel(
                container,
                text="⚡",
                font=ctk.CTkFont(size=16),
                fg_color="transparent"
            ).pack(side="left", padx=(10, 2))
            bubble.pack(side="left", padx=(2, 10))

        # Auto scroll to bottom
        self.root.after(100, lambda: self.chat_frame._parent_canvas.yview_moveto(1.0))

    def update_status(self, text: str):
        """Update the status indicator"""
        colors = {
            "Ready": "#00ff88",
            "Listening": "#ffaa00",
            "Thinking": "#00d4ff",
            "Speaking": "#ff69b4",
        }
        color = "#ffffff"
        for key, col in colors.items():
            if key.lower() in text.lower():
                color = col
                break
        self.status_label.configure(text=f"● {text}", text_color=color)

    def _on_send(self, event=None):
        """Handle text input"""
        text = self.input_box.get().strip()
        if not text:
            return
        self.input_box.delete(0, "end")
        self.add_message(text, "user")
        threading.Thread(
            target=self._process,
            args=(text,),
            daemon=True
        ).start()

    def _on_mic(self):
        """Handle voice input"""
        if self.is_listening:
            return
        self.is_listening = True
        self.mic_btn.configure(fg_color="#ff0044")
        self.update_status("Listening... 🎤")

        def listen_thread():
            result = listen(status_callback=self.update_status)
            self.mic_btn.configure(fg_color="#7c3aed")
            self.is_listening = False
            if result:
                self.add_message(result, "user")
                self._process(result)
            else:
                self.update_status("Ready")

        threading.Thread(target=listen_thread, daemon=True).start()

    def _quick_cmd(self, cmd: str):
        """Handle quick command buttons"""
        self.add_message(cmd, "user")
        threading.Thread(
            target=self._process,
            args=(cmd.lower(),),
            daemon=True
        ).start()

    def _process(self, text: str):
        """Process command and show reply"""
        self.update_status("Thinking... 🧠")
        reply = self.process(text)
        self.add_message(reply, "jarvis")
        self.update_status("Speaking... 🔊")
        speak(reply)
        self.update_status("Ready")

    def run(self):
        """Start the GUI"""
        self.root.mainloop()