from sentence_transformers import SentenceTransformer


class TextEmbedder:
    def __init__(self, model):
        self.model = SentenceTransformer(model)
    def embed(self, text):
        embedding = self.model.encode(text)
        return embedding