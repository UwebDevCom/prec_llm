# Serverless Functions

## Why this matters
Traditional servers run 24/7, costing money even when idle. Serverless functions run only when called — you pay per request, not per hour. For AI apps, this is ideal: your Claude API calls happen on-demand, scale automatically, and cost nothing when unused. Vercel and Cloudflare make deploying serverless functions trivial.

---

## Core concepts

**What serverless means:**
- No server to manage — the cloud provider handles it
- Your function is just code — it runs when triggered, then stops
- Auto-scales: 1 request or 1 million — same code handles both
- Cold starts: first call may be slow (~100-500ms) as the function wakes up

**Next.js API routes = serverless functions on Vercel:**
Every `app/api/*/route.ts` file in Next.js is deployed as its own serverless function on Vercel. You write normal TypeScript — Vercel handles the rest.

**Edge functions:**
- Run at the network edge (closer to users) → even faster
- Add `export const runtime = "edge"` to a Next.js route
- Limitations: no Node.js APIs, smaller memory limits
- Great for: AI streaming, middleware, authentication checks

**When to use Edge vs Node.js runtime:**
| Use Edge when | Use Node.js when |
|---------------|-----------------|
| Need lowest latency | Need Node.js built-ins |
| Streaming AI responses | Need large npm packages |
| Auth middleware | Database connections |
| Geographic distribution | File system access |

**Vercel AI SDK + Edge + Streaming:**
```ts
// app/api/chat/route.ts
export const runtime = "edge"; // runs at the edge for lowest latency

import { streamText } from "ai";
import { anthropic } from "@ai-sdk/anthropic";

export async function POST(request: Request) {
  const { messages } = await request.json();
  
  const result = streamText({
    model: anthropic("claude-sonnet-4-6"),
    messages,
  });
  
  return result.toDataStreamResponse();
}
```

**Environment variables in serverless:**
- Set them in Vercel dashboard → Settings → Environment Variables
- `ANTHROPIC_API_KEY`, `DATABASE_URL`, etc. — never hardcode these
- They're injected at runtime — your function reads them with `process.env.VAR_NAME`

**Timeouts:**
- Vercel hobby plan: 10 second max function duration
- Vercel pro: 60 seconds
- For long AI tasks: use streaming to avoid timeouts, or background jobs

---

## What to learn / Resources

- **Vercel docs:** [vercel.com/docs/functions](https://vercel.com/docs/functions)
- **Edge runtime docs:** [vercel.com/docs/functions/edge-functions](https://vercel.com/docs/functions/edge-functions)
- **Vercel AI SDK:** [sdk.vercel.ai](https://sdk.vercel.ai) — the standard for AI streaming in Next.js

---

## Hands-on exercises

1. Deploy a simple Next.js app to Vercel — observe that your API routes become serverless functions
2. Change a route to use `export const runtime = "edge"` — test that it still works
3. Move a secret from your code into a Vercel environment variable
4. Build a streaming AI chat route that uses the Edge runtime
5. Look at your Vercel function logs after making requests — understand the output

---

## Checklist

- [ ] Have deployed a Next.js app with API routes to Vercel
- [ ] Understand the difference between Edge and Node.js runtimes
- [ ] All secrets stored in environment variables, never in code
- [ ] Built a streaming AI endpoint on the Edge runtime
- [ ] Know what a cold start is and how to mitigate it
