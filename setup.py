from setuptools import setup, find_packages

setup(
    name="cortex",
    version="0.1.0",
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
