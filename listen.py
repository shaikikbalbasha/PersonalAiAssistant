import speech_recognition as sr

listener = sr.Recognizer()

def listen_command():
    try:
        with sr.Microphone() as source:
            print("listening...")
            voice = listener.listen(source)
            text = listener.recognize_google(voice)
            text = text.lower()
            print("user said:", text)
            return text
    except Exception as e:
        print("Error:", e)
    return ""

# Test
if __name__ == "__main__":
    listen_command()
