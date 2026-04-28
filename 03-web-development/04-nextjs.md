# Next.js

## Why this matters
Next.js is the framework of choice for AI web apps. It handles routing, server-side rendering, API routes, and deployment — all in one. Nearly every AI startup uses Next.js. Claude Code, Vercel's v0, and most AI app templates are built on it. Learning Next.js means you can build full-stack AI products with a single framework.

---

## Core concepts

**What Next.js adds to React:**
- **File-based routing** — create `app/about/page.tsx` and you have a `/about` page. No router config needed.
- **Server Components** — components that run on the server, not the browser. Faster, more secure.
- **Client Components** — add `"use client"` at the top to get interactivity (state, events)
- **API Routes** — create `app/api/chat/route.ts` and you have an API endpoint at `/api/chat`
- **Layouts** — shared UI (navbar, sidebar) that wraps multiple pages
- **Loading & Error states** — built-in `loading.tsx` and `error.tsx` files

**App Router structure:**
```
app/
├── layout.tsx        ← root layout (navbar, etc.)
├── page.tsx          ← homepage (/)
├── about/
│   └── page.tsx      ← /about page
└── api/
    └── chat/
        └── route.ts  ← /api/chat endpoint
```

**API Routes (critical for AI apps):**
```ts
// app/api/chat/route.ts
export async function POST(request: Request) {
  const { message } = await request.json();
  // call Claude API here
  return Response.json({ reply: "..." });
}
```

**Streaming responses:**
- AI responses stream token-by-token — Next.js supports this natively with `ReadableStream`
- The `ai` package (Vercel AI SDK) makes streaming with LLMs easy

**Environment variables:**
- `NEXT_PUBLIC_` prefix = visible in browser
- No prefix = server-only (use for API keys — never expose to browser)

**Deployment:**
- `vercel deploy` — deploys your Next.js app in seconds
- Vercel is made by the same team as Next.js — perfect integration

---

## What to learn / Resources

- **Official docs:** [nextjs.org/docs](https://nextjs.org/docs) — read "Getting Started" and "Building Your Application"
- **Vercel AI SDK:** [sdk.vercel.ai](https://sdk.vercel.ai) — the standard for building AI streaming UIs with Next.js
- **Tutorial:** [nextjs.org/learn](https://nextjs.org/learn) — official interactive course (free, ~6 hours)
- **Starter template:** `npx create-next-app@latest` — get a project started in 30 seconds

---

## Hands-on exercises

1. Run `npx create-next-app@latest my-ai-app` and explore the generated structure
2. Create a new page at `/about` and add some content
3. Create an API route at `/api/hello` that returns `{ message: "Hello" }` — test it in Postman
4. Add a form on the homepage that calls your `/api/hello` route and displays the response
5. Build a simple AI chat page: a text input → calls `/api/chat` → displays the response (use a hardcoded response for now)

---

## Checklist

- [ ] Created a Next.js app from scratch
- [ ] Know the difference between Server and Client Components
- [ ] Created an API route and called it from the frontend
- [ ] Understand the App Router file structure
- [ ] Deployed a Next.js app to Vercel
