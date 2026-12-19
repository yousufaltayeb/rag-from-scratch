import json
import sys

import numpy as np
import torch

from constants import CHUNKS_PATH, THRESHOLD, TOP_K, VECTORS_PATH
from embed import model


def search(question: str) -> list[dict]:
    with open(CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    vectors = torch.tensor(np.load(VECTORS_PATH))
    question_vector = torch.tensor(model.encode(question))

    scores = torch.cosine_similarity(question_vector, vectors, dim=1)
    top = torch.topk(scores, TOP_K)

    results = []
    for i in range(TOP_K):
        score = top.values[i].item()
        row = top.indices[i].item()
        if score >= THRESHOLD:
            chunk = chunks[row]
            chunk["score"] = score
            results.append(chunk)
    return results


if __name__ == "__main__":
    results = search(sys.argv[1])
    print(f"Found {len(results)} chunks")
    for chunk in results:
        print(f"\n[{chunk['score']:.2f}] {chunk['stories']} line {chunk['line']}")
        print(chunk["text"])
