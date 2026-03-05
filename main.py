import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

duration = 5
sample_rate = 44100
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "воображение"]
}

def easy_func():
    random_word = random.choice(words_by_level["easy"])
    print("🎙️ Переведи слово:", random_word)
    recording = sd.rec(
    int(duration * sample_rate), 
    samplerate=sample_rate,  
    channels=1,     
    dtype="int16")  
    sd.wait() 
    wav.write("output.wav", sample_rate, recording)
    print("📈 Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        text = text.lower()
        translator = Translator()
        translated = translator.translate(random_word, dest='en')
        recognized = recognizer.recognize_google(audio, language="en-US").lower()
        print("📝 Ты сказал:", recognized)

        translation = translator.translate(random_word, src="ru", dest="en").text.lower()
        if recognized == translation:
            print("✅ Правильно!")
        else:
            print("❌ Неправильно!")
    except sr.UnknownValueError:             
        print("Не удалось распознать речь.")
    except sr.RequestError as e:            
        print(f"Ошибка сервиса: {e}")

def med_func():
    random_word = random.choice(words_by_level["medium"])
    print("🎙️ Переведи слово:", random_word)
    recording = sd.rec(
    int(duration * sample_rate), 
    samplerate=sample_rate,  
    channels=1,     
    dtype="int16")  
    sd.wait() 
    wav.write("output.wav", sample_rate, recording)
    print("📈 Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        text = text.lower()
        translator = Translator()
        translated = translator.translate(random_word, dest='en')
        recognized = recognizer.recognize_google(audio, language="en-US").lower()
        print("📝 Ты сказал:", recognized)

        translation = translator.translate(random_word, src="ru", dest="en").text.lower()
        if recognized == translation:
            print("✅ Правильно!")
        else:
            print("❌ Неправильно!")
    except sr.UnknownValueError:             
        print("Не удалось распознать речь.")
    except sr.RequestError as e:            
        print(f"Ошибка сервиса: {e}")

def hard_func():
    random_word = random.choice(words_by_level["hard"])
    print("🎙️ Переведи слово:", random_word)
    recording = sd.rec(
    int(duration * sample_rate), 
    samplerate=sample_rate,  
    channels=1,     
    dtype="int16")  
    sd.wait() 
    wav.write("output.wav", sample_rate, recording)
    print("📈 Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        text = text.lower()
        translator = Translator()
        translated = translator.translate(random_word, dest='en')
        recognized = recognizer.recognize_google(audio, language="en-US").lower()
        print("📝 Ты сказал:", recognized)

        translation = translator.translate(random_word, src="ru", dest="en").text.lower()
        if recognized == translation:
            print("✅ Правильно!")
        else:
            print("❌ Неправильно!")
    except sr.UnknownValueError:             
        print("Не удалось распознать речь.")
    except sr.RequestError as e:            
        print(f"Ошибка сервиса: {e}")

print("👋 Привет! Это игра на тренировку перевода и правильности произношения английских слов. Тебе предстоит переводить слова с русского на английский с помощью голоса.")
print("🎚️ Выбери уровень сложности: 1. Лёгкий. 2. Средний. 3. Сложный. (Нужно вписать цифру.)")
level_choice = input("")
if level_choice == "1":
    easy_func()
if level_choice == "2":
    med_func()
if level_choice == "3":
    hard_func()    
