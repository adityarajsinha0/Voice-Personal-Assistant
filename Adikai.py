import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import openai
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
openai.api_key = api_key

def ask_gpt(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You're a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    reply = response['choices'][0]['message']['content']
    return reply

# import smtplib

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)

def speak(audio):
    engine.say(audio)   
    engine.runAndWait()

def wishMe():
   hour = int(datetime.datetime.now().hour)
   if hour >= 0 and hour < 12:
       speak("Good Morning!")

   elif hour >= 12 and hour < 18:
       speak("Good Afternoon!")

   else:
       speak("Good Evening!")
   speak("I am Adikaa, your personal assistant. How can I help you today?")
   print("I am Adikaa, your personal assistant. How can I help you today?")
   
def takeCommand():
    # It takes microphone input from the user and returns string output
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query

    except Exception as e:
        # print(e)
        print("Say that again please...")
        return "None"

#  def sendEmail(to, content):
    # server = smtplib.SMTP('smtp.gmail.com', 587)
    # server.ehlo()
    # server.starttls()
    # server.login('youremail@gmail.com', 'your-password-here')
    # server.sendmail('youremail@gmail.com', to, content)
    # server.close()
                    
if __name__ == "__main__":
   
        wishMe() 
      
        query = takeCommand().lower()
         # Logic for executing tasks based on query
 

        if 'wikipedia' in query:
          speak("Searching Wikipedia...")
          query = query.replace("wikipedia.", "")
          results = wikipedia.summary(query, sentences=100)
          speak("According to wikipedia")
          print(results)
          speak(results)

        elif 'open youtube' in query:
          speak("Opening YouTube...")
          webbrowser.open("youtube.com")

        elif 'open google' in query:
          speak("Opening Google...")
          webbrowser.open("google.com")

        elif 'open stackoverflow' in query:
          webbrowser.open("stackoverflow.com")

        elif 'play music' in query:
          music_dir = "C:\\Users\\YourUsername\\Music"
          songs = os.listdir(music_dir)
          print(songs)
          os.startfile(os.path.join(music_dir, songs[0]))

        elif 'the time' in query:
          strTime = datetime.datetime.now().strftime("%H:%M:%S")
          print(f"The time is {strTime}")
          speak(f"The time is {strTime}")

        elif 'open code' in query:
          codepath ="C:\\Users\\AdityaRaj Sinha\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
          os.startfile(codepath)
        elif 'email to aditya' in query:
           
            try:
               speak("What should I say?")
               content = takeCommand()
               to = "adityayourmail@gmail.com"
            #    sendEmail(to, content)
               speak("Email has been sent!")
            except Exception as e:
              print(e)
              speak("Sorry, I am not able to send this email") 

              openai.api_key = "GPT-4"

def ask_gpt(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You're a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    reply = response['choices'][0]['message']['content']
    return reply

              