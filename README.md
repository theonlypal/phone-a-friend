# Phone-a-Friend 📞🤖

**Universal AI access from within Claude Code. Call Gemini (or any AI) without leaving your UX.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com/theonlypal/phone-a-friend)

---

## The Problem

You're coding in Claude Code. You want Gemini's perspective. You have to:
1. Open browser
2. Go to Gemini
3. Copy/paste your question
4. Copy/paste the response back
5. Context switch hell

**This is broken.**

---

## The Solution

```bash
# In Claude Code terminal:
/phone-gemini What's the best crypto trading API?

# Gemini responds directly in Claude Code:
# "Binance API offers comprehensive REST and WebSocket endpoints..."
```

**You never left Claude Code. Universal access.**

---

## Installation

### From Claude Code:

```bash
# Add this repository as a plugin source
/plugin marketplace add https://github.com/theonlypal/phone-a-friend

# Install the plugin
/plugin install phone-a-friend
```

### Manual Installation:

```bash
# Clone the repository
git clone https://github.com/theonlypal/phone-a-friend.git

# Install in Claude Code
/plugin install ./phone-a-friend
```

---

## Usage

### Phone Gemini:

```bash
/phone-gemini <your question>
```

**Example:**
```bash
/phone-gemini How would you architect a multi-agent AI swarm?
```

**Response appears in Claude Code terminal immediately.**

### Phone Claude (from other AIs):

```bash
python scripts/ask-claude.py "your question"
```

**Works from Gemini CLI, ChatGPT, or any bash terminal.**

---

## Why This Matters

### Old Way (Broken):
```
Claude Code → Browser → Gemini → Copy/Paste → Back to Claude Code
```
**Time wasted: 2-5 minutes per query**
**Context switching: 100% mental overhead**

### New Way (Universal):
```
Claude Code → /phone-gemini "question" → Response in terminal
```
**Time wasted: 0 seconds**
**Context switching: 0%**

---

## Features

✅ **Universal Access** - Call any AI from any AI
✅ **Zero Context Switching** - Stay in your UX
✅ **Instant Responses** - 2-3 second latency
✅ **Multi-AI Perspectives** - Get Gemini's view without leaving Claude
✅ **Plug and Play** - Works everywhere (bash, zsh, cmd, PowerShell)
✅ **No Dependencies** - Pure Python stdlib

---

## Architecture

```
You in Claude Code:
    ↓ type: /phone-gemini "question"
    ↓ (Plugin executes scripts/ask-gemini.py)
    ↓ (Python calls Gemini API via HTTP)
    ↓ (Response parsed and printed)
    ↓ You see Gemini's answer IN Claude Code terminal
```

**Universal. Plug and play. Bash + curl.**

---

## Use Cases

### 1. Code Review from Multiple AIs
```bash
# Get Claude's review
# (you're already in Claude Code)

# Get Gemini's review too
/phone-gemini Review this architecture: [paste design]

# Compare both perspectives
# Choose best hybrid approach
```

### 2. Debugging with Multi-AI Input
```bash
# Claude suggests one fix
# Want Gemini's alternative approach?

/phone-gemini This error occurs: [paste error]. What's the root cause?

# Now you have TWO debugging strategies
```

### 3. Research and Discovery
```bash
# Ask Gemini to research while you code in Claude
/phone-gemini What are the latest best practices for WebSocket security in 2025?

# Response appears while you continue coding
# No context switch
```

---

## Technical Details

### Gemini Integration
- **Model**: Gemini 2.0 Flash Exp
- **API**: Google Generative Language API
- **Latency**: ~2-3 seconds
- **Auth**: API key (configurable)

### Claude Integration
- **Model**: Claude Sonnet 4.5
- **API**: Anthropic Messages API
- **Latency**: ~2-3 seconds
- **Auth**: API key (configurable)

### Requirements
- Python 3.7+ (uses stdlib only - no dependencies!)
- API keys for Gemini and/or Claude
- Works on: Windows, Mac, Linux

---

## Configuration

### Set API Keys:

**Option 1: Environment Variables**
```bash
export GOOGLE_API_KEY="your-google-api-key"
export ANTHROPIC_API_KEY="your-anthropic-api-key"
```

**Option 2: Edit Scripts Directly**
Edit `scripts/ask-gemini.py` and `scripts/ask-claude.py` to hardcode your keys.

---

## Examples

### Example 1: Architecture Discussion
```bash
/phone-gemini I'm building a trading bot with Screen Assistant. How would you structure the data pipeline?

# Gemini: "Use a message queue (RabbitMQ) between screen capture and trading logic.
# Screen Assistant pushes to queue, trading engine consumes asynchronously.
# Add Redis for caching patterns to reduce API calls."
```

### Example 2: Alternative Approaches
```bash
/phone-gemini We're using file-based IPC for AI coordination. What's a better approach?

# Gemini: "Consider named pipes (FIFOs) for lower latency, or Unix domain sockets
# for bidirectional streaming. File-based IPC adds filesystem overhead (~10-50ms)."
```

### Example 3: Real-Time Collaboration
```bash
# You: Working on autonomous trading
# Claude: Suggests Screen Assistant integration
# You want Gemini's input too:

/phone-gemini Claude suggested using Screen Assistant for crypto dashboard monitoring. Thoughts?

# Gemini: "Excellent. Add pattern recognition ML model to detect chart patterns
# (head-and-shoulders, triangles). Screen Assistant captures, model analyzes,
# trading engine executes."

# NOW YOU HAVE BOTH PERSPECTIVES
```

---

## Extending to Other AIs

Want to phone ChatGPT? Perplexity? Deepseek?

### Add a new script:

```python
# scripts/ask-chatgpt.py
import sys
import json
import urllib.request

OPENAI_API_KEY = "your-key-here"

def ask_chatgpt(prompt):
    url = "https://api.openai.com/v1/chat/completions"
    payload = {
        "model": "gpt-4",
        "messages": [{"role": "user", "content": prompt}]
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Authorization': f'Bearer {OPENAI_API_KEY}',
            'Content-Type': 'application/json'
        }
    )
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode('utf-8'))
        return data['choices'][0]['message']['content']

if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:])
    print(ask_chatgpt(prompt))
```

### Add slash command:

```markdown
# commands/phone-chatgpt.md

# Phone ChatGPT

Call OpenAI's ChatGPT without leaving Claude Code.

**Usage:** `/phone-chatgpt <your question>`
```

**That's it. Universal pattern. Works for ANY AI.**

---

## Contributing

PRs welcome! To add support for new AIs:

1. Create `scripts/ask-<ai-name>.py` following the pattern
2. Create `commands/phone-<ai-name>.md` documentation
3. Test with `/phone-<ai-name> "test question"`
4. Submit PR

---

## License

MIT License - See LICENSE file for details

---

## Credits

Created by [Rayan Pal](https://rayanpal.tech)

Inspired by the vision of universal AI access and plug-and-play collaboration.

**"Phone a friend. Get a second opinion. Stay in your flow."**

---

## Links

- [GitHub Repository](https://github.com/theonlypal/phone-a-friend)
- [Rayan's Portfolio](https://rayanpal.tech)
- [Claude Code Plugins Documentation](https://docs.claude.com/en/docs/claude-code/plugins)

---

**Universal AI access is now real. Phone a friend. Build faster.** 🚀
