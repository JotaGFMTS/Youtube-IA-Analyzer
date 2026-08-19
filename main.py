from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

# Importando nossos dois arquivos de inteligência!
from extrator import extrair_audio_youtube
from cerebro import analisar_audio_com_ia

app = FastAPI(
    title="YouTube AI Analyzer",
    description="API que extrai áudio e gera resumos com IAs Open Source",
    version="2.0"
)

# Definindo o formato do "pedido" do cliente
class PedidoAnalise(BaseModel):
    url_video: str

@app.post("/analisar")
def analisar_video(pedido: PedidoAnalise):
    print(f"\n📞 Recebido pedido para analisar o vídeo: {pedido.url_video}")
    
    # 1. Garçom chama o Extrator para baixar o áudio
    caminho_audio = extrair_audio_youtube(pedido.url_video)
    
    if not caminho_audio:
        raise HTTPException(status_code=500, detail="Erro ao extrair o áudio do YouTube.")
    
    # 2. Garçom entrega o áudio baixado para o Cérebro
    print("🧠 Enviando áudio extraído para a Inteligência Artificial...")
    resultado_ia = analisar_audio_com_ia(caminho_audio)
    
    if not resultado_ia:
         raise HTTPException(status_code=500, detail="A IA falhou ao analisar o conteúdo.")
    
    # 3. Garçom devolve o prato pronto para o cliente
    print("✅ Análise finalizada e pronta para entrega!")
    return {
        "status": "sucesso",
        "url_processada": pedido.url_video,
        "analise": resultado_ia
    }