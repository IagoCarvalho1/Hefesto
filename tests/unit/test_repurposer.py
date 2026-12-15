from hefesto.application import repurposer
from hefesto.application.repurposer import ContentRepurposer
from hefesto.domain.schemas import LinkedInPost


class FakeGeminiClient:
    def generate(self, prompt: str, response_schema):
        return LinkedInPost(hook='Gancho forte de teste', body='Conteúdo de teste para LinkedIn.'*5, call_to_action='Comente aqui o que você achou!', hashtags=["#python", "#ia", "#dev"], tone='profissional')

def test_generate_linkedin_post():
    fake_client = FakeGeminiClient()
    repurposer = ContentRepurposer(fake_client)
    resultado = repurposer.generate_linkedin_post('texto de teste')
    assert isinstance(resultado, LinkedInPost)