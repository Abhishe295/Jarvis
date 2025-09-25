import speech_recognition as sr
import keyboard
import pyttsx3
import time 

recognizer = sr.Recognizer()
mic = sr.Microphone()
engine = pyttsx3.init()
engine.setProperty('rate',150)


while True:
    if keyboard.is_pressed('q'):

        engine.say("Goodbye Sir")
        engine.runAndWait()
        break
    with mic as source:
        try:
            time.sleep(2)
            recognizer.adjust_for_ambient_noise(source, duration=2)
            audio = recognizer.listen(source,phrase_time_limit=10,timeout=10)
            text = recognizer.recognize_google(audio)

            engine.say(text)
            engine.runAndWait()
        except sr.UnknownValueError:
            engine.say("Sorry I didn't get that")
            engine.runAndWait()
        except sr.RequestError as e:
            print(e)
            engine.say("There was a problem with speech service")
            engine.runAndWait()
    


