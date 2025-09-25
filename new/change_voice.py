import pyttsx3

engine = pyttsx3.init()

# Set speech rate (optional)
engine.setProperty('rate', 150)

# Get all voices
voices = engine.getProperty('voices')

# Set Zira's voice
for voice in voices:
    if "Zira" in voice.name:
        engine.setProperty('voice', voice.id)
        break

# Test
engine.setProperty('rate',150)
engine.say("Hello, I am Zira. How can I assist you today?")
engine.runAndWait()
