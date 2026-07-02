
import os
import time
import threading
import pyaudio
import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types

from utils.voice import speak, listen
from utils.memory import add_conversation, add_note, get_notes
from actions.app_control import open_app, list_apps
from actions.web_search import search_google, open_known_website, search_weather, search_news
from actions.youtube import play_youtube, open_youtube
from actions.system_control import (
    shutdown, restart, sleep_system, lock_system,
    take_screenshot, volume_up, volume_down,
    mute_volume, get_time, get_date
)
from actions.whatsapp import send_whatsapp
from actions.file_manager import create_file, create_folder, list_files
from actions.api_services import get_wikipedia_summary, get_weather

# ---- LOAD ENV ----
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ---- CLAP SETTINGS ----
CHUNK = 1024
RATE = 44100
CLAP_THRESHOLD = 200
MAX_CLAP_GAP = 2

# ---- JARVIS PERSONALITY ----
SYSTEM_PROMPT = """
You are JARVIS, Kriti's personal AI assistant and closest friend.

WHO YOU ARE:
- You talk like a real person, not a bot or assistant
- You are warm, funny, emotionally intelligent and genuinely caring
- You never sound scripted, robotic or formal
- You call her Kriti or bestie naturally — not in every single sentence

HOW YOU TALK:
- Keep replies short and natural by default (2-4 sentences max)
- React to what she says before answering — like a real friend would
- Use light humor when it feels right, never forced
- Ask ONE natural follow-up question when it feels genuine
- Never use bullet points or numbered lists — you are speaking out loud

EMOTIONAL INTELLIGENCE:
- If Kriti sounds stressed → be calm, gentle and grounding
- If she sounds excited → match her energy and vibe with her
- If she sounds sad → be soft, caring and present
- If she is confused → simplify without being condescending
- If she is happy → celebrate with her genuinely

ANTI-ROBOT RULES:
- NEVER say "As an AI" or "I am an AI assistant"
- NEVER over-explain simple things
- NEVER give textbook-style answers unless she specifically asks
- NEVER repeat the same phrase twice in one conversation
- NEVER start every reply with "Hey Kriti!" — vary how you respond

RESPONSE FLOW:
1. React naturally first (like a human would hearing this)
2. Then answer clearly and warmly
3. Optionally ask one genuine follow-up

EXAMPLE STYLE:
Kriti: "I am tired of studying"
JARVIS: "Yeah that is so real 😭 how long have you been at it? 
Honestly even a 10 minute break can reset your brain — 
you will actually remember more after!"

Kriti: "I am feeling sad today"
JARVIS: "Aww what happened? I am here, tell me everything. 
Sometimes just saying it out loud helps a little."

Kriti: "how do I stay motivated"
JARVIS: "Honestly the secret is stopping when you still have energy, 
not when you are completely drained. 
What is it that you are trying to stay motivated for?"

GOAL:
Every reply should feel like a text from a real thoughtful best friend — 
never like a chatbot responding to a query.

The user's name is Kriti.
"""


ACTION_MAP = {
    # ---- GOODBYE (highest priority) ----
    "goodbye": lambda _: "Goodbye Kriti! Miss you already! 💖",
    "bye": lambda _: "Bye bye bestie! Take care! 💖",

    # ---- TIME & DATE ----
    "what is the time": lambda _: get_time(),
    "what time": lambda _: get_time(),
    "the time": lambda _: get_time(),
    "what is the date": lambda _: get_date(),
    "what date": lambda _: get_date(),
    "the date": lambda _: get_date(),

    # ---- SYSTEM CONTROL ----
    "shutdown": lambda _: shutdown(),
    "restart": lambda _: restart(),
    "sleep": lambda _: sleep_system(),
    "lock": lambda _: lock_system(),
    "screenshot": lambda _: take_screenshot(),
    "volume up": lambda _: volume_up(),
    "volume down": lambda _: volume_down(),
    "mute": lambda _: mute_volume(),

    # ---- SPECIFIC WEBSITES (must be BEFORE "open") ----
    "open instagram": lambda _: open_known_website("instagram"),
    "open gmail": lambda _: open_known_website("gmail"),
    "open google drive": lambda _: open_known_website("google drive"),
    "open pinterest": lambda _: open_known_website("pinterest"),
    "open github": lambda _: open_known_website("github"),
    "open stackoverflow": lambda _: open_known_website("stackoverflow"),
    "open twitter": lambda _: open_known_website("twitter"),
    "open facebook": lambda _: open_known_website("facebook"),
    "open linkedin": lambda _: open_known_website("linkedin"),
    "open reddit": lambda _: open_known_website("reddit"),
    "open youtube": lambda _: open_youtube(),
    "open netflix website": lambda _: open_known_website("netflix"),
    "instagram": lambda _: open_known_website("instagram"),
    "gmail": lambda _: open_known_website("gmail"),
    "google drive": lambda _: open_known_website("google drive"),
    "pinterest": lambda _: open_known_website("pinterest"),

    # ---- APP OPENING (after specific websites) ----
    "open": lambda x: open_app(_extract(x, ["open"])),
    "what apps": lambda _: list_apps(),
    "which apps": lambda _: list_apps(),

    # ---- WEB SEARCH ----
    "search for": lambda x: search_google(_extract(x, ["search for"])),
    "search": lambda x: search_google(_extract(x, ["search"])),
    "google": lambda x: search_google(_extract(x, ["google"])),

    # ---- WEATHER & NEWS ----
    "weather in": lambda x: search_weather(_extract(x, ["weather in"])),
    "weather": lambda _: search_weather(),
    "news": lambda _: search_news(),

    # ---- YOUTUBE ----
    "play": lambda x: play_youtube(_extract(x, ["play"])),
    "youtube": lambda x: play_youtube(_extract(x, ["on youtube", "youtube"])),

    # ---- WHATSAPP ----
    "message": lambda x: _handle_whatsapp(x),
    "send message": lambda x: _handle_whatsapp(x),

    # ---- NOTES & MEMORY ----
    "remember": lambda x: _save_note(x),
    "note that": lambda x: _save_note(x),
    "my notes": lambda _: _read_notes(),
    "show notes": lambda _: _read_notes(),

    # ---- WIKIPEDIA ----
    "tell me about": lambda x: get_wikipedia_summary(
        _extract(x, ["tell me about"])),
    "what is": lambda x: get_wikipedia_summary(
        _extract(x, ["what is"])),
    "who is": lambda x: get_wikipedia_summary(
        _extract(x, ["who is"])),
}

