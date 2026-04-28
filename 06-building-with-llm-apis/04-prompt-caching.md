# Prompt Caching

## Why this matters
As you build real AI products, cost and latency become major concerns. Prompt caching is Anthropic's feature that lets you reuse the processing of large, repeated prompts — reducing cost by up to 90% and latency by up to 85% for cached content. If you have a large system prompt, a long document, or reference material that you send with every request, caching is mandatory for a production-quality product.

---

## Core concepts

**What gets cached:**
- System prompts
- Tool definitions
- Large documents or reference material included in every request
- Anything at the *beginning* of your messages that stays constant

**How to enable it:**
Add `"cache_control": {"type": "ephemeral"}` to the content blocks you want cached:

```ts
const response = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  system: [
    {
      type: "text",
      text: "You are an expert coding assistant. Here is the full project documentation:\n\n[...10,000 words of docs...]",
      cache_control: { type: "ephemeral" }  // ← cache this
    }
  ],
  messages: [
    { role: "user", content: "How do I use the auth module?" }
  ]
});
```

**Cache rules:**
- Cache TTL: 5 minutes (resets on each cache hit)
- Minimum cacheable size: 1024 tokens
- Cache key: the exact content of the cached block — any change = cache miss
- Cached writes cost 25% more than normal; cache reads cost 10% of normal

**Reading cache stats:**
```ts
console.log(response.usage);
// {
//   input_tokens: 10,         ← non-cached tokens (cheap)
//   cache_read_input_tokens: 8500,  ← tokens read from cache (very cheap)
//   cache_creation_input_tokens: 0, ← tokens written to cache (slightly expensive)
//   output_tokens: 200
// }
```

**Best practices:**
- Put static content first (system prompt, documents) — dynamic content last
- Use caching whenever your prompt has >1000 tokens of repeated content
- Don't change cached content between requests — defeats the purpose
- Monitor `cache_read_input_tokens` to confirm caching is working

**When caching pays off:**
- Large system prompts (>1000 tokens)
- Reference documents included in every request
- Tool definitions for complex agents
- Few-shot examples that don't change

---

## What to learn / Resources

- **Anthropic caching docs:** [docs.anthropic.com/en/docs/build-with-claude/prompt-caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- **Pricing:** [anthropic.com/pricing](https://anthropic.com/pricing) — see the cached token prices

---

## Hands-on exercises

1. Take an existing Claude API call with a large system prompt — add `cache_control` to it
2. Make 3 consecutive requests with the same cached content — inspect `usage` to confirm cache hits
3. Calculate the cost savings: if you make 1000 requests/day with a 5000-token system prompt, how much does caching save?
4. Build a document Q&A app that caches the document — compare latency with and without caching
5. Log cache hit rate as a metric in your app

---

## Checklist

- [ ] Have successfully added `cache_control` to a real API call
- [ ] Can read `response.usage` and interpret cache hit/miss stats
- [ ] Know the minimum token size for caching
- [ ] Calculated cost savings from caching in a hypothetical production app
- [ ] Know the 5-minute TTL and how to keep cache warm
