# Claude API Basics

## Why this matters
The Claude API is how you put Claude's intelligence into your own products. Every AI app you build — a chatbot, a coding assistant, a document summarizer — is powered by calls to an LLM API. Mastering the Claude API is the most direct path to building AI products. It's also excellent to learn first because Anthropic's SDK is clean, well-documented, and the model is world-class.

---

## Core concepts

**The Messages API:**
The core of the Claude API. You send an array of messages (conversation history) and get a response.

```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

const response = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [
    { role: "user", content: "Explain what an API is in one sentence." }
  ]
});

console.log(response.content[0].text);
```

**Key parameters:**
- `model` — which Claude to use (Opus 4.6 = most powerful, Sonnet 4.6 = balanced, Haiku 4.5 = fastest/cheapest)
- `max_tokens` — maximum response length
- `messages` — the conversation (array of `{role, content}` objects)
- `system` — system prompt (instructions for Claude's behavior)
- `temperature` — randomness (0.0–1.0)

**Models (as of 2026):**
| Model | Best for | Cost |
|-------|----------|------|
| `claude-opus-4-6` | Complex reasoning, best quality | Highest |
| `claude-sonnet-4-6` | Balanced quality + speed | Medium |
| `claude-haiku-4-5-20251001` | Fast, cheap, simple tasks | Lowest |

**Conversation history:**
To have a multi-turn conversation, include all previous messages:
```ts
const messages = [
  { role: "user", content: "What is 2+2?" },
  { role: "assistant", content: "4" },
  { role: "user", content: "Multiply that by 10" }
];
```

**Streaming:**
For real-time output (like ChatGPT's typing effect):
```ts
const stream = await client.messages.stream({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [{ role: "user", content: "Write a haiku" }]
});

for await (const chunk of stream) {
  process.stdout.write(chunk.delta?.text ?? "");
}
```

**Error handling:**
- `AuthenticationError` — bad API key
- `RateLimitError` — too many requests
- `APIError` — catch all, check `.status` and `.message`

---

## What to learn / Resources

- **Anthropic SDK docs:** [docs.anthropic.com/en/api/getting-started](https://docs.anthropic.com/en/api/getting-started)
- **SDK reference:** [github.com/anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python) (Python) / `@anthropic-ai/sdk` (Node.js)
- **Get an API key:** [console.anthropic.com](https://console.anthropic.com) — free credits to start

---

## Hands-on exercises

1. Install the SDK: `npm install @anthropic-ai/sdk` — make your first API call from a Node.js script
2. Build a multi-turn CLI chatbot: keep conversation history in an array, loop until user types "exit"
3. Add a system prompt that makes Claude respond only in pirate speak — test it
4. Implement streaming output: print tokens to the terminal as they arrive
5. Build a Next.js API route that takes a `message` from the request body and returns Claude's response

---

## Checklist

- [ ] Have an Anthropic API key and have made a successful API call
- [ ] Understand the `messages` array format (roles, content)
- [ ] Know when to use Opus vs Sonnet vs Haiku
- [ ] Built a multi-turn chatbot using conversation history
- [ ] Implemented streaming in at least one project
