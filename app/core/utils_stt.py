import speech_recognition as sr
from .utils_tts import speak
from .config import DEFAULT_LISTEN_TIMEOUT_SEC, DEFAULT_PHRASE_TIME_LIMIT_SEC


recognizer = sr.Recognizer()


def listen_once(prompt: str | None = None, timeout_sec: int | None = None, phrase_time_limit_sec: int | None = None, max_retries: int = 3, wait_forever: bool = False) -> str | None:
    """
    Listen for speech input with error handling and retry logic.
    
    Args:
        prompt: Optional prompt to speak before listening
        timeout_sec: Timeout for listening (ignored if wait_forever=True)
        phrase_time_limit_sec: Maximum phrase time limit (ignored if wait_forever=True)
        max_retries: Maximum number of retry attempts (ignored if wait_forever=True for timeout)
        wait_forever: If True, wait indefinitely until speech is detected
    
    Returns:
        Recognized text or None if failed
    """
    if prompt:
        speak(prompt)
    
    attempts = 0
    while True:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.6)
            try:
                audio = recognizer.listen(
                    source,
                    timeout=None if wait_forever else (timeout_sec if timeout_sec is not None else DEFAULT_LISTEN_TIMEOUT_SEC),
                    phrase_time_limit=None if wait_forever else (phrase_time_limit_sec if phrase_time_limit_sec is not None else DEFAULT_PHRASE_TIME_LIMIT_SEC),
                )
            except sr.WaitTimeoutError:
                if wait_forever:
                    # Keep waiting until speech is detected
                    continue
                attempts += 1
                if attempts < max_retries:
                    speak("I didn't hear anything. Please try again.")
                    continue
                else:
                    speak("I didn't hear anything after multiple attempts. Please try again later.")
                    return None
            except Exception:
                attempts += 1
                if attempts < max_retries:
                    speak("There was an error with speech recognition. Please try again.")
                    continue
                else:
                    speak("Speech recognition failed after multiple attempts.")
                    return None
        
        try:
            text = recognizer.recognize_google(audio)
            return text.lower().strip()
        except sr.UnknownValueError:
            # If we are waiting forever, keep prompting gently
            if wait_forever:
                speak("I couldn't understand. Please repeat.")
                continue
            attempts += 1
            if attempts < max_retries:
                speak("I couldn't understand what you said. Please repeat.")
                continue
            else:
                speak("I still couldn't understand. Please try again.")
                return None
        except sr.RequestError:
            if wait_forever:
                speak("Speech recognition service error. Retrying.")
                continue
            attempts += 1
            if attempts < max_retries:
                speak("There was an error with the speech recognition service. Please try again.")
                continue
            else:
                speak("Speech recognition service is unavailable.")
                return None
        except Exception:
            if wait_forever:
                speak("An unexpected error occurred. Retrying.")
                continue
            attempts += 1
            if attempts < max_retries:
                speak("There was an unexpected error. Please try again.")
                continue
            else:
                speak("An unexpected error occurred with speech recognition.")
                return None


def repeat_last_message():
    """Ask the user if they want to hear the last message repeated."""
    speak("Would you like me to repeat what I just said? Say yes or no.")
    response = listen_once(max_retries=2)
    if response and "yes" in response:
        return True
    return False


