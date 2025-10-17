import speech_recognition as sr
import os
import webbrowser
import g4f
from youtubesearchpython import VideosSearch
from time import sleep
from keyboard import press,release
from kyeb import volume_func
from datetime import datetime
from gtts import gTTS
from random import shuffle

recognizer = sr.Recognizer()
microphone = sr.Microphone()

WAKE_WORD = ["джарвис","джа","джар","jaris","гарис"]

def listen():
    with microphone as source:
        print("Слушаю...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language="ru-RU").lower()
        print(f"Вы сказали: {text}")
        
        
        if text == "прицел":
            press("h")
            release("h")
        elif any(word in text for word in ["закрой видео","закрой вкладку"]):
            press("ctrl+w")
            release("ctrl+w")
        elif text == "полный экран" or text == "на полный экран" or text == "закрой экран" or text == "закрой полнорежимный экран" or text == "закрой полный экран" or text == "выйди из полного режима экрана":
            press("f")
            release("f")
        elif text == "останови видео" or text == "продолжи видео" or text == "продолжи" or text == "остонови":
            press("space")
            release("space")
        volume_func(text)

        if text == "открой группу":
           webbrowser.open("https://erp.student.najottalim.uz/notifications")
        return text
        
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Ошибка сервиса распознавания речи")
        return ""

def ask_gpt(prompt):
    
    response = g4f.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    return response



def search_youtube(query):
    """Пробуем найти песню через youtube-search-python"""
    try:
        videos_search = VideosSearch(query, limit=1)
        result = videos_search.result()
        return result["result"][0]["link"]
    except Exception as e:
        print("Ошибка поиска через youtube-search-python:", e)
        print("Пробую через GPT...")

        system_prompt = """
        Ты помощник, который музыку. ТЕБЯ ЗОВУТ ДЖАРВИСС
        Верни только одну рабочую ссылку на YouTube по запросу.
        Никакого текста, только ссылку.
        """
        response = g4f.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ]
        )
        return response.strip()


def execute_command(command):
    if any(word in command for word in ["видео", "поставь", "включи","включай"]) :
        
        link = search_youtube(command)
        print("Открываю:", link)
        
        os.system(f"start {link}")
    elif any(word in command for word in ["время","скажи время"]):
        time = f"{datetime.now().hour}:{datetime.now().minute}"
        tts = gTTS(text=time, lang="ru")
        tts.save("time.mp3")
        os.system("start time.mp3")
        
    elif any(word in command for word in ["браузер", "chrome", "гугл"]):
        print("Открываю браузер 🌐")
        os.system("start chrome") 
    elif any(word in command for word in ["до встречи", "пока", "выключи ноутбук"]):
        h_now = datetime.now().hour
        def bye_func():

         
         if h_now in range(22,24):
          os.system("start midnight_bye.wav")

         elif h_now in range(1,4):
          os.system("start midnight_bye.wav")
         elif h_now in range(5-11):
               os.system("start morning_bye.wav")
         elif h_now in range(12,16):
            os.system("start day_bye.wav")
         elif h_now in range(17,21):
           os.system("start night_bye.wav")
         else:
           os.system("start midnight_bye.wav")
         sleep(4)
         os.system("shutdown /s /t 0")
        bye_func()
    else:
         link = search_youtube(command)
         os.system(f"start {link}")


def main():
    activated = False
    while True:
        text = listen()

        if not activated:
            if any(word in text for word in WAKE_WORD):
                
                print("Активирован ")
                dj_cmds = [1,2,3]
                shuffle(dj_cmds)
                if dj_cmds[0] == 1:
                   os.system("start sintez1.wav")
                elif dj_cmds[0] == 2:
                      os.system("start sintez2.wav")
                else:
                          os.system("start da_ser.wav")
                activated = True
        else:
            if text:
                execute_command(text)
                activated = False  

main()                