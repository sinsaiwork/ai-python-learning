from openai import OpenAI

# Connect to the free AI model running on this computer (Ollama), not a paid online service
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# Send one question to the AI; the reply is stored in "response"
response = client.chat.completions.create(
    model="llama3.2",
    messages=[{"role": "user", "content": "In one sentence, what is CS50?"}]
)

# Pull the answer text out of the reply and show it
print(response.choices[0].message.content)
