from urllib.parse import parse_qs, urlparse

from youtube_transcript_api import YouTubeTranscriptApi


class YoutubeIngestor:
    def extract_video_id(self, url: str) -> str:
        parsed = urlparse(url)
        if parsed.hostname == "youtu.be":
            video_id = parsed.path.lstrip("/")
            if video_id:
                return video_id
        if parsed.hostname in ("www.youtube.com", "youtube.com", "m.youtube.com"):
            query = parse_qs(parsed.query)
            if "v" in query:
                return query["v"][0]
        raise ValueError("URL do Youtube inválida")
    def extract_text(self, url: str) -> str:
        video_id = self.extract_video_id(url)
        transcript = YouTubeTranscriptApi().fetch(video_id, languages=['pt', 'pt-BR', 'en'])
        return ' '.join(snippet.text for snippet in transcript)
    
    