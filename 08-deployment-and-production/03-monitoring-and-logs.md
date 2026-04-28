# Monitoring & Logs

## Why this matters
You can't fix what you can't see. In production, things break silently — AI responses fail, API keys run out, latency spikes at 2am. Monitoring tells you when something is wrong before users complain. Logs tell you what happened so you can fix it. Skipping monitoring is like flying blind — fine until it isn't.

---

## Core concepts

**The three pillars of observability:**
- **Logs** — what happened (events, errors, request details)
- **Metrics** — how much / how fast (response time, error rate, token usage)
- **Traces** — where time was spent (which function, which API call)

**What to log in an AI app:**
```ts
// Log every AI request
console.log({
  event: "ai_request",
  userId: userId,
  model: "claude-sonnet-4-6",
  inputTokens: response.usage.input_tokens,
  outputTokens: response.usage.output_tokens,
  cacheReadTokens: response.usage.cache_read_input_tokens,
  latencyMs: Date.now() - startTime,
  success: true
});

// Log errors
console.error({
  event: "ai_error",
  userId: userId,
  error: error.message,
  errorType: error.constructor.name
});
```

**Vercel logs (built-in):**
- Vercel dashboard → Project → Logs
- Real-time function logs
- Filter by deployment, function, or log level
- Free on all plans

**Error tracking with Sentry (free tier):**
```bash
npm install @sentry/nextjs
npx @sentry/wizard@latest -i nextjs
```
- Captures unhandled errors automatically
- Shows stack traces, user context, and frequency
- Alerts you by email when new errors occur

**Key metrics to track for AI apps:**
- **Response latency** — p50, p95, p99 (what users actually experience)
- **Error rate** — % of requests that fail
- **Token usage** — total tokens per day/user (cost indicator)
- **Cache hit rate** — how often prompt caching saves tokens
- **User retention** — are users coming back?

**Alerting:**
- Set up alerts for: error rate > 5%, latency > 10s, cost > $X/day
- Vercel integrates with Slack for deployment notifications
- Sentry sends email alerts on new errors

**Cost monitoring:**
- Anthropic console: [console.anthropic.com](https://console.anthropic.com) → Usage tab
- Set a spending limit to prevent runaway costs
- Log tokens per user so you can implement rate limiting

---

## What to learn / Resources

- **Sentry docs:** [docs.sentry.io/platforms/javascript/guides/nextjs](https://docs.sentry.io/platforms/javascript/guides/nextjs)
- **Vercel logs:** [vercel.com/docs/observability/runtime-logs](https://vercel.com/docs/observability/runtime-logs)
- **Langfuse** (LLM-specific observability): [langfuse.com](https://langfuse.com) — free tier, great for AI apps

---

## Hands-on exercises

1. Add structured logging to your AI API route — log tokens used on every request
2. Set up Sentry on a Next.js project — trigger a test error and confirm it appears in Sentry
3. Set a spending limit in the Anthropic console
4. Look at your Vercel function logs after making 10 requests — read and understand the output
5. Build a simple "/api/metrics" endpoint that returns total requests today (store in a database)

---

## Checklist

- [ ] Structured logging on all AI routes (latency, tokens, errors)
- [ ] Sentry or equivalent error tracking set up
- [ ] Spending limit set in Anthropic console
- [ ] Alerted when error rate exceeds threshold
- [ ] Know how to read Vercel function logs to debug a production issue
