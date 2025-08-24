# main.py
import sys
from pathlib import Path

# --- Make project folder importable ---
BASE = Path(__file__).resolve().parent
sys.path.append(str(BASE))

# --- Import modules ---
from speak import speak
from listen import listen_command
from Gemini_powered import perform_action
from commands import normalize, make_prompt, is_exit

EXIT_WORDS = ("exit", "quit", "stop", "bye")

def main():
    speak("Hello, I am your AI assistant. How can I help you?")
    while True:
        query = listen_command()
        if not query:
            continue
        qlow = query.lower()
        if any(w in qlow for w in EXIT_WORDS):
            speak("Goodbye!")
            break

        reply = perform_action(query)
        print("AI:", reply)
        if reply:
            speak(reply)
        else:
            speak("I didn't get a response.")

if __name__ == "__main__":
    main()
