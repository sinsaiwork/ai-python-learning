from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
history=[]

while True:
    question = input("You: ")
    history.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model="llama3.2",
        messages=history
    )

    print(response.choices[0].message.content)
    history.append({"role": "assistant", "content": response.choices[0].message.content})