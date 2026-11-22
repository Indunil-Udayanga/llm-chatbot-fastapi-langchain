from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-5-nano",
    max_tokens=50,
    n=1,
    temperature=0,
    messages=[
        {"role": "user", "content": "hello"}
    ]
)

print(response.choices[0].message.content)