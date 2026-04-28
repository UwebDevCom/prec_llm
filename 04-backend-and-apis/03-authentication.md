# Authentication

## Why this matters
Authentication is how your app knows who is using it. Without auth, anyone can access anything — including your AI features that cost money per API call. Every real product needs auth. It's also a major source of security vulnerabilities if done wrong, which is why using a trusted auth service is strongly recommended over building it yourself.

---

## Core concepts

**Authentication vs Authorization:**
- **Authentication** — who are you? (login)
- **Authorization** — what are you allowed to do? (permissions)

**How auth works in web apps:**
1. User submits email + password
2. Server verifies credentials
3. Server creates a **session** or **JWT token**
4. Client stores the token (cookie or localStorage)
5. Client sends the token with every future request
6. Server verifies the token to identify the user

**JWT (JSON Web Token):**
- A signed string that encodes user info: `header.payload.signature`
- Can be decoded to read: user ID, email, role, expiry
- Stateless — the server doesn't need to look it up in a database
- Never store sensitive data in a JWT — they can be decoded by anyone

**Sessions:**
- Server stores user data, gives client a session ID (cookie)
- Stateful — requires a session store (Redis, database)
- Easier to revoke than JWTs

**Auth providers (use these, don't build your own):**
- **Clerk** — easiest to set up, great Next.js integration, generous free tier
- **NextAuth.js / Auth.js** — open source, integrates with many OAuth providers
- **Supabase Auth** — built into Supabase, good if you're already using it

**OAuth (social login):**
- "Sign in with Google/GitHub" — delegates auth to a trusted third party
- Your app gets a token from the provider, not a password
- Clerk and NextAuth handle the complexity for you

**Protecting API routes:**
```ts
// app/api/chat/route.ts
import { auth } from "@clerk/nextjs/server";

export async function POST(request: Request) {
  const { userId } = await auth();
  if (!userId) {
    return Response.json({ error: "Unauthorized" }, { status: 401 });
  }
  // proceed with authenticated request
}
```

---

## What to learn / Resources

- **Clerk docs:** [clerk.com/docs](https://clerk.com/docs) — "Next.js quickstart" (free tier, ~30 min setup)
- **Auth.js docs:** [authjs.dev](https://authjs.dev) — open source alternative
- **Security basics:** Never store passwords in plain text. Always use HTTPS. Never put secrets in client code.

---

## Hands-on exercises

1. Add Clerk to your Next.js app — implement sign in / sign up
2. Create a "protected" page that redirects to login if not authenticated
3. Access the current user's ID in an API route and return it
4. Add "sign in with GitHub" as an OAuth option
5. Rate-limit your AI API route to 10 requests per user per day

---

## Checklist

- [ ] Have working sign in / sign up in a Next.js app
- [ ] Can get the current user's ID in an API route
- [ ] Protected at least one page from unauthenticated access
- [ ] Know the difference between JWT and sessions
- [ ] Never stored an API key or password in client-side code
