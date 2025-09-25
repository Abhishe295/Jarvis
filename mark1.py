import speech_recognition as sr
import pyttsx3
import nltk
from nltk import word_tokenize
import pywhatkit as kit
import pyautogui
import os
import keyboard
import threading

engine = pyttsx3.init()
recognizer = sr.Recognizer()
mic = sr.Microphone()
engine.setProperty('rate', 150)

stop_all = False

code = '''
def add(a, b):
    return a + b

print("Sum is:", add(5, 3))
'''

def play_on_yt(text):
    kit.playonyt(text)

def write_code(code,file_name):
    with open(file_name,"w") as f:
        f.write(code)
    os.startfile(file_name)


def speak(text):
    engine.say(text)
    engine.runAndWait()

def create_file(file_name):
    if not os.path.exists(file_name):
        open(file_name, 'w').close()
        print(f"✅ File '{file_name}' created.")
        speak(f"✅ File '{file_name}' created.")
    else:
        print(f"⚠️ File '{file_name}' already exists.")

def listen_and_get_text():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio).lower()
            print("You said:", text)
            return text
        except sr.UnknownValueError:
            speak("Couldn't understand")
            return ""
        except sr.RequestError as e:
            print(e)
            speak("API Error")
            return ""

print("Press 'p' to activate Jarvis, 'q' to quit.")

def quit_key():
    global stop_all
    while True:
        if keyboard.is_pressed('q'):
            print("Stopping..")
            stop_all = True
            speak("GoodBye Sir")
            os._exit(0)

threading.Thread(target=quit_key,daemon=True).start()


while True:
    if keyboard.is_pressed('p'):
        speak("Jarvis Activated. I'm listening...")
        while not stop_all:
            spoken_text = listen_and_get_text()
            if stop_all: break
            words = word_tokenize(spoken_text)

            if "stop" in words or keyboard.is_pressed('q'):
                speak("Deactivating Jarvis.")
                break

            if any(word in words for word in ["jarvis", "start", "morning"]):
                speak("Greetings Sir")

            if "chrome" in words or "google" in words:
                speak("Opening Chrome")
                os.system('start chrome')

            if "code" in words or "code editor" in words or "vscode" in words:
                speak("Opening VS Code")
                os.system("code")

            if "play" in words or "youtube" in words:
                play_on_yt(spoken_text)

            if len(words) == 3 and words[0].lower()== 'create' and words[1].lower() == 'file':
                f_name = words[2]
                create_file(f_name)
            if "write" in words or ("calculator" in words and "code" in words) or "calculator" in words:
                write_code(code,"calculator.py")
            

