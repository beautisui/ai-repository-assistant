import anthropic
import os
from anthropic import omit

# Create Claude client
# The gateway at ANTHROPIC_BASE_URL rejects the anthropic-version header, so omit it.
client = anthropic.Anthropic(
    base_url=os.environ["ANTHROPIC_BASE_URL"],
    auth_token=os.environ["ANTHROPIC_AUTH_TOKEN"],
    default_headers={"anthropic-version": omit},
)


# Send a message to Claude
response = client.messages.create(
    model=os.environ["ANTHROPIC_MODEL"],
    max_tokens=150,
    messages=[
        {
            "role": "user",
            "content": "Explain what an AI agent is in simple terms."
        }
    ]
)

# Print Claude's response
print(response.content[0].text)