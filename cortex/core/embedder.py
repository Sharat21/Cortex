from typing import Union, List
import numpy as np

class Embedder:
    """
    Universal embedding interface for text, image, or video inputs.
    Supports interchangeable embedding models.
    """

    def __init__(self, model=None):
        self.model = model or self._default_model()

    def _default_model(self):
        # placeholder for a default text embedding model
        from sentence_transformers import SentenceTransformer
        return SentenceTransformer("all-MiniLM-L6-v2")

    def embed(self, data: Union[str, List[str]]) -> np.ndarray:
        """Embed single or batch inputs."""
        if isinstance(data, str):
            data = [data]
        return np.array(self.model.encode(data, convert_to_numpy=True))
