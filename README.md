# AI Python Learning

A versioned series: each folder is one step in building an AI chat program in Python. It runs on a free, local AI model ([Ollama](https://ollama.com) + `llama3.2`), so there's no API key and no cost.

Each version has its own write-up covering what it does, what broke, and what I learned.

> Built while learning, with AI assistance: I directed it, ran it, debugged it, and wrote down what I learned. Later versions are typed by me and show my name in the history.

| Version | What it does | Status |
|---|---|---|
| [v1-one-shot](v1-one-shot/) | Sends one question to the AI and prints one answer | Done |
| v2-chatbot | Back-and-forth chat that keeps going until you quit | Next |

## Run any version

1. Install [Ollama](https://ollama.com), open it, then run `ollama pull llama3.2`
2. `python3 -m pip install openai`
3. `cd` into the version's folder and run `python3 chat.py`
