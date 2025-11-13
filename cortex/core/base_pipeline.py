from cortex.core.retriever import Retriever
from cortex.core.embedder import Embedder
from cortex.core.multimodal_router import MultiModalRouter

class CortexPipeline:
    """
    Central Cortex RAG pipeline — handles ingestion, retrieval, and generation
    for multiple modalities (text, image, video).
    """

    def __init__(self, project_name: str, knowledge_connector=None):
        self.project_name = project_name
        self.embedder = Embedder()
        self.retriever = Retriever(project_name, knowledge_connector)
        self.router = MultiModalRouter(self.embedder, self.retriever)

    def ingest(self, data, modality="text"):
        """Add data into the RAG store."""
        return self.router.ingest(data, modality)

    def query(self, query_text, modality="text"):
        """Query the Cortex system."""
        return self.router.query(query_text, modality)
