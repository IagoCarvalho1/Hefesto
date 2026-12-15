# Teste unitário de execução
import pytest

from hefesto.domain.schemas import CarouselSlide
from pydantic import ValidationError



        

def test_carousel_slide_numero_invalido():
    with pytest.raises(ValidationError):
        slide_invalido = CarouselSlide(slide_number=0, title="Teste de execução", content="Teste de execução Content", visual_suggestion= "Black suggestion")

def test_carousel_slide_valido():
    slide = CarouselSlide(slide_number=1, title="Teste de execução", content="Teste de execução Content", visual_suggestion= "Black suggestion")
    
    assert slide.slide_number == 1