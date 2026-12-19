# RAG from scratch

This app answers questions about one book. It finds the parts of the book that are most related to a question. Then it gives those parts to a small language model, which writes the answer.

The goal of the project is to learn how retrieval-augmented generation (RAG) works. For this reason, the project does not use a vector database, a ready-made text splitter, or a search API. All models run on your computer, and no API key is necessary.

The included book is *The Adventures of Sherlock Holmes*, from Project Gutenberg.

## How it works

The app prepares the book one time:

1. **Chunk.** The app cuts the book into pieces of 500 characters. Each piece repeats the last 150 characters of the piece before it. The app saves the text, the story title, and the line number of each chunk in a JSON file.
2. **Embed.** The model `all-MiniLM-L6-v2` changes each chunk into a vector of 384 numbers. The app saves the vectors in a NumPy file. Row 63 of that file is the vector for chunk 63 in the JSON file.

The app does these steps for each question:

1. **Embed the question.** The app uses the same embedding model, because vectors from different models cannot be compared.
2. **Search.** PyTorch calculates the cosine similarity between the question and every chunk. This number shows how closely two vectors point in the same direction.
3. **Select.** The app keeps the 3 chunks with the highest scores. It removes a chunk if the score is less than 0.40.
4. **Build the prompt.** The prompt contains the system prompt, the question, and the chunks.
5. **Generate.** TinyLlama reads the prompt and writes the answer. If no chunk remains after the previous steps, the app does not call the model. It replies "The book doesn't say."

## Install

You need [uv](https://docs.astral.sh/uv/) for Python and [Bun](https://bun.sh/) for the terminal interface. The project was tested only on Linux.

1. Install the Python packages:

   ```bash
   uv sync
   ```

2. Download TinyLlama (783 MB) into the `models` folder:

   ```bash
   uvx hf download TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF tinyllama-1.1b-chat-v1.0.Q5_K_M.gguf --local-dir models
   ```

3. Install the packages for the interface:

   ```bash
   bun install --cwd ui
   ```

The embedding model (about 90 MB) downloads automatically when you start the app for the first time.

## Use

Start the app from the project folder:

```bash
bun run --cwd ui start
```

If you do not have Bun, use the plain Python version:

```bash
uv run python main.py
```

Type a question and press Enter. The app shows the answer, then the story, line number, and score of each chunk that it used.

| Command | Function |
|---|---|
| `/chunk [path]` | Cuts a text file into chunks. Without a path, it uses the Sherlock Holmes book. |
| `/embed` | Changes the chunks into vectors. |
| `/help` | Shows the commands. |
| `/quit` | Closes the app. |

Run `/chunk` first, and then run `/embed`. The `/chunk` command removes the old vectors, because they do not match the new chunks.

You can also run one step at a time:

```bash
uv run python ingest.py data/sherlock.txt
uv run python embed.py
uv run python search.py "What job did Hugh Boone do?"
```

## Settings

All settings are in `constants.py`. If you change `SIZE` or `OVERLAP`, run `/chunk` and `/embed` again.

| Setting | Value | Function |
|---|---|---|
| `SIZE` | 500 | Characters in each chunk |
| `OVERLAP` | 150 | Characters that two adjacent chunks share |
| `TOP_K` | 3 | Maximum number of chunks in the prompt |
| `THRESHOLD` | 0.40 | Minimum score for a chunk |
| `TEMPERATURE` | 0 | At 0, the model always selects the most probable next token |

The embedding model reads a maximum of 256 tokens and ignores the remaining text. In this book, chunks of 1,000 characters are sometimes longer than this limit.

## Files

| File | Function |
|---|---|
| `ingest.py` | Cuts the book into chunks |
| `embed.py` | Makes the vectors |
| `search.py` | Finds the best chunks for a question |
| `generate.py` | Builds the prompt and calls TinyLlama |
| `commands.py` | Connects the commands to the steps above |
| `main.py` | Plain Python interface |
| `bridge.py` | Connects the Python code to the terminal interface |
| `ui/main.ts` | Terminal interface, made with OpenTUI |
| `evals.md` | Test questions and results |

## Results and limits

[evals.md](evals.md) compares three groups of settings with eight questions. No group answers all the questions correctly.

- **TinyLlama is the weakest part.** For some questions, the search finds the correct text, but the model does not use it. Sometimes the model copies the chunks or invents an answer.
- **A high score does not mean that a chunk contains the answer.** Professor Moriarty is not in this book. A question about him still finds chunks with scores of about 0.44.
- **Fixed-size chunks can cut a sentence in two.** With an overlap of 100, one chunk stopped immediately before the name that answered the question.
- **The app cannot summarize the book.** The model reads only a few chunks for each question.

## Possible improvements

- End each chunk at the end of a sentence.
- Use a larger language model.
- Add more test questions, and change one setting at a time.

## About the book

The text comes from [Project Gutenberg, eBook 1661](https://www.gutenberg.org/ebooks/1661). The Project Gutenberg header and license text were removed from `data/sherlock.txt`.
