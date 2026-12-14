# v1: One-Shot AI Script

Sends one question to an AI model, prints the answer, and stops.

Based on the Harvard CS50 lecture example, which uses OpenAI's paid API. I rebuilt it to run on a **free local model** through Ollama instead.

## How it works

Think of it like texting someone:

- `client` is the phone, pointed at the AI on my own Mac (`localhost`)
- `messages` is the text I send
- `create(...)` is the send button
- `response` is the reply that comes back
- `print(...)` shows the reply on screen

## What broke and how I fixed it

| Problem | Cause | Fix |
|---|---|---|
| `No module named 'openai'` | `pip3` installed the library into a different copy of Python | Install with `python3 -m pip install openai` so it goes into the same Python that runs the file |
| `can't open file ... chat.py` | The terminal was in a different folder (my microcontroller's drive) | `cd` into the project folder first |
| The play button in VS Code failed | VS Code was using another Python interpreter | Run from the terminal with `python3 chat.py`, or pick the right interpreter in VS Code |

## What I learned

- **API**: the set of rules two programs use to talk to each other. My script sends a message in the exact format the AI expects, and gets a reply in a format the script can read.
- **Save before running**: Python runs the saved file, not what's on screen.
- **A script runs top to bottom once, then stops.** That's why v1 answers one question only. A chat needs a loop, plus memory of the conversation, which comes in v2.
- **One-shot isn't worse, just different.** Many real AI tools work one-shot behind the scenes: give the AI one task, take the answer, move on.
