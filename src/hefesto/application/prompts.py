# Templates e engenharia de prompt versionada

def build_instagram_carousel_prompt(source_text: str) -> str:
    return f"""Quero que você seja especialista em conteúdos para o Instagram.
    O Seu gancho precisa ser forte e chamativo, com uma linguagem clara.
    Seu foco precisa ser em retenção e engajamento.
    Tendo respostas em português do Brasil.
    Carrossel: textos curtos por slide com progressão lógica que faça o leitor deslizar até o final.
    <texto_base>{source_text}</texto_base>
    """
    
def build_linkedin_post_prompt(source_text: str) -> str:
    return f"""Quero que você seja especialista em conteúdos para o LinkedIn
    O Seu gancho precisa ser forte e chamativo, com uma linguagem clara.
    Seu foco precisa ser em retenção e engajamento.
    Tendo respostas em português do Brasil.
    LinkedIn: parágrafos curtos, escaneáveis e foco em gerar discussão nos comentários.
    <texto_base>{source_text}</texto_base>
    """
    
def build_short_video_prompt(source_text: str) -> str:
    return f"""Quero que você seja especialista em conteúdos de vídeos curtos.
    O Seu gancho precisa ser forte e chamativo, com uma linguagem clara.
    Seu foco precisa ser em retenção e engajamento.
    Tendo respostas em português do Brasil.
    Vídeo curto: linguagem falada/natural, ritmo dinâmico e sugestões visuais claras.
    <texto_base>{source_text}</texto_base>
    """
    
def build_newsletter_prompt(source_text: str) -> str:
    return f"""Quero que você seja especialista em conteúdos NewsLetter.
    O Seu gancho precisa ser forte e chamativo, com uma linguagem clara.
    Seu foco precisa ser em retenção e engajamento.
    Tendo respostas em português do Brasil.
    Newsletter: tom mais próximo e aprofundado, com assunto chamativo e aprendizados práticos.
    <texto_base>{source_text}</texto_base>
    """