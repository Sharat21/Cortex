class PineconeConnector:
    def __init__(self, index):
        self.index = index

    def search(self, query, top_k=5):
        return self.index.query(vector=query, top_k=top_k)
