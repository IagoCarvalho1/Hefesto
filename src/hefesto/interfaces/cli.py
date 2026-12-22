# Fase 1: Execução e testes via terminal
from hefesto.application.repurposer import ContentRepurposer
from hefesto.core.config import Settings
from hefesto.infrastructure.llm.gemini_client import GeminiClient


def main():
    settings =  Settings()
    client = GeminiClient(settings)
    repurposer = ContentRepurposer(client)
    
    texto_teste = """
    A maioria dos desenvolvedores iniciantes trava não por falta de inteligência, mas porque tenta memorizar sintaxe em vez de entender a arquitetura por trás dos problemas. Quando você constrói projetos reais passo a passo, errando, lendo documentação e revisando o próprio código, o aprendizado se consolida de forma definitiva. A inteligência artificial deve ser usada como um mentor que acelera esse raciocínio, nunca como uma muleta que substitui a prática.
    """
    
    print("Gerando conteúdos...")
    resultado = repurposer.repurposer_all(texto_teste)
    
    for formato, conteudo in resultado.items():
        print(formato.upper())
        print(conteudo.model_dump_json(indent=2))
        

if __name__ == "__main__":
    main()