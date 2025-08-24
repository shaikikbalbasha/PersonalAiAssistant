# 04_actions/actions.py
import os
import google.generativeai as genai

# --- API KEY SETUP ---
# Will first check env var, otherwise fallback to the pasted key
API_KEY = os.getenv("GEMINI_API_KEY") or "AIzaSyBH5gaQOaVK4rHgp1z-eGuEfEnKAVxrC1A"

genai.configure(api_key=API_KEY)
_model = genai.GenerativeModel("gemini-1.5-flash")

def perform_action(command: str) -> str:
    """
    Send the user's command to Gemini and return the AI's reply text.
    This replaces 'actions' with a single smart API call.
    """
    try:
        resp = _model.generate_content(command)
        return (resp.text or "").strip()
    except Exception as e:
        return f"Sorry, I couldn't reach Gemini right now: {e}"
