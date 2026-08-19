import os
import re
from groq import Groq
from dotenv import load_dotenv

# 1. Carregando o cofre de segurança (.env)
# 1. Carregando o cofre de segurança (.env)
load_dotenv()
CHAVE_API = os.getenv("GROQ_API_KEY")

# 2. Inicializando o cliente da Groq com a sua chave
cliente = Groq(api_key=CHAVE_API)

def analisar_audio_com_ia(caminho_audio):
    print("🚀 Iniciando conexão com o Cérebro Groq...")
    
    try:
        # PASSO A: Ouvir o áudio e transcrever (Whisper V3)
        print("🎧 Ouvindo o áudio (Transcrevendo com Whisper)...")
        with open(caminho_audio, "rb") as arquivo_audio:
            transcricao = cliente.audio.transcriptions.create(
                file=(caminho_audio, arquivo_audio.read()),
                model="whisper-large-v3",
                response_format="text",
                language="pt" # Forçamos o modelo a entender Português
            )
        print("✅ Áudio transcrito com sucesso!")

        # PASSO B: Analisar o texto e gerar Resumo + Capítulos (Llama 3)
        print("🧠 Analisando o conteúdo e gerando os Capítulos Inteligentes (Llama 3)...")
        
        prompt = f"""
        [REGRA ABSOLUTA]: VOCÊ DEVE RESPONDER ESTRITAMENTE EM PORTUGUÊS DO BRASIL (PT-BR). NUNCA USE INGLÊS.
        Você é um assistente especialista em análise de vídeos do YouTube. 
        Abaixo está a transcrição de um vídeo. Leia com extrema atenção e me forneça:
        
        1. [RESUMO EXECUTIVO]: Um resumo direto e claro do assunto principal do vídeo.
        2. [SMART CHAPTERS]: Uma linha do tempo em formato de tópicos com os momentos e ideias mais importantes.
        
        TRANSCRIÇÃO DO VÍDEO:
        {transcricao}
        """
        
        resposta = cliente.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="qwen/qwen3.6-27b",
            max_tokens=4000 
        )
        
        texto_bruto = resposta.choices[0].message.content 
        texto_limpo = re.sub(r'<think>.*?</think>', '', texto_bruto, flags=re.DOTALL)
    
        if "<think>" in texto_limpo:
            texto_limpo = texto_limpo.split("<think>")[0]
            
        print("\n--- 🎯 ANÁLISE CONCLUÍDA ---")
        return texto_limpo.strip()
          
    except Exception as erro:
        print(f"❌ Ocorreu um erro ao processar com a Groq: {erro}")
        return None

# Bloco de Teste Local
if __name__ == "__main__":
    caminho_teste = "downloads/audio_base.mp4"
    if os.path.exists(caminho_teste):
        resultado = analisar_audio_com_ia(caminho_teste)
        print(resultado)
    else:
        print("⚠️ Arquivo não encontrado. Rode o extrator primeiro.")