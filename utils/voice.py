"""
Voice engine — handles all speech input and output.
"""

import pyttsx3
import speech_recognition as sr

# ---- ENGINE SETUP ----
engine = pyttsx3.init()
voices = engine.getProperty('voices')

# Female voice
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 175)
engine.setProperty('volume', 1.0)


def speak(text: str, display_callback=None):
    """
    Makes JARVIS speak out loud.
    display_callback: optional function to update GUI with text
    """
    print(f"\nJARVIS: {text}")
    
    if display_callback:
        display_callback(f"JARVIS: {text}", "jarvis")

    engine.say(text)
    engine.runAndWait()


def listen(status_callback=None, display_callback=None) -> str | None:
    """
    Listens to microphone and returns text.
    status_callback: optional function to update GUI status
    display_callback: optional function for GUI text output
    """
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            if status_callback:
                status_callback("Listening... 🎤")
            print("\nListening... 🎤")

            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

        if status_callback:
            status_callback("Understanding... 🧠")
        print("Understanding...")

        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()

    except sr.UnknownValueError:
        speak("Sorry bestie, I didn't catch that!", display_callback)
        return None

    except sr.RequestError:
        speak("Internet issue bestie, try again!", display_callback)
        return None

    except sr.WaitTimeoutError:
        if status_callback:
            status_callback("No speech detected ⏳")
        return None

    except Exception as e:
        print(f"Error: {e}")
        speak("Something went wrong bestie!", display_callback)
        return None 