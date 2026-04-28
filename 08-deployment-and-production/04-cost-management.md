# Cost Management

## Why this matters
LLM APIs charge per token. A single user can trigger hundreds of API calls. Without cost awareness, a successful launch can quickly turn into a $10,000 bill. The best AI-first developers build cost efficiency in from the start — not as an afterthought. This also protects you from abuse and lets you price your product correctly.

---

## Core concepts

**Claude pricing (approximate — always check anthropic.com/pricing):**
| Model | Input | Output | Cache read |
|-------|-------|--------|------------|
| Opus 4.6 | $15/M tokens | $75/M tokens | $1.50/M tokens |
| Sonnet 4.6 | $3/M tokens | $15/M tokens | $0.30/M tokens |
| Haiku 4.5 | $0.80/M tokens | $4/M tokens | $0.08/M tokens |

**Cost per conversation (rough estimate, Sonnet):**
- 1000 input tokens + 500 output tokens = $0.003 + $0.0075 = ~$0.01/message
- 100 messages/user/month = ~$1/user/month
- At $10/month pricing → 90%+ margin if usage is typical

**Cost reduction strategies:**

**1. Use the right model:**
- Haiku is 4x cheaper than Sonnet — use it for simple tasks
- Route: classify the task first → use cheapest model that works
```ts
const model = isSimpleTask ? "claude-haiku-4-5-20251001" : "claude-sonnet-4-6";
```

**2. Prompt caching:**
- Cache system prompts and documents that repeat across requests
- Can reduce input token costs by 80-90% (see prompt-caching.md)

**3. Limit output tokens:**
- Set `max_tokens` to the minimum needed for each use case
- Don't let Claude write 2000 tokens when 200 would do
- Ask Claude to be concise in your system prompt

**4. Rate limiting per user:**
```ts
// Track requests per user per day
const userUsage = await getUserDailyUsage(userId);
if (userUsage.requests >= 50) {
  return Response.json({ error: "Daily limit reached" }, { status: 429 });
}
```

**5. Caching responses:**
- For identical inputs → cache the output
- Great for: FAQ bots, static content generation
- Use Redis or a database with a TTL

**6. Optimize context length:**
- Don't send the full conversation history every time
- Summarize old messages: "The user previously asked about X and you explained Y"
- Trim to the last N turns for simple chat

**Monitoring costs:**
- Anthropic console → Usage tab (daily/monthly breakdown)
- Log tokens per request → aggregate per user
- Set spending limits in Anthropic console

**Pricing your product:**
- Calculate your cost per active user at typical usage
- Price at 3-5x your cost minimum
- Offer limits on free tier (e.g., 20 messages/day free)

---

## What to learn / Resources

- **Anthropic pricing:** [anthropic.com/pricing](https://anthropic.com/pricing)
- **Token counter:** [platform.openai.com/tokenizer](https://platform.openai.com/tokenizer)

---

## Hands-on exercises

1. Calculate the monthly cost if 100 users each send 50 messages/day using Sonnet
2. Add per-user request tracking to your API route using a database
3. Implement a daily rate limit (e.g., 100 requests/user/day)
4. Add prompt caching to your largest system prompt — measure the cost difference
5. Build a model router: use Haiku for messages under 50 words, Sonnet for longer ones

---

## Checklist

- [ ] Know the approximate cost per message for each Claude model
- [ ] Implemented per-user rate limiting
- [ ] Prompt caching active on all repeated content
- [ ] Set a spending limit in Anthropic console
- [ ] Have a pricing strategy that covers costs with healthy margin
