BOOK_PATH = "data/sherlock.txt"
CHUNKS_PATH = "data/chunks.json"
VECTORS_PATH = "data/embeddings.npy"

SIZE = 500
OVERLAP = 150

EMBED_MODEL = "all-MiniLM-L6-v2"

TOP_K = 3
THRESHOLD = 0.40

LLM_PATH = "models/tinyllama-1.1b-chat-v1.0.Q5_K_M.gguf"
CONTEXT_SIZE = 2048
MAX_TOKENS = 200
TEMPERATURE = 0

NO_ANSWER = "The book doesn't say."
SYSTEM_PROMPT = (
    "You are a helpful assistant that answers questions about a book. "
    "Answer using only the documents provided. "
    "Keep your answer to one or two sentences, in your own words. "
    'If the documents do not contain the answer, say "The book doesn\'t say."'
)
