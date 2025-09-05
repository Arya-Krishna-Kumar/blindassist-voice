import pyttsx3


engine = None


def init_tts():
    global engine
    if engine is None:
        engine = pyttsx3.init()
        # Slightly slower for clarity
        rate = engine.getProperty("rate")
        engine.setProperty("rate", int(rate * 0.9))
        # Slightly louder
        volume = engine.getProperty("volume")
        engine.setProperty("volume", min(1.0, volume * 1.0))


def speak(text: str):
    if not text:
        return
    init_tts()
    engine.say(text)
    engine.runAndWait()


