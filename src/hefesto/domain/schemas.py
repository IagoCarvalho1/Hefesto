# Contratos Pydantic (Carrossel, LinkedIn, Roteiro, Newsletter)
from typing import Literal

from pydantic import BaseModel, Field


class CarouselSlide(BaseModel):
    slide_number: int = Field(ge=1, le=99, description="Número de slide(Carousel)")
    title: str = Field(min_length=3, max_length=100, description="Titulo do slide")
    content: str = Field(min_length=10, max_length=500, description="Conteúdo do slide")
    visual_suggestion: str = Field(max_length=1000, description="Sugestão de imagem para o slide")

class InstagramCarousel(BaseModel):
    slides: list[CarouselSlide] = Field(min_length=2, max_length=10, description="Lista de slides")
    caption: str = Field(min_length=20, max_length=2000, description="Legenda")
    hashtags: list[str] = Field(min_length=3, max_length=10, description="Lista de hashtags")
    call_to_action: str = Field(min_length=20, max_length=200, description="Chamada para ação")

class LinkedInPost(BaseModel):
    hook: str = Field(min_length=10, max_length=200, description="Gancho para postagem no LinkedIn")
    body: str = Field(min_length=100, max_length=3000, description="Corpo do post")
    call_to_action: str = Field(min_length=20, max_length=200, description="Chamada para ação")
    hashtags: list[str] = Field(min_length=3, max_length=10, description="Lista de hashtags")
    tone: Literal["profissional", "conversacional", "provocativo"] = Field(description="Tom do post")

class ShortVideoScript(BaseModel):
    hook: str = Field(min_length=10, max_length=150, description="gancho inicial para prender a atenção do espectador")
    body: str = Field(min_length=50, max_length=2000, description="Corpo do roteiro")
    call_to_action: str = Field(min_length=20, max_length=200, description="Chamada para ação")
    estimated_duration_seconds: int = Field(..., ge=5, le=90, description=" Duração estimada em segundos")
    visual_cues: list[str] = Field(min_length=1, max_length=20, description="Descrição dos visuais")

class Newsletter(BaseModel):
    subject_line: str = Field(min_length=5, max_length=100, description="Linha de assunto")
    preview_text: str = Field(min_length=10, max_length=150, description="Texto de prévia")
    body: str = Field(min_length=200, max_length=5000, description="Corpo do post")
    key_takeaways: list[str] = Field(min_length=2, max_length=5, description="Destaques")
    call_to_action: str = Field(min_length=20, max_length=200, description="Chamada para ação")