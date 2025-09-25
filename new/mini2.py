import speech_recognition as sr
import pyttsx3
import os

recognizer = sr.Recognizer()
mic = sr.Microphone()
engine = pyttsx3.init()
engine.setProperty('rate',150)



with mic as source:
    try:
        recognizer.adjust_for_ambient_noise(source,duration=1)
        audio = recognizer.listen(source,phrase_time_limit=5)
        text = recognizer.recognize_google(audio).lower()
        print(text)

        if text=='open chrome':
            engine.say("Opening Chrome")
            engine.runAndWait()
            os.system('start chrome')
    except sr.UnknownValueError:
        engine.say("Sorry couldn't understand")
        engine.runAndWait()
    except sr.RequestError as e:
        print(e)
        engine.say("Sorry Sir API is shit")
        engine.runAndWait()

