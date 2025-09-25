import speech_recognition as sr
import pyttsx3
import json
import os
from datetime import datetime
import nltk
from nltk import word_tokenize
import keyboard
import threading
import pywhatkit as kit
from collections import Counter

nltk.download('punkt')
nltk.download('punkt_tab')

recognizer = sr.Recognizer()
mic = sr.Microphone()
engine = pyttsx3.init()
engine.setProperty('rate',150)

stop_all = False

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen_and_get_text():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source,duration=1)
        print('Listening...')
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio).lower()
            print(text)
            return text
        except sr.UnknownValueError:
            print("Couldn't understand")
            return ""
        except sr.RequestError as e:
            speak("API is shitty")
            print(e)

def load_memory(file="memory.json"):
    if not os.path.exists(file):
        return {"command":[]}
    with open(file,'r') as f:
        return json.load(f)
    
def save_memory(memo,file="memory.json"):
    with open(file,'w') as f:
        json.dump(memo,f,indent=2)

def add_memory(cmd_title,response_text,file="memory.json"):
    memory = load_memory(file)
    memory["command"].append({
        "text":cmd_title,
        "response":response_text,
        "time": datetime.utcnow().isoformat()

    })
    memory["last_commands"] = cmd_title
    save_memory(memory,file)

def update_last_cmd(cmd_title):
    memory = load_memory()
    memory["last_command"] = cmd_title
    save_memory(memory)

def suggest_memory():
    memory = load_memory()
    now_hour = datetime.now().hour
    suggestions = []
    for cmd in memory.get("commands",[]):
        try:
            cmd_time = datetime.fromisoformat(cmd["time"])
            if abs(cmd_time.hour-now_hour) <=1.5:
                suggestions.append(cmd["text"])
        except Exception as e:
            print(e)
    if not suggestions:
        print("Sorry I don't have enough data to suggest anything")
        return
    freq = Counter(suggestions)
    top_cmd,_ = freq.most_common(1)[0]
    speak(f"You usually do this around this time: {top_cmd}. Should i do it now?")
    response = listen_and_get_text()
    if "yes" in response:
        speak("Okay executing it right now")
        execute_command(top_cmd)
        add_memory()
    else:
        speak("Okay")

def execute_command(text):
    text = text.lower()
    words = word_tokenize(text)

def play_on_yt(text):
    kit.playonyt(text)

def time_greeting():
    hour = datetime.now().hour
    if 5 <= hour < 12:
        speak("Good morning Sir!")
    elif 12 <= hour < 17:
        speak("Good afternoon Sir!")
    elif 17 <= hour < 21:
        speak("Good evening Sir!")
    else:
        speak("Good night Sir!")

def create_file(file_name):
    if not os.path.exists(file_name):
        open(file_name, 'w').close()
        print(f"✅ File '{file_name}' created.")
        speak(f"✅ File '{file_name}' created.")
    else:
        print(f"⚠️ File '{file_name}' already exists.")

spoken_text1 = listen_and_get_text()
words1 = word_tokenize(spoken_text1)

def execute_command(command):
    command = command.lower()
    words = word_tokenize(command)

    if "play" in command and "youtube" in command:
        play_on_yt(command)

    elif len(words) >= 3 and words[0] == "create" and words[1] == "file":
        create_file(words[2])

    else:
        speak("Sorry, I don't know how to execute that command yet.")

def quit_key():
    global stop_all
    while True:
        if keyboard.is_pressed('q') or "stop" in words1:
            print("Stopping...")
            stop_all = True
            speak("GoodBye Sir")
            os._exit(0)
threading.Thread(target=quit_key,daemon=True).start()

print("press p or say jarvis to activate file")


while True:
    if keyboard.is_pressed("p") or "wake up" in words1 or "jarvis" in words1:
        time_greeting()
        speak("How can I help you")
        while not stop_all:
            cmd_text = listen_and_get_text()
            words = word_tokenize(cmd_text)
            if stop_all: break
            # if "stop" in words or keyboard.is_pressed('q'):
            #     speak("Deactivating Jarvis.")
            #     break
            if len(words) == 3 and words[0].lower()== 'create' and words[1].lower() == 'file':
                f_name = words[2]
                create_file(f_name)
                add_memory(cmd_text,"Created file")
            if "play" in words or "youtube" in words:
                play_on_yt(cmd_text)
                add_memory(cmd_text,"Opening youtube")
            if "suggest" in words or "something" in words:
                suggest_memory()










