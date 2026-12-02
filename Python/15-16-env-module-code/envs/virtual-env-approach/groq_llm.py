import os
from dotenv import load_dotenv
load_dotenv()
from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Explain the importance of fast language models",
        }
    ],
    model="qwen/qwen3.8-27b",
)

print(chat_completion.choices[0].message.content)

# models=client.models.list()
# for model in models.data:
#     print(model.id)