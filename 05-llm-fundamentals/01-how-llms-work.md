# How LLMs Work

## Why this matters
You don't need a PhD in machine learning to build AI products. But you do need a mental model of how LLMs work — what they're good at, what they're bad at, and why. This lets you design prompts that work, debug unexpected behavior, and explain your product to users. Building on tools you don't understand leads to brittle products and blind debugging.

---

## Core concepts

**What an LLM actually is:**
- A large neural network trained to predict the next word (token) given the previous ones
- Trained on massive amounts of text from the internet, books, and code
- It learns statistical patterns — not rules, not logic, not facts — patterns

**Tokens:**
- Text is split into "tokens" — roughly 3-4 characters each
- "Hello world" = ~2 tokens. "Anthropomorphism" = ~4 tokens.
- Pricing and limits are measured in tokens
- ~1000 tokens ≈ ~750 words

**Context window:**
- Everything the model can "see" at once — the conversation history + your current message
- Claude's context window: up to 200,000 tokens (~150,000 words)
- When context fills up, the model can't remember earlier parts of the conversation

**Temperature:**
- Controls randomness in the output
- `0.0` = deterministic (same input → same output)
- `1.0` = more creative/random
- For code: use low temperature. For creative writing: use higher.

**Why LLMs hallucinate:**
- They don't "know" facts — they predict likely-sounding text
- If a likely-sounding answer happens to be wrong, they'll say it confidently
- Mitigation: give them the facts in the prompt (RAG), ask them to say "I don't know"

**What LLMs are good at:**
- Writing and summarizing text
- Generating and explaining code
- Following instructions given in natural language
- Pattern matching and transformation

**What LLMs are bad at:**
- Precise arithmetic (they predict tokens, not compute)
- Real-time information (training has a cutoff date)
- Guaranteed accuracy — always verify critical facts
- Counting characters or tokens precisely

---

## What to learn / Resources

- **Visual explanation:** Search "3blue1brown transformers" on YouTube — the best intuitive explanation (~1 hour)
- **Anthropic's model overview:** [docs.anthropic.com/en/docs/about-claude/models](https://docs.anthropic.com/en/docs/about-claude/models)
- **Token counter:** [platform.openai.com/tokenizer](https://platform.openai.com/tokenizer) — paste text to see token count

---

## Hands-on exercises

1. Open Claude and ask it to count the letters in "strawberry" — observe the hallucination, understand why
2. Paste a paragraph into the token counter — get a sense of what 1000 tokens looks like
3. Ask the same question to Claude at temperature 0 (deterministic) — ask it multiple times. Note consistency.
4. Ask Claude to explain its own limitations — it's surprisingly self-aware
5. Test a hallucination: ask Claude about a very niche topic, then verify the facts independently

---

## Checklist

- [ ] Can explain tokens and why they matter for pricing/limits
- [ ] Understand what a context window is and how it affects conversation
- [ ] Know why LLMs hallucinate and can explain it simply
- [ ] Understand what temperature does
- [ ] Know the 3 things LLMs are reliably bad at
