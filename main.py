import os
from dotenv import load_dotenv
import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait() 

def getnews():
    newsapi = os.getenv("NEWS_API_KEY")
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"


    response=requests.get(url)
    data=response.json()

    articles=data["articles"]

    for i in range(min(5, len(articles))):
        title=articles[i]["title"]
        print(title)
        speak(title)

def ask_ai(question):
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are Jarvis, a smart and concise voice assistant. Keep responses short and natural for speech."},
            {"role":"user","content":question}
        ]
    )        
    answer=response.choices[0].message.content
    print("Jarvis:", answer)
    speak(answer)

def processcommand(c):
    if "open youtube" in c.lower():
        webbrowser.open("http://youtube.com")

    elif "open brave" in c.lower():
        webbrowser.open("https://search.brave.com/")    

    elif "open whatsapp" in c.lower():
        webbrowser.open("http://whatsapp.com")  
           
    elif c.lower().startswith("play"):
        song=c.lower().replace("play", "",1).strip()
        
        if song:
            speak(f"playing {song}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        else:
            speak("please say the song name")    

    elif "news" in c.lower():
        speak("Here are the top headlines")
        getnews()

    else:
        ask_ai(c)

if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:
        r = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)

            print("Recognizing...")
            command = r.recognize_google(audio)
            command = command.lower().strip()

            print("You said:", repr(command))

            if "jarvis" in command:
                speak("Yes?")
                
                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                command=r.recognize_google(audio)
                command = command.lower().strip()

                print("Command:",command)

                processcommand(command)

        except Exception as e:
            print("Error:", e)          
    