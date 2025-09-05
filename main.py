import time
import sys
from app.core.utils_tts import speak, init_tts
from app.core.utils_stt import listen_once, repeat_last_message
from app.features.weather import get_weather_by_city
from app.features.navigation import get_walking_directions, start_real_time_tracking
from app.features.food import speak_food_description
from app.features.clothing import speak_clothing
from app.features.scene_description import speak_scene_description
from app.features.read import speak_read_text


WAKE_WORD = "google"
STOP_WORDS = ["stop", "exit", "quit", "goodbye", "bye", "turn off", "shutdown"]

WELCOME_MESSAGE = (
    "Hi, how can I help? If you want me to navigate, then say navigation. "
    "If you want me to tell you about weather, then say weather. "
    "If you want me to tell you about the food, then say food. "
    "If you want me to tell you about your clothing pattern and the color, then say clothing. "
    "If you want me to describe what's going on around you, then say description. "
    "If you want me to read something out to you, then say read. "
    "If you want me to stop, then say stop or goodbye."
)

# Keywords that should immediately trigger navigation
NAVIGATION_KEYWORDS = ["navigation", "navigate", "directions", "route", "go to", "walking directions", "track", "tracking"]


def check_for_stop_command(text: str) -> bool:
    if not text:
        return False
    text_lower = text.lower()
    return any(stop_word in text_lower for stop_word in STOP_WORDS)


def handle_weather_flow():
    """Handle weather information flow with repetition support."""
    city = listen_once("Which city?", wait_forever=True)
    if check_for_stop_command(city):
        shutdown_assistant()
        return
    if not city:
        speak("I did not catch the city. Please repeat the city name.")
        return
    
    report = get_weather_by_city(city)
    if report:
        speak(report)
        # Ask if user wants to hear it again
        if repeat_last_message():
            speak(report)
    else:
        speak("Sorry, I couldn't get the weather information for that city.")


def handle_navigation_flow():
    """Handle navigation flow with GPS support and real-time tracking."""
    speak("I can help you with navigation. I'll try to use your GPS location. Say 'track' for real-time navigation or 'directions' for step-by-step instructions.")
    
    nav_type = listen_once("What type of navigation do you want? Say 'track' for real-time tracking or 'directions' for step-by-step instructions.", wait_forever=True)
    if check_for_stop_command(nav_type):
        shutdown_assistant()
        return
    
    if not nav_type:
        speak("I didn't understand. Please say 'track' for real-time navigation or 'directions' for step-by-step instructions.")
        return
    
    if "track" in nav_type or "real" in nav_type:
        # Real-time tracking
        dest = listen_once("Where do you want to go? Say the destination address.", wait_forever=True)
        if check_for_stop_command(dest):
            shutdown_assistant()
            return
        if not dest:
            speak("I did not catch the destination address. Please repeat.")
            return
        start_real_time_tracking(dest)
    else:
        # Step-by-step directions
        dest = listen_once("Where do you want to go? Say the destination address.", wait_forever=True)
        if check_for_stop_command(dest):
            shutdown_assistant()
            return
        if not dest:
            speak("I did not catch the destination address. Please repeat.")
            return
        
        directions = get_walking_directions(destination=dest)
        if not directions:
            speak("Sorry, I couldn't find walking directions.")
        else:
            speak(directions)
            # Ask if user wants to hear it again
            if repeat_last_message():
                speak(directions)


def route_command(cmd: str):
    """Route commands to appropriate handlers with repetition support."""
    if "weather" in cmd:
        handle_weather_flow()
        return
    if any(keyword in cmd for keyword in NAVIGATION_KEYWORDS):
        handle_navigation_flow()
        return
    if "food" in cmd:
        result = speak_food_description()
        if result and repeat_last_message():
            speak_food_description()
        return
    if "clothing" in cmd or "clothes" in cmd or "dress" in cmd:
        result = speak_clothing()
        if result and repeat_last_message():
            speak_clothing()
        return
    if "description" in cmd:
        result = speak_scene_description()
        if result and repeat_last_message():
            speak_scene_description()
        return
    if "read" in cmd or "reader" in cmd or "ocr" in cmd:
        result = speak_read_text()
        if result and repeat_last_message():
            speak_read_text()
        return
    if check_for_stop_command(cmd):
        shutdown_assistant()
        return
    speak("Sorry, I didn't understand that. Please say one of the options.")


def check_for_navigation_keyword(text: str) -> bool:
    """Check if the given text contains any navigation keywords."""
    if not text:
        return False
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in NAVIGATION_KEYWORDS)


def shutdown_assistant():
    """Gracefully shutdown the assistant with goodbye message."""
    speak("Goodbye! Thank you for using Blind Assist. Have a great day!")
    sys.exit(0)


def main():
    init_tts()
    speak("Blind Assist is ready. Say 'Google' to begin.")
    
    while True:
        heard = listen_once(wait_forever=True)
        if not heard:
            continue
        
        # Check for stop commands at all times
        if check_for_stop_command(heard):
            shutdown_assistant()
        
        if WAKE_WORD in heard:
            # Start speaking welcome message
            speak(WELCOME_MESSAGE)
            
            # Listen for command while welcome message is playing
            cmd = listen_once(wait_forever=True)
            if check_for_stop_command(cmd):
                shutdown_assistant()
            if not cmd:
                speak("I didn't hear a command. Please try again.")
            else:
                # Check if navigation keyword was detected
                if check_for_navigation_keyword(cmd):
                    # Immediately start navigation without completing welcome
                    handle_navigation_flow()
                else:
                    # Route to normal command handling
                    route_command(cmd)
            speak("Say 'Google' when you need me again.")
        time.sleep(0.25)


if __name__ == "__main__":
    main()