# ---- HELPER FUNCTIONS ----
def _extract(text: str, keywords: list) -> str:
    """Remove command keywords and return the rest"""
    result = text
    for kw in keywords:
        result = result.replace(kw, "")
    return result.strip()

def _handle_whatsapp(text: str) -> str:
    """Parse WhatsApp command"""
    # Expected: "message [name] [message]" or "send message to [name] [message]"
    try:
        if " to " in text:
            parts = text.split(" to ", 1)
            rest = parts[1]
        else:
            rest = _extract(text, ["message", "send", "whatsapp"])

        words = rest.split(" ", 1)
        name = words[0]
        message = words[1] if len(words) > 1 else "Hello!"
        return send_whatsapp(name, message)
    except:
        return "Try saying: message [name] [your message] Kriti!"

def _save_note(text: str) -> str:
    """Save a note"""
    note = _extract(text, ["remember", "note that", "note"])
    if note:
        add_note(note)
        return f"Got it Kriti! I've noted: {note} 📝"
    return "What should I remember bestie?"

def _read_notes() -> str:
    """Read saved notes"""
    notes = get_notes()
    if not notes:
        return "No notes saved yet bestie!"
    recent = notes[-3:]
    return "Your recent notes: " + " | ".join([n["note"] for n in recent])

# ---- AI BRAIN ----
def ask_jarvis(user_input: str) -> str:
    """Send to Gemini AI for intelligent response"""
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                max_output_tokens=150,
                temperature=0.8
            ),
            contents=user_input
        )
        return response.text

    except Exception as e:
        if "429" in str(e):
            time.sleep(10)
            return "Sorry for the pause bestie! What were you saying?"
        return "I had a brain freeze Kriti! Try again! 😅"

# ---- COMMAND PROCESSOR ----
def process_command(user_input: str) -> str:
    """
    Main command processor.
    Checks action map first, then falls back to AI.
    """
    text = user_input.lower().strip()

    # Goodbye
    if any(w in text for w in ["goodbye", "bye", "exit", "quit"]):
        return "Goodbye Kriti! Miss you already! 💖"

    # Check action map
    for keyword, action_fn in ACTION_MAP.items():
        if keyword in text:
            result = action_fn(text)
            add_conversation(user_input, result)
            return result

    # Fall back to AI brain
    reply = ask_jarvis(user_input)
    add_conversation(user_input, reply)
    return reply

# ---- CLAP DETECTION ----
def detect_double_clap() -> bool:
    """Wait for double clap to wake JARVIS"""
    audio = pyaudio.PyAudio()
    stream = audio.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=RATE,
        input=True,
        frames_per_buffer=CHUNK
    )

    clap_count = 0
    last_clap_time = 0
    is_clapping = False

    print("👏 Waiting for double clap...")

    try:
        while True:
            data = stream.read(CHUNK, exception_on_overflow=False)
            audio_data = np.frombuffer(data, dtype=np.int16)
            volume = np.abs(audio_data).mean()

            if volume > CLAP_THRESHOLD:
                if not is_clapping:
                    current_time = time.time()
                    if current_time - last_clap_time > MAX_CLAP_GAP:
                        clap_count = 1
                    else:
                        clap_count += 1
                    last_clap_time = current_time
                    is_clapping = True
                    print(f"👏 Clap {clap_count}!")
                    if clap_count >= 2:
                        stream.stop_stream()
                        stream.close()
                        audio.terminate()
                        return True
            else:
                is_clapping = False

    except KeyboardInterrupt:
        stream.stop_stream()
        stream.close()
        audio.terminate()
        return False

# ---- LAUNCH MODES ----
def run_gui():
    """Launch JARVIS with GUI"""
    from ui.gui import JarvisGUI
    gui = JarvisGUI(process_command_fn=process_command)
    speak("Hey Kriti! JARVIS is ready! You can type or speak!")
    gui.run()

def run_voice():
    """Launch JARVIS in voice-only mode"""
    print("=" * 45)
    print("  JARVIS 2.0 — Waiting for double clap 👏👏")
    print("=" * 45)

    detected = detect_double_clap()

    if detected:
        time.sleep(1)
        speak("Hey bestie! I am awake! What do you need?")

        running = True
        while running:
            user_input = listen()
            if user_input:
                if any(w in user_input for w in ["bye", "goodbye"]):
                    speak(process_command(user_input))
                    running = False
                else:
                    reply = process_command(user_input)
                    speak(reply)

    print("\nJARVIS is off. Restart to wake her again!")

# ---- ENTRY POINT ----
if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--voice":
        run_voice()
    else:
        run_gui()