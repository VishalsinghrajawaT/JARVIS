import speech_recognition as sr
import pyttsx3
import webbrowser
import pywhatkit

def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def take_input():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language='en-US')
            query = query.lower().strip()
            if query == "goodbye jarvis":
                return "goodbye Jarvis"    

            if not query.startswith("jarvis"):
                say("Please start your command using Jarvis")
                return ""
            
            query = query.replace("jarvis", "").strip()

                
            print(f"Recognized: {query}")
            return query
        
        except sr.UnknownValueError:
            say("i;m waiting")
            return ""
        except sr.RequestError as e:
            say("Sorry sir,Could not request results; check your network connection.")
            return ""
if __name__ == "__main__":
    print("Start to run the app")
    say("Hello i am jarvis, how can i help you?")
    print("Listening...")
    while True:
        user_input = take_input()
        if user_input == "goodbye Jarvis":
            say("Goodbye , sir have a nice day")
            break
        elif user_input:
            if "open" in user_input:
                site = user_input.replace("open", "").strip()
                url = f"https://{site}.com"
                webbrowser.open(url)
                say(f"Opening  {site}  sir, please wait...")
            elif "search" in user_input:
                query = user_input.replace("search", "").strip()
                url = f"https://www.google.com/search?q={query}"
                webbrowser.open(url)
                say(f"Searching for {query} sir  please wait..... ")   
            elif "play" in user_input:
                song = user_input.replace("play", "").strip()
                say(f"Playing song on YouTube sir, please wait...")
                pywhatkit.playonyt(song)
    
            else:
                say(user_input)
        else:
            print("Listening again...")