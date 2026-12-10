import sounddevice as sd
import scipy.io.wavfile as wav 
import speech_recognition as sr 
import deepl
import random 
import time
from secretos import traductor
duracion = 5
sample_rate = 44100

puntaje = 0
max_errores = 5
errores = 0

palabras_por_nivel = {
    "facil":["gato", "perro","manzana", "leche", "sol"],
    "medio":["platano", "escuela", "amigo","ventana", "amarillo"],
    "dificil":["tecnologia","universidad","informacion", "pronunciacion"]
}

print("Bienvenido al juego de habla correcto!")
nivel = input("Elige en que nivel quieres jugar facil, medio y dificil:")

while nivel not in palabras_por_nivel:
    print("Nivel no encontrado, escribe el nivel bien")
    nivel = input("Elige en que nivel quieres jugar facil, medio y dificil:").lower()

word_list = palabras_por_nivel[nivel]
random.shuffle(word_list)

print("Has elegido jugar en el nivel:", nivel)
print("Veras una palabra en español, intenta decirla en ingles")
time.sleep(2)

for word in word_list:
    print("La palabra que debes decir es:", word)
    recording = sd.rec(int(duracion*sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("resultado.wav", sample_rate, recording)
    print("Grabacion completa, estamos reconociendo!")
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile("resultado.wav") as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio, language = "es-ES")
            client = deepl.DeepLClient(traductor)
            result = client.translate_text(word, target_lang="EN-US")
            print(result.text)
            print("Tu dijistes:", text)

            if text.lower() == result.text.lower():
                puntaje += 1
                print("Correcto, has ganado 1 punto")
            else:
                errores += 1
                print("No lo dijistes bien!")
            if errores >= max_errores:
                print("Juego terminado, has cometido 5 errores")
                break
    except sr.UnknownValueError:
        print("No te escuchamos bien, intenta otra vez!")
    except sr.RequestError as e:
        print("Error en el servicio de", e)
print("Felicidades, tu puntuacion es:", puntaje)
