import requests


OLLAMA_SERVER = "http://192.168.1.20:11434"
MODEL_NAME = "qwen2.5-coder:7b"


def ask_ai(prompt):

    url = f"{OLLAMA_SERVER}/api/generate"

    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        return result["response"]
    else:
        return f"Error: {response.status_code}"


while True:

    question = input("\nشما: ")

    if question.lower() in ["exit", "quit"]:
        break

    answer = ask_ai(question)

    print("\nQwen:")
    print(answer)