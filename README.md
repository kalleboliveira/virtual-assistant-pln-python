# 🧠 Assistente Virtual com PLN em Python

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![PLN](https://img.shields.io/badge/NLP-Processamento%20de%20Linguagem%20Natural-orange)
![Speech](https://img.shields.io/badge/Speech-Recognition-green)
![TTS](https://img.shields.io/badge/Text--to--Speech-gTTS-red)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![DIO](https://img.shields.io/badge/DIO-Projeto-blueviolet)

---

## 📌 Sobre o Projeto

Este projeto tem como objetivo a criação de um **sistema de assistência virtual do zero**, utilizando **Processamento de Linguagem Natural (PLN)** em Python.

O assistente é capaz de:
- Reconhecer comandos de voz
- Converter fala em texto (Speech to Text)
- Executar ações automatizadas
- Responder ao usuário por áudio (Text to Speech)

Projeto desenvolvido como parte do **Bootcamp DIO – Machine Learning / Inteligência Artificial**.

---

## 🎯 Objetivos do Projeto

✔️ Aplicar conceitos de PLN  
✔️ Trabalhar com reconhecimento e síntese de voz  
✔️ Integrar comandos automatizados por voz  
✔️ Criar um assistente funcional em Python  

---

## 🧩 Arquitetura do Sistema

```text
Usuário (voz)
   ↓
Speech Recognition (fala → texto)
   ↓
Processador de comandos (PLN)
   ↓
Execução de ações
   ↓
Text to Speech (resposta em áudio)

⚙️ Tecnologias e Bibliotecas Utilizadas

Python 3.x

SpeechRecognition

PyAudio

gTTS (Google Text to Speech)

Wikipedia API

Webbrowser

PyJokes

🎙️ Funcionalidades Implementadas

🎧 Reconhecimento de voz em português (pt-BR)

🔊 Resposta por áudio

🔎 Pesquisa automática na Wikipedia

▶️ Abertura de pesquisas no YouTube

🕒 Consulta de horário

😂 Resposta com piadas

❌ Encerramento por comando de voz

🗣️ Exemplos de Comandos de Voz
Comando falado	Ação
“Pesquisar no Wikipedia inteligência artificial”	Busca e leitura
“Abrir YouTube”	Abre YouTube
“Que horas são?”	Informa o horário
“Conte uma piada”	Responde com piada
“Sair”	Encerra o assistente

🧪 Como Executar o Projeto

1️⃣ Clonar o repositório
git clone https://github.com/seu-usuario/virtual-assistant-pln-python.git

2️⃣ Instalar dependências
pip install -r requirements.txt

3️⃣ Executar o assistente
python assistant.py


⚠️ É necessário possuir microfone funcional.

☁️ Execução no Google Colab
Para execução no Google Colab:
- Utilizar o notebook com captura de áudio via navegador
- Executar o reconhecimento de fala com SpeechRecognition
- Utilizar gTTS para geração do áudio de resposta

O notebook de referência do Colab foi adaptado para uso neste projeto.

🚀 Possíveis Evoluções
- Classificação de intenções com NLP
- Integração com APIs externas
- Wake word (“Olá assistente”)
- Interface gráfica
- Assistente web ou mobile

🧑‍💻 Autor

Projeto desenvolvido por Denis Kalleb O. Costa
Bootcamp DIO – Machine Learning / Inteligência Artificial

---

# ✅ 4️⃣ requirements.txt
speechrecognition
pyaudio
gTTS
playsound
wikipedia
pyjokes
