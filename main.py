import ollama
import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

recognizer = sr.Recognizer()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text.lower()
    except:
        return ""

messages = []

def chat_with_ollama(user_input):
    messages.append({'role': 'user', 'content': user_input})

    response = ollama.chat(
        model='qwen2.5:1.5b-instruct',
        messages=messages,
        options={
            "num_predict": 80, 
            "temperature": 0.7 
        }
    )

    reply = response['message']['content']
    messages.append({'role': 'assistant', 'content': reply})
    return reply

speak("System ready.")

while True:
    user_input = listen()

    if not user_input:
        continue

    if "jarvis" in user_input:
        speak("Yes boss.")
        continue
    if user_input in ["exit", "quit", "stop"]:
        speak("Goodbye.")
        break
    reply = chat_with_ollama(user_input)
    speak(reply)