# commands.py

EXIT_WORDS = ("exit", "quit", "stop", "bye")

def normalize(text: str) -> str:
    """Lowercase and strip whitespace"""
    return text.lower().strip()

def is_exit(text: str) -> bool:
    """Check if user wants to exit"""
    text = normalize(text)
    return any(word in text for word in EXIT_WORDS)

def make_prompt(command: str) -> str:
    """Prepare a prompt for AI (optional)"""
    return f"User said: {command}"

def process_command(command: str) -> str:
    """Determine simple command type"""
    command = normalize(command)
    if "hello" in command:
        return "greet"
    elif "time" in command:
        return "time"
    elif "play" in command:
        return "play_song"
    elif "who is" in command:
        return "Anu"
    else:
        return "unknown"
