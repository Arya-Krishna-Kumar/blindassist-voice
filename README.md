# Blind Assistance Voice Assistant

A comprehensive voice assistant designed to help visually impaired individuals with various daily tasks including navigation, weather information, object recognition, and more.

## Features

### 🗺️ **Enhanced Navigation**
- **GPS Integration**: Automatically uses your current location when available
- **Real-time Tracking**: Opens Google Maps for live navigation
- **Step-by-step Directions**: Provides detailed walking directions
- **No Starting Point Required**: Uses GPS to determine your location

### 🎤 **Improved Speech Recognition**
- **Error Handling**: Better error messages when speech isn't understood
- **Retry Logic**: Automatically retries when speech recognition fails
- **Repetition Support**: Ask the assistant to repeat what it just said
- **Clear Feedback**: Tells you exactly what went wrong

### 🛑 **Graceful Shutdown**
- **Stop Commands**: Say "stop", "exit", "quit", "goodbye", "bye", "turn off", or "shutdown"
- **Goodbye Message**: Friendly farewell when shutting down
- **Clean Exit**: Properly closes the application

### 📱 **Other Features**
- **Weather Information**: Get current weather for any city
- **Object Recognition**: Identify food, clothing, and objects around you
- **Scene Description**: Describe what's happening in your environment
- **Text Reading**: Read text from images using OCR

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "New blind assistance"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up API keys (optional - defaults are provided):
```bash
export GOOGLE_MAPS_API_KEY="your_google_maps_api_key"
export GOOGLE_VISION_API_KEY="your_google_vision_api_key"
export GEMINI_API_KEY="your_gemini_api_key"
export OPENWEATHER_API_KEY="your_openweather_api_key"
```

## Usage

### Starting the Assistant
```bash
python main.py
```

### Voice Commands

#### Navigation
- **"Navigate me to [destination]"** or **"Take me to [destination]"**
  - Automatically uses your current location and provides directions
- **"Guide me to [destination]"** or **"Get directions to [destination]"**
  - Opens Google Maps for real-time navigation
- **"I want you to navigate me from [origin] to [destination]"**
  - Provides directions between two specific locations

#### Weather
- **"Google"** → **"weather"** → **"city name"**
  - Get current weather information

#### Other Commands
- **"Google"** → **"food"** - Identify food items
- **"Google"** → **"clothing"** - Describe clothing
- **"Google"** → **"description"** - Describe the scene
- **"Google"** → **"read"** - Read text from images

#### Repetition
- After any response, the assistant will ask if you want it repeated
- Say **"yes"** to hear the information again

#### Stopping
- Say **"stop"**, **"exit"**, **"quit"**, **"goodbye"**, **"bye"**, **"turn off"**, or **"shutdown"**

## GPS Implementation

The assistant includes GPS functionality that:

1. **Primary Method**: Uses device GPS (requires GPS library implementation)
2. **Fallback Method**: Uses IP-based geolocation for approximate location
3. **Manual Override**: Allows manual address input if needed

### To Enable Full GPS Support

For complete GPS functionality, you can implement actual GPS hardware support by:

1. Installing GPS libraries:
```bash
pip install pynmea2 gpsd
```

2. Connecting to GPS hardware or using device GPS
3. Updating the `get_current_location()` function in `app/core/gps_utils.py`

## Error Handling

The assistant now provides clear feedback when:

- **Speech not understood**: "I couldn't understand what you said. Please repeat."
- **No speech detected**: "I didn't hear anything. Please try again."
- **Service errors**: "There was an error with the speech recognition service."
- **Navigation errors**: Clear error messages for routing issues

## Troubleshooting

### Speech Recognition Issues
- Ensure your microphone is working and properly configured
- Speak clearly and at a normal volume
- Reduce background noise
- The assistant will automatically retry up to 3 times

### Navigation Issues
- Ensure you have an internet connection
- Check that your Google Maps API key is valid
- GPS location may not be available in all areas

### GPS Location
- The assistant will use IP-based location as a fallback
- For more accurate location, implement actual GPS hardware
- You can always provide your starting address manually

## Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving GPS implementation
- Enhancing speech recognition accuracy

## License

This project is open source and available under the MIT License.


