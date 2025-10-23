import speech_recognition as sr
import webbrowser
import pyttsx3

engine=pyttsx3.init()
r=sr.Recognizer()
def speak(text):
    engine.say(text)
    engine.runAndWait()

# recognize speech using Sphinx
while False:
    try:
        # for testing purposes, we're just using the default API key
        # to use another API key, use `r.recognize_google(audio, key="GOOGLE_SPEECH_RECOGNITION_API_KEY")`
        # instead of `r.recognize_google(audio)`
        with sr.Microphone() as source: 
         print("Say something!")
         audio = r.listen(source,timeout=2,phrase_time_limit=1)
        command = r.recognize_google(audio)
        if(command.lower()=="google"):
             speak("Yes Faizal")
             with sr.Microphone() as source:
                print("Say Faizal!")
                audio = r.listen(source,timeout=2,phrase_time_limit=3)
             command=r.recognize_google(audio)
             print("You said: " + command)
             if("open google" in command.lower()):
                 speak("Opening Google")
                 webbrowser.open('https://www.google.com')
    except Exception as e:
        speak("Could not request results from Google Speech Recognition service; {0}".format(e))