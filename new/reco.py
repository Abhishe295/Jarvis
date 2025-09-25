import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
mic = sr.Microphone()


with mic as source:
    recognizer.adjust_for_ambient_noise(source,duration=2)
    audio = recognizer.listen(source,timeout=10,phrase_time_limit=10)
try:
    text = recognizer.recognize_google(audio)
    print(text)
except sr.RequestError as e:
    print(e)

engine = pyttsx3.init()
engine.setProperty('rate',150)
engine.say(text)

engine.runAndWait()
