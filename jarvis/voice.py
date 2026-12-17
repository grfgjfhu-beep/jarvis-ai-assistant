"""Optional voice input/output. Falls back to text if packages/mic missing."""


def speak(text):
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        return True
    except Exception:
        return False


def listen():
    """Return recognized text, or None if voice is unavailable."""
    try:
        import speech_recognition as sr
    except ImportError:
        return None
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening... (speak now)")
            audio = recognizer.listen(source, timeout=8)
        return recognizer.recognize_google(audio)
    except Exception:
        return None
