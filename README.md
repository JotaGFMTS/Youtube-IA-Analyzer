# 🎥 YouTube AI Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg?style=flat&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-FF4B4B.svg?style=flat&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/AI-Groq_API-f55036.svg?style=flat)

> Extraia resumos executivos e capítulos inteligentes de vídeos do YouTube em segundos usando Inteligência Artificial Open Source.

## 📌 Sobre o Projeto

O **YouTube AI Analyzer** é uma aplicação Full-Stack desenvolvida para otimizar o consumo de conteúdo em vídeo. Utilizando a API ultrarrápida da Groq, o sistema baixa o áudio de um vídeo do YouTube, realiza a transcrição precisa com o modelo **Whisper V3** e gera resumos estruturados utilizando o poder de raciocínio lógico do modelo **Qwen 27B**.

O projeto adota uma arquitetura Client-Server, separando as responsabilidades de processamento em um backend robusto e oferecendo uma interface limpa e responsiva para o usuário final.
## 🏗️ Arquitetura do Sistema

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/) - Gerencia a extração de mídia e a comunicação isolada com a IA.
- **Frontend:** [Streamlit](https://streamlit.io/) - Interface de usuário construída em Python com injeção de CSS para um layout em colunas dinâmico e responsivo.
- **IA e LLMs:** [Groq API](https://groq.com/) - Processamento ultrarrápido.
  - *Whisper-Large-V3:* Transcrição e extração de texto a partir do áudio.
  - *Qwen-2.5-32B:* Raciocínio lógico, limpeza de dados e sumarização.
- **Extração de Mídia:** Pytubefix.

## 🚀 Como Rodar o Projeto na Sua Máquina

### Pré-requisitos
- Python 3.10 ou superior.
- Uma chave de API gratuita da [Groq](https://console.groq.com/).
1. **Clone o repositório:**
   ```bash
   git clone https://github.com/JotaGFMTS/Youtube-IA-Analyzer.git