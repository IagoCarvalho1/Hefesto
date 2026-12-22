# Orquestra as etapas da cadeia de geração
from hefesto.application.prompts import (
    build_instagram_carousel_prompt,
    build_linkedin_post_prompt,
    build_newsletter_prompt,
    build_short_video_prompt,
)
from hefesto.domain.schemas import (
    InstagramCarousel,
    LinkedInPost,
    Newsletter,
    ShortVideoScript,
)
from hefesto.infrastructure.llm.gemini_client import GeminiClient


class ContentRepurposer:
    def __init__ (self, client: GeminiClient):
       self.client = client
        
    def generate_instagram_carousel(self, source_text: str) -> InstagramCarousel:
        prompt = build_instagram_carousel_prompt(source_text)
        return self.client.generate(prompt=prompt, response_schema=InstagramCarousel)
        
    def generate_linkedin_post(self, source_text: str) -> LinkedInPost:
        prompt = build_linkedin_post_prompt(source_text)
        return self.client.generate(prompt=prompt, response_schema=LinkedInPost)
            
    def generate_short_video(self, source_text: str) -> ShortVideoScript:
        prompt = build_short_video_prompt(source_text)
        return self.client.generate(prompt=prompt, response_schema=ShortVideoScript)
        
    def generate_newsletter(self, source_text: str) -> Newsletter:
        prompt = build_newsletter_prompt(source_text)
        return self.client.generate(prompt=prompt, response_schema=Newsletter)

    def repurposer_all(self, source_text: str) -> dict:
        return {"instagram": self.generate_instagram_carousel(source_text),
        "linkedin": self.generate_linkedin_post(source_text),
        "short_video": self.generate_short_video(source_text),
        "newsletter": self.generate_newsletter(source_text)}
    