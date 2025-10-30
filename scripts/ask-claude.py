#!/usr/bin/env python3
"""Universal Claude caller - works from ANY AI terminal (Gemini, ChatGPT, etc.)"""

import sys
import json
import os
import urllib.request

# Get API key from environment variable
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")

if not ANTHROPIC_API_KEY:
    print("Error: ANTHROPIC_API_KEY environment variable not set")
    print("Set it with: export ANTHROPIC_API_KEY='your-key-here'")
    sys.exit(1)

def ask_claude(prompt):
    url = "https://api.anthropic.com/v1/messages"

    payload = {
        "model": "claude-sonnet-4-5-20250929",
        "max_tokens": 1024,
        "messages": [{"role": "user", "content": prompt}]
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'x-api-key': ANTHROPIC_API_KEY,
            'anthropic-version': '2023-06-01',
            'content-type': 'application/json'
        }
    )

    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
            return data['content'][0]['text']
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ask-claude 'your question here'")
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])
    response = ask_claude(prompt)
    print(response)
