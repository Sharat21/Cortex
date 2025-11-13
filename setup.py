from setuptools import setup, find_packages

setup(
    name="cortex",
    version="0.1.0",
    author="Sharat Krishnan",
    description="Cortex: A universal, multimodal RAG backend framework.",
    author_email="sharatkrishnan@outlook.com",
    packages=find_packages(),
    install_requires=[
        "chromadb",
        "langchain",
        "torch",
        "transformers",
        "pillow",
        "opencv-python",
        "numpy",
        "tqdm",
        "requests",
    ],
    python_requires=">=3.9",
)
