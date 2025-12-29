import speech_recognition as sr
from gtts import gTTS
import playsound
import os
import webbrowser
import wikipedia
import pyjokes
from datetime import datetime

# =========================
# CONFIGURAÇÕES INICIAIS
# =========================
wikipedia.set_lang("pt")

# =========================
# TEXT TO SPEECH
# =========================
def speak(text):
    print(f"Assistente: {text}")
    tts = gTTS(text=text, lang='pt')
    filename = "response.mp3"

    if os.path.exists(filename):
        os.remove(filename)

    tts.save(filename)
    playsound.playsound(filename)

# =========================
# SPEECH TO TEXT
# =========================
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎙️ Ouvindo...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio, language="pt-BR")
        print(f"Você disse: {command}")
        return command.lower()

    except sr.UnknownValueError:
        speak("Desculpe, não consegui entender.")
        return ""

    except sr.RequestError:
        speak("Erro no serviço de reconhecimento.")
        return ""

# =========================
# PROCESSAMENTO DE COMANDOS
# =========================
def process_command(command):

    if "wikipedia" in command or "pesquisar" in command:
        speak("O que deseja pesquisar?")
        query = listen()

        if query:
            try:
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("Não encontrei resultados para essa pesquisa.")

    elif "youtube" in command:
        speak("O que deseja procurar no YouTube?")
        query = listen()

        if query:
            url = f"https://www.youtube.com/results?search_query={query}"
            webbrowser.open(url)
            speak(f"Abrindo resultados para {query}")

    elif "hora" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"Agora são {now}")

    elif "piada" in command:
        joke = pyjokes.get_joke(language="pt")
        speak(joke)

    elif "sair" in command or "encerrar" in command:
        speak("Até mais. Assistente encerrado.")
        exit()

    else:
        speak("Comando não reconhecido. Pode repetir?")

# =========================
# LOOP PRINCIPAL
# =========================
def main():
    speak("Assistente virtual iniciado. Como posso ajudar?")

    while True:
        command = listen()
        if command:
            process_command(command)

# =========================
# EXECUÇÃO
# =========================
if __name__ == "__main__":
    main()
