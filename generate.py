from llama_cpp import Llama

from constants import CONTEXT_SIZE, LLM_PATH, MAX_TOKENS, NO_ANSWER, SYSTEM_PROMPT, TEMPERATURE

llm = Llama(model_path=LLM_PATH, n_ctx=CONTEXT_SIZE, verbose=False)


def build_prompt(question: str, chunks: list[dict]) -> str:
    documents = ""
    for chunk in chunks:
        documents += chunk["text"] + "\n\n"

    return (
        f"<|system|>\n{SYSTEM_PROMPT}</s>\n"
        f"<|user|>\nQuestion: {question}\n\nDocuments:\n{documents.strip()}</s>\n"
        f"<|assistant|>\n"
    )


def generate_answer(question: str, chunks: list[dict]) -> str:
    if len(chunks) == 0:
        return NO_ANSWER

    prompt = build_prompt(question, chunks)
    out = llm(
        prompt,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        stop=["</s>", "<|user|>"],
        echo=False,
    )
    return out["choices"][0]["text"].strip()
