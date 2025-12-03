import pyttsx3
import datetime
import speech_recognition as sr
import pyautogui
import webbrowser as wb
from time import sleep
import wikipedia
import pywhatkit
import clipboard
import os
import pyjokes
import time as tt
import psutil
import edge_tts
from newvoice import speak


def time():
    Time = datetime.datetime.now().strftime("%I:%M:%S")
    speak("The current time is: " + Time)

def date():
    year = int(datetime.datetime.now().year)
    month = int(datetime.datetime.now().month)
    date = int(datetime.datetime.now().day)
    speak("The current date is: ")
    speak(date)
    speak(month)
    speak(year)

def wishme():
    hour = datetime.datetime.now().hour
    if hour >= 6 and hour < 12: 
        speak("Good Morning")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon")    
    elif hour >= 18 and hour < 24:
        speak("Good Evening")  
    else:
        speak("Good Night")

    speak("solis online. what we have to do today?")

def turnoff():
    speak("solis powering down")
    exit()

def takecommand():
    query = input("Enter your command: \n")
    return query

def takecommandMic():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"User said: {query}\n")

    except Exception as e:
        speak("couldn't here that,please speak again...")
        return "None"
    return query

def sendwhatsappmsg(phone_no, message):
    Message = message
    wb.open('https://web.whatsapp.com/send?phone='+phone_no+'&text='+Message)
    sleep(10)
    pyautogui.press('enter')

def searchgoogle():
    speak("what should i search on google?")
    search = takecommandMic()
    wb.open('https://www.google.com/search?q='+search)
    
def searchyoutube():
    speak("what should i search on youtube?")
    search = takecommandMic()
    pywhatkit.playonyt(search)

def txt2speech():
    text = clipboard.paste()
    speak(text)

def screenshot():
    name_img = tt.time()
    name_img = f'C:\\Users\\shubh\\OneDrive\\Desktop\\PROJECTS\\SOLIS1\\solisscreenshot\\{name_img}.png'
    img = pyautogui.screenshot(name_img)
    img.show()
    speak("screenshot taken sir")

def cpu():
    usage = str(psutil.cpu_percent())
    speak("CPU is at"+ usage)
    battery = psutil.sensors_battery()
    speak(f"Battery is at{battery.percent}percent")


if __name__ == "__main__":
    wishme()
    while True:
        query = takecommandMic().lower()

        if "time" in query:
            time()

        elif "date" in query:
            date()

        elif "message" in query:
            user_name = {
                # 'contact_name': 'phone_number_with_country_code',
            }
            try:
                speak("whom should i send the message to?")
                name = takecommandMic()
                phone_no = user_name[name]
                speak("what is the meassage?")
                message = takecommandMic()
                sendwhatsappmsg(phone_no, message)
                speak("message has been sent successfully")
            except Exception as e:
                print(e)
                speak("unable to send the message.")

        elif "wikipedia" in query:
            try:
                speak("searching on wikipedia...")
                query = query.replace("wikipedia", "")
                result = wikipedia.summary(query, sentences=2)                    
                print(result)
                speak("According to wikipedia"+result)
            except Exception as e:
                print(e)
                speak("unable to find any results.")
        elif "google" in query:
            searchgoogle()

        elif "youtube" in query:
            searchyoutube() 

        elif "read" in query:
            txt2speech()

        elif "open" in query:
            os.system('explorer C:\\{}'.format(query.replace('open ', '')))

        elif "open code" in query:
            codePath = 'C:\\Users\\shubh\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe'
            os.startfile(codePath)

        elif "joke" in query:
            speak(pyjokes.get_joke())

        elif "screenshot" in query:
            screenshot()

        elif "remember" in query:
            speak("what should i remember?")
            memory = takecommandMic()
            speak("you told me to remember "+ memory)
            remember = open('memory.txt', 'w')
            remember.write(memory)
            remember.close()

        elif "do you know" in query:
            remember = open('memory.txt', 'r')
            speak("you told me to remember that"+ remember.read())

        elif "cpu" in query:
            cpu()

        elif "offline" in query or "turn off" in query or "shutdown" in query:
            turnoff()
