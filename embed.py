import json

import numpy as np
from sentence_transformers import SentenceTransformer

from constants import CHUNKS_PATH, EMBED_MODEL, VECTORS_PATH

model = SentenceTransformer(EMBED_MODEL)


def embed_chunks() -> np.ndarray:
    with open(CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    texts = []
    for chunk in chunks:
        texts.append(chunk["text"])
    vectors = model.encode(texts)
    np.save(VECTORS_PATH, vectors)
    return vectors


if __name__ == "__main__":
    vectors = embed_chunks()
    print(f"Saved {vectors.shape} vectors to {VECTORS_PATH}")
