import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
from googletrans import Translator

duration = 5  # segundos de grabación
sample_rate = 44100
words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}
facilpalabra = random.choice(words_by_level["facil"])
difficulty = input("🌍Escoja la dificulta de el juego: ")
print("Como se dice", facilpalabra, "en inglés?")
puntos = 0
print("Cual es su nombre?")
recording = sd.rec(
  int(duration * sample_rate), # el número de muestras a grabar
  samplerate=sample_rate,      # tasa de muestreo
  channels=1,                  # 1 significa grabación mono
  dtype="int16")               # tipo de datos para las muestras grabadas
sd.wait()  # esperando a que termine la grabación
recognizer = sr.Recognizer()
wav.write("output.wav", sample_rate, recording)
print("Grabación completa, ahora reconociendo...")
if difficulty == "facil":
    for i in range(3):
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            print("Como se dice", facilpalabra, "en inglés?")
            recording = sd.rec(
                int(duration * sample_rate), # el número de muestras a grabar
                samplerate=sample_rate,      # tasa de muestreo
                channels=1,                  # 1 significa grabación mono
                dtype="int16")               # tipo de datos para las muestras grabadas
            sd.wait()  # esperando a que termine la grabación
            text = recognizer.recognize_google(audio, language="es")
            print("Dijiste:", text)
            if facilpalabra == "gato" and text == "Cat":
                print("🌍Lo sacaste bien!")
                puntos += 1
                print("Tu Puntuaje: ", puntos)
            elif facilpalabra == "manzana" and text == "Apple":
                print("🌍Lo sacaste bien!")
                puntos += 1
                print("Tu Puntuaje: ", puntos)
            elif facilpalabra == "perro" and text == "dog":
                print("🌍Lo sacaste bien!")
                puntos += 1
                print("Tu Puntuaje: ", puntos)
            elif facilpalabra == "leche" and text == "Milk":
                print("🌍Lo sacaste bien!")
                puntos += 1
                print("Tu Puntuaje: ", puntos)
            elif facilpalabra == "sol" and text == "Sun":
                print("🌍Lo sacaste bien!")
                puntos += 1
                print("Tu Puntuaje: ", puntos)
            else:
                print("Lo sacaste mal")
                print("Tu Puntuaje: ", puntos)
                
