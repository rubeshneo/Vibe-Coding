from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()

message = client.messages.create(
    model="claude-sonnet-4-0",
    max_tokens=100,
    messages=[
        {
            "role": "user",
            "content": "What is MCP?"
        }
    ]
)

print(message.content[0].text)