import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests


engine = pyttsx3.init()
newsapikey="907eae8ad844433bbb60e5f032d3cabb"


def speak(text):
        engine.say(text)
        engine.runAndWait()

def Order(c):
    if c.lower() == "open youtube":
        webbrowser.open("https://www.youtube.com/")
    elif c.lower() == "open google":
        webbrowser.open("https://www.google.com/")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    elif c.lower() == "news":
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapikey}")
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()
            # Extract the articles
            articles = data.get('articles', [])
            # Print the headlines
            for article in articles:
                print(article['title'])

if __name__== "__main__":
    speak("Initializing......")
    while True:
        r = sr.Recognizer()
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening.....")
                audio = r.listen(source,timeout=2,phrase_time_limit=1)
            word=r.recognize_google(audio)
            print(word)
            #Listen The Key Word to Activate
            if (word.lower() == "hello"):
                print("YOOOOOO")
                #here it listen the Command
                with sr.Microphone() as source:
                 print("Activated")
                 audio = r.listen(source)
                command=r.recognize_google(audio)
                print(command)
                Order(command)
            elif word.lower() == "stop":
                print("")
                break
        except Exception as e:
            print("Error:{0}".format(e))