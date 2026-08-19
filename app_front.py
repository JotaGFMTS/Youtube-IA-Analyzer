import streamlit as st
import requests

# 1. Configuração Inicial da Página
st.set_page_config(page_title="YouTube AI Analyzer", page_icon="🎥", layout="wide")

# 2. CSS Customizado (Design Premium remapeado para Colunas)
st.markdown("""
    <style>
    /* Esconde marca d'água */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Efeito de Transição no Botão Principal */
    div.stButton > button {
        transition: all 0.3s ease-in-out;
        border-radius: 8px;
        border: 1px solid #ff4b4b;
        width: 100%;
    }
    div.stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0px 5px 15px rgba(255, 75, 75, 0.4);
        color: white;
    }
    
    /* RESTAURANDO OS EFEITOS DA ESQUERDA */
    /* Faz a imagem do YouTube crescer e inclinar */
    img {
        transition: transform 0.4s ease;
    }
    img:hover {
        transform: scale(1.1) rotate(5deg);
    }

    /* Faz as caixas de informação e aviso flutuarem */
    div[data-testid="stAlert"] {
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border-radius: 10px;
    }
    div[data-testid="stAlert"]:hover {
        transform: translateY(-3px);
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

coluna_esquerda, coluna_direita = st.columns([1, 3], gap="large")

# --- COLUNA DA ESQUERDA (Nosso novo Menu Fixo) ---
with coluna_esquerda:
    st.image("https://cdn-icons-png.flaticon.com/512/1384/1384060.png", width=60)
    st.title("Sobre o Projeto")
    st.info("Este aplicativo utiliza Inteligência Artificial Open Source para extrair os melhores momentos de vídeos do YouTube.")
    st.divider()
    st.markdown("### 🛠️ Motor da IA")
    st.markdown("- **Áudio:** Whisper V3")
    st.markdown("- **Raciocínio:** Qwen 27B")
    st.markdown("- **Backend:** FastAPI")
    st.markdown("- **Frontend:** Streamlit")
    st.divider()
    st.caption("Desenvolvido no portfólio de João")

# --- COLUNA DA DIREITA (O Aplicativo Principal) ---
with coluna_direita:
    st.title("🎥 YouTube AI Analyzer")
    st.markdown("Extraia resumos e capítulos inteligentes em segundos.")
    st.divider()

    url_video = st.text_input("Cole o link do vídeo do YouTube aqui:")

    if st.button("Analisar Vídeo"):
        if url_video:
            with st.spinner("Ouvindo e analisando o vídeo... Isso pode levar um tempinho, aguarde."):
                try:
                    resposta = requests.post(
                        "http://127.0.0.1:8000/analisar", 
                        json={"url_video": url_video}
                    )
                    
                    if resposta.status_code == 200:
                        dados = resposta.json()
                        st.success("Análise concluída com sucesso!")
                        
                        texto_ia = dados["analise"]
                        
                        if "[SMART CHAPTERS]" in texto_ia:
                            partes = texto_ia.split("[SMART CHAPTERS]")
                            resumo = partes[0].replace("[RESUMO EXECUTIVO]", "").strip()
                            capitulos = partes[1].strip()
                            
                            aba1, aba2 = st.tabs(["📄 Resumo Executivo", "⏱️ Capítulos Inteligentes"])
                            
                            with aba1:
                                st.markdown(resumo)
                            with aba2:
                                st.markdown(capitulos)
                        else:
                            st.markdown(texto_ia)
                    else:
                        st.error(f"Ocorreu um erro no servidor: {resposta.text}")
                        
                except requests.exceptions.ConnectionError:
                    st.error("❌ Erro de Conexão: O garçom não respondeu. Você lembrou de ligar o servidor FastAPI no terminal?")
        else:
            st.warning("⚠️ Por favor, cole um link do YouTube primeiro!")