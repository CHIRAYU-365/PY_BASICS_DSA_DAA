import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser

engine=pyttsx3.init()
engine.setProperty("rate",170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source,duration=0.5)
        audio=r.listen(source)
    try:
        return r.recognize_google(audio).lower()
    except:
        return ""

def process(command):
    if "time" in command:
        speak(str(datetime.datetime.now().strftime("%H:%M:%S")))
    elif "date" in command:
        speak(str(datetime.date.today()))
    elif "open chrome" in command:
        os.system("start chrome")
        speak("Opening Chrome")
    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")
    elif "search" in command:
        query=command.replace("search","").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak("Searching Google")
    elif "exit" in command or "quit" in command:
        speak("Goodbye")
        return False
    else:
        speak("Command not recognized")
    return True

def main():
    speak("Voice assistant activated")
    running=True
    while running:
        command=listen()
        if command:
            running=process(command)

if __name__=="__main__":
    main()
