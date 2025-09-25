import json
import os
from datetime import datetime


def load_memory(file="memory.json"):
    if not os.path.exists(file):
        return {"command":[]}
    with open(file,'r') as f:
        return json.load(f)
    


def save_memory(memo, file= "memory.json"):
    with open(file,"w") as f:
        json.dump(memo,f,indent=2)

def add_memory(context_title,file= "memory.json"):
    memory = load_memory(file)
    memory["commands"].append({
        "text": context_title,
        "timestamp": datetime.utcnow().isoformat()

    })
    save_memory(memory)

def suggest_commands(prefix,file = "memory.json"):
    memory = load_memory()
    suggestions = []
    for command in memory['commands']:
        if command["text"].lower().startswith(prefix.lower()):
            suggestions.append(command["text"])

    return list(set(suggestions))
print("Type 'add' to enter a new command, or 'suggest' to get suggestions")

choice = input("Your choice: ").strip().lower()

if choice == "add":
    cmd = input("Enter command: ")
    add_memory(cmd)
    print("Command added.")

elif choice == "suggest":
    prefix = input("Start typing command: ")
    matches = suggest_commands(prefix)
    if matches:
        print("Suggestions:", matches)
    else:
        print("No matching commands found.")

else:
    print("Unknown choice.")










