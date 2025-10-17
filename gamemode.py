import keyboard as kb
import speech_recognition as sr

def volume_func(text1):

  nums = [str(i) for i in range(1, 101)]
  
  word_nums = {"один":1,"два":2,"три":3,"четыре":4,"пять":5,"шесть":6,"семь":7,"восемь":8,"девять":9,"десять":10}
  for el in nums:         
    if el in text1:       
         el = int(el)
         up_requirements = [f"увеличь на {el}",f"увеличь голос на {el}",f"подними звук на {el}",f"увеличь звук на {el}",f"увеличать на {el}",f"увеличать на {el}",f"увеличить на {el}"]
         down_requirements = [f"уменьши на {el}",f"уменьши голос на {el}",f"уменьши звук на {el}",f"понизь звук на {el}",f"уменьшить звук на {el}",f"меньше на {el}"]
         total = 1
         if text1 in up_requirements:
           while total <= el:
            kb.send("volume up")
            total += 1

         elif text1 in down_requirements:
          while total <= el:
            kb.send("volume down")
            total += 1
         

recognizer = sr.Recognizer()
microphone = sr.Microphone()

while True:
    with microphone as source:
        print("Слушаю...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language="ru-RU").lower()
            print(f"Вы сказали: {text}")
            volume_func(text)
        except sr.UnknownValueError:
            print("Не понял, повторите...")
        except sr.RequestError:
            print("Ошибка сервиса распознавания речи")
