import json
import os
import re
import sys

from constants import CHUNKS_PATH, OVERLAP, SIZE, VECTORS_PATH

STORY_TITLE = re.compile(r"^[IVX]+\. (.+)$", re.MULTILINE)


def find_stories(text: str, start: int, end: int) -> list[str]:
    titles = list(STORY_TITLE.finditer(text))
    stories = []
    for i, title in enumerate(titles):
        story_start = title.start()
        if i + 1 < len(titles):
            story_end = titles[i + 1].start()
        else:
            story_end = len(text)
        if story_start < end and story_end > start:
            stories.append(title.group(1))
    return stories


def chunk_book(text: str, size: int, overlap: int) -> list[dict]:
    if not 0 <= overlap < size:
        raise ValueError("overlap must be at least 0 and smaller than size")

    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append({
            "id": len(chunks),
            "text": text[start:end],
            "stories": find_stories(text, start, end),
            "line": text.count("\n", 0, start) + 1,
        })
        if end >= len(text):
            break
        start += size - overlap
    return chunks


def ingest(book_path: str) -> list[dict]:
    with open(book_path, encoding="utf-8") as f:
        text = f.read()
    chunks = chunk_book(text, SIZE, OVERLAP)
    with open(CHUNKS_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)
    if os.path.exists(VECTORS_PATH):
        os.remove(VECTORS_PATH)
    return chunks


if __name__ == "__main__":
    chunks = ingest(sys.argv[1])
    print(f"Saved {len(chunks)} chunks to {CHUNKS_PATH}")
