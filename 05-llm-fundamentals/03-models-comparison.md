# Model Comparison

## Why this matters
Not all AI models are the same — and choosing the wrong one for a task costs you money, speed, or quality. Knowing when to use Claude Opus vs Sonnet vs Haiku, and when to consider other providers, is a practical skill that affects every AI product you build. You'll also need to explain tradeoffs to stakeholders.

---

## Core concepts

**The Claude family (Anthropic):**

| Model | Speed | Cost | Best for |
|-------|-------|------|----------|
| **Claude Opus 4.6** | Slowest | Highest | Complex reasoning, long documents, research tasks |
| **Claude Sonnet 4.6** | Balanced | Medium | Most production use cases — the default choice |
| **Claude Haiku 4.5** | Fastest | Lowest | Simple tasks, high-volume, real-time needs |

**Claude's strengths:**
- Long context (200K tokens) — can read entire codebases or books
- Strong instruction following — does what you ask reliably
- Excellent code generation and analysis
- Low hallucination rates on factual tasks (still not zero)
- Best-in-class safety alignment

**GPT-4o / o3 (OpenAI):**
- Strong performance on most benchmarks
- `gpt-4o` is good for multimodal tasks (images + text)
- `o3` / `o1` excel at math and logic reasoning
- Large ecosystem, widely used

**Gemini 2.0 (Google):**
- Very long context window (1M+ tokens)
- Fast and cheap on simpler tasks
- Good multimodal support (video, audio, images)

**When to use which:**
| Situation | Recommendation |
|-----------|---------------|
| Default AI chat feature | Claude Sonnet 4.6 |
| High-volume, real-time autocomplete | Claude Haiku 4.5 |
| Complex analysis, summarizing books | Claude Opus 4.6 |
| Processing images + text | GPT-4o or Claude |
| Math/logic-heavy tasks | Claude or OpenAI o3 |
| Ultra-long documents (>200K tokens) | Gemini 2.0 |

**Benchmarks vs real-world:**
- Benchmark scores are useful guides, not absolute truth
- Always test models on *your specific task* before choosing
- A model that scores lower on general benchmarks may outperform on your specific use case

**Cost-awareness:**
- Track token usage in development — costs add up
- Use cheaper models in dev/test, switch to better models in prod if needed
- Batch processing is cheaper than real-time for non-urgent tasks

---

## What to learn / Resources

- **Model pricing:** [anthropic.com/pricing](https://anthropic.com/pricing) and [openai.com/pricing](https://openai.com/pricing)
- **Live benchmarks:** [lmsys.org/blog/2023-05-03-arena](https://lmsys.chatbot-arena.com) — community-driven model comparisons
- **Anthropic model docs:** [docs.anthropic.com/en/docs/about-claude/models](https://docs.anthropic.com/en/docs/about-claude/models)

---

## Hands-on exercises

1. Run the same complex prompt through Opus, Sonnet, and Haiku — compare quality and speed
2. Find the current pricing for 1M tokens for each Claude model — calculate the cost of a typical conversation
3. Build a routing function: use Haiku for short messages, Sonnet for medium, Opus for complex
4. Test Claude vs GPT-4o on a coding task you care about — pick the better one for that task

---

## Checklist

- [ ] Know the three Claude models and when to use each
- [ ] Can estimate the cost of an AI feature before building it
- [ ] Tested at least two different models on the same task
- [ ] Understand why benchmarks don't tell the whole story
