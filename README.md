# Local AI Agent (RAG) 🔎🍕

**Local AI Agent (RAG)** is a small retrieval-augmented generator example that answers questions about restaurant reviews using local embeddings and a local LLM.

---

## ⚡ Quick overview

- Uses the reviews dataset `realistic_restaurant_reviews.csv` as the data source.
- Builds (and persists) a Chroma vector store at `./chrome_langchain_db` and uses `OllamaEmbeddings` for embeddings.
- Uses `OllamaLLM` to answer questions by retrieving the top-k reviews and passing them to a prompt template in `main.py`.

---

## ✅ Features

- Local retrieval with Chroma
- Local embedding and LLM via Ollama
- Simple CLI loop in `main.py` for asking questions interactively

---

## 🔧 Prerequisites

- Python >= 3.13
- Ollama installed and running locally (required for `langchain-ollama` operations)
- git (optional)

Note: The project uses the dependencies listed in `pyproject.toml` (e.g. `langchain`, `langchain-chroma`, `langchain-ollama`, `pandas`).

---

## 🧰 Installation

1. Create and activate a virtual environment (Windows example):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
```

2. Install dependencies (from the project root):

```bash
# Using pip + pyproject.toml
pip install -e .
```

(Or install the packages listed in `pyproject.toml` manually if you prefer.)

---

## ▶️ Usage

From the project root run:

```bash
python main.py
```

This starts an interactive CLI loop. Type a question about the restaurant or reviews and press Enter. Type `q` to quit.

Example session:

```
Enter your question (q to quit): What are common complaints in the reviews?

<AI response summarizing retrieved reviews>
```

---

## 📁 Data & Vector DB

- Source CSV: `realistic_restaurant_reviews.csv` — expected columns used in `vector.py`: `Title`, `Review`, `Rating`, `Date`.
- Vector store location: `./chrome_langchain_db` (Chroma will be initialized automatically on first run).
- To force re-indexing, delete the `chrome_langchain_db` directory and re-run `python main.py`.

---

## ⚠️ Troubleshooting

- If you get errors connecting to Ollama, ensure Ollama is installed and the Ollama service is running locally.
- If there are missing models, either change the model names in `main.py` / `vector.py` or install the model locally via Ollama.
- If the vector store contains stale data, remove `./chrome_langchain_db` and re-run to rebuild it.

---

## 🧩 Development notes

- Primary files:
  - `main.py` — interactive prompt that queries the retriever and invokes the LLM
  - `vector.py` — builds/loads the Chroma vector store and exposes `retriever`
- Tests: None included — contributions welcome.

---

## Contributing

Contributions are welcome. Please open issues or PRs describing the change you'd like to make.

---

## License

No license has been specified. Add a `LICENSE` file if you plan to publish or share this project.


