import pyttsx3
import datetime

def text_to_speech():
    engine = pyttsx3.init()
    engine.setProperty('rate',150)
    engine.say("Current Time is: "+ datetime.datetime.now().strftime("%I%M%p"))
    
    engine.runAndWait()
text_to_speech()

