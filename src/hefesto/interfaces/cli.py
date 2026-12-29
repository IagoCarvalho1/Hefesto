# Fase 1: Execução e testes via terminal
from hefesto.application.repurposer import ContentRepurposer
from hefesto.core.config import Settings
from hefesto.infrastructure.llm.gemini_client import GeminiClient
from hefesto.infrastructure.ingestors.youtube import YoutubeIngestor


def main():
    settings =  Settings()
    client = GeminiClient(settings)
    repurposer = ContentRepurposer(client)
    
    url = input("Cole o link do Youtube: ")
    
    ingestor = YoutubeIngestor()
    try:
        texto_video = ingestor.extract_text(url)
    except Exception as e:
        print(f"Erro ao extrair transcrição: {e}")
        return
    print("Gerando conteúdos...")
    resultado = repurposer.repurposer_all(texto_video)
    
    for formato, conteudo in resultado.items():
        print(formato.upper())
        print(conteudo.model_dump_json(indent=2))
        

if __name__ == "__main__":
    main()