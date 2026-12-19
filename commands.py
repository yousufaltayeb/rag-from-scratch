import os

from constants import BOOK_PATH, CHUNKS_PATH, VECTORS_PATH
from embed import embed_chunks
from generate import generate_answer
from ingest import ingest
from search import search

HELP = """/chunk [path]   split the book into chunks
/embed          turn the chunks into vectors
/help           show this list
/quit           exit"""


def reply(text: str, sources: list[str]) -> dict:
    return {"text": text, "sources": sources}


def chunk_command(path: str) -> dict:
    if path == "":
        path = BOOK_PATH
    if not os.path.isfile(path):
        return reply(f"File not found: {path}", [])
    chunks = ingest(path)
    return reply(f"Saved {len(chunks)} chunks to {CHUNKS_PATH}. Run /embed next.", [])


def embed_command() -> dict:
    if not os.path.exists(CHUNKS_PATH):
        return reply("No chunks yet. Run /chunk first.", [])
    vectors = embed_chunks()
    return reply(f"Saved {vectors.shape[0]} vectors of {vectors.shape[1]} numbers to {VECTORS_PATH}", [])


def ask(question: str) -> dict:
    if not os.path.exists(CHUNKS_PATH) or not os.path.exists(VECTORS_PATH):
        return reply("The book isn't ready. Run /chunk and then /embed.", [])
    chunks = search(question)
    answer = generate_answer(question, chunks)
    sources = []
    for chunk in chunks:
        stories = " / ".join(chunk["stories"])
        sources.append(f"{chunk['score']:.2f}  {stories}, line {chunk['line']}")
    return reply(answer, sources)


def handle(text: str) -> dict:
    if not text.startswith("/"):
        return ask(text)

    parts = text.split(maxsplit=1)
    command = parts[0]
    if command == "/chunk":
        path = ""
        if len(parts) > 1:
            path = parts[1]
        return chunk_command(path)
    if command == "/embed":
        return embed_command()
    if command == "/help":
        return reply(HELP, [])
    return reply(f"Unknown command: {command}. Try /help.", [])
