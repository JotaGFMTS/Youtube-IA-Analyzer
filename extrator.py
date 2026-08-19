from pytubefix import YouTube
from pytubefix.cli import on_progress
import os

def extrair_audio_youtube(url_video):
    print(f"⏳ Conectando ao YouTube e buscando o vídeo...")
    
    try:
        # Cria o objeto do YouTube
        yt = YouTube(url_video, on_progress_callback=on_progress, use_oauth=True, allow_oauth_cache=True)
        print(f"✅ Vídeo encontrado: {yt.title}")
        print("🎧 Extraindo a melhor faixa de áudio...")
        
        # O Segredo do Engenheiro: Baixamos APENAS o áudio, ignorando o vídeo para poupar rede e CPU
        audio_stream = yt.streams.get_audio_only()
        
        # Cria uma pasta chamada 'downloads' caso ela não exista
        os.makedirs("downloads", exist_ok=True)
        
        # Baixa o áudio e salva com um nome padrão
        caminho_arquivo = audio_stream.download(output_path="downloads", filename="audio_base.mp4")
        
        print(f"🚀 Sucesso! Áudio salvo em: {caminho_arquivo}")
        return caminho_arquivo
        
    except Exception as erro:
        print(f"❌ Ocorreu um erro ao baixar o vídeo: {erro}")
        return None

# Bloco de Teste Local (Só roda se executarmos este arquivo diretamente)
if __name__ == "__main__":
    # Escolha um link de um vídeo CURTO do YouTube (ex: um Shorts ou vídeo de 1 minuto) e cole aqui:
    url_teste = "https://youtu.be/G3rrhjKeqnM"
    
    # Chama a função
    extrair_audio_youtube(url_teste)