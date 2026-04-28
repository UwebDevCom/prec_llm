# Structured Outputs

## Why this matters
LLMs produce text. Your application needs data. Getting Claude to reliably return JSON that matches a specific schema is a critical production skill. Without it, you write fragile parsing code that breaks when Claude decides to add a sentence before the JSON. With it, you can extract structured data from unstructured text, power dashboards, and build reliable AI pipelines.

---

## Core concepts

**The problem:**
```
// What you want:
{ "sentiment": "positive", "score": 0.92, "topics": ["pricing", "support"] }

// What Claude might return without guidance:
"Based on my analysis, the sentiment is positive with a score of 0.92..."
```

**Solution 1: Explicit JSON instruction (simplest)**
```ts
const response = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  system: "You are a data extraction API. Always respond with valid JSON only. No explanation, no markdown, no code blocks. Just raw JSON.",
  messages: [{
    role: "user",
    content: `Extract the sentiment from this review: "${review}". 
    Return: {"sentiment": "positive|negative|neutral", "score": 0-1, "topics": []}`
  }]
});

const data = JSON.parse(response.content[0].text);
```

**Solution 2: Prefill the assistant response**
Force Claude to start with `{` so it has no choice but to write JSON:
```ts
messages: [
  { role: "user", content: "Extract the data..." },
  { role: "assistant", content: "{" }  // ← prefill forces JSON start
]
```
Then prepend `{` when parsing: `JSON.parse("{" + response.content[0].text)`

**Solution 3: Tool use for structured data (most reliable)**
Define the schema as a tool — Claude *must* call it with valid arguments:
```ts
const tools = [{
  name: "extract_sentiment",
  description: "Extract sentiment data from text",
  input_schema: {
    type: "object",
    properties: {
      sentiment: { type: "string", enum: ["positive", "negative", "neutral"] },
      score: { type: "number", minimum: 0, maximum: 1 },
      topics: { type: "array", items: { type: "string" } }
    },
    required: ["sentiment", "score", "topics"]
  }
}];

// Claude will always call this tool with valid structured data
```

**Zod for validation (TypeScript):**
```ts
import { z } from "zod";

const SentimentSchema = z.object({
  sentiment: z.enum(["positive", "negative", "neutral"]),
  score: z.number().min(0).max(1),
  topics: z.array(z.string())
});

const data = SentimentSchema.parse(JSON.parse(response.content[0].text));
// throws if invalid — catches bad AI output early
```

**When each approach works best:**
| Approach | Reliability | Use when |
|----------|-------------|----------|
| JSON instruction | Good | Simple schemas, quick prototypes |
| Prefilling | Better | When you can't use tool use |
| Tool use | Best | Production, complex schemas |

---

## What to learn / Resources

- **Zod docs:** [zod.dev](https://zod.dev) — the standard TypeScript validation library
- **Anthropic tool use docs:** (see tool-use.md) — tool use doubles as structured output

---

## Hands-on exercises

1. Build an email parser: given a raw email string, extract `{sender, subject, priority, summary}`
2. Build a resume parser: extract structured data from a plain text resume
3. Use tool use to force Claude to return a specific schema — test it with 10 varied inputs
4. Add Zod validation to catch malformed AI output before it crashes your app
5. Build a batch processing script: process 50 reviews, extract sentiment, save to CSV

---

## Checklist

- [ ] Can reliably extract JSON from Claude with 3 different techniques
- [ ] Have used Zod to validate AI output
- [ ] Built at least one "data extraction pipeline" using structured outputs
- [ ] Know which technique to use for production vs prototypes
- [ ] Handle JSON parse errors gracefully (try/catch, fallback)
