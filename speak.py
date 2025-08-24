import pyttsx3

engine = pyttsx3.init()

def speak(text="HI, This is Anu, your personal AI"):
    """Convert text to speech. Uses a default greeting if no text is given."""
    engine.say(text)
    engine.runAndWait()
