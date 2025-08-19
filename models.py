import requests, os
from openai import OpenAI

USE_LOCAL = True  # change to False to use API

def ask_model(user_query, sample_data):
    if USE_LOCAL:
        # Call Qwen locally via Ollama
        r = requests.post("http://localhost:11434/api/chat", json={
            "model": "qwen:14b",
            "messages": [{"role": "user", "content": f"User Query: {user_query}\nSample Data: {sample_data}\nGive JSON instructions for analysis."}]
        })
        return r.json()["message"]["content"]

    else:
        # Example: OpenAI / Perplexity API
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        resp = client.chat.completions.create(
            model="gpt-4.1",
            messages=[
                {"role": "system", "content": "You are a data analyst. Respond in JSON with chart_type, columns, and summary."},
                {"role": "user", "content": f"Query: {user_query}\nSample: {sample_data}"}
            ]
        )
        return resp.choices[0].message.content
