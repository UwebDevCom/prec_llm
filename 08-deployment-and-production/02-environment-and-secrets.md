# Environment Variables & Secrets

## Why this matters
API keys are money. A leaked `ANTHROPIC_API_KEY` in a public GitHub repo means someone else runs up your bill. This happens to thousands of developers every year. Handling secrets properly is one of the most basic professional skills — and one of the most commonly skipped by beginners. Get this right from day one.

---

## Core concepts

**The rule: never hardcode secrets**
```ts
// ❌ NEVER do this
const client = new Anthropic({ apiKey: "sk-ant-..." });

// ✅ Always do this
const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });
```

**The `.env` file:**
- A local file that stores key-value pairs: `KEY=value`
- Never committed to git — add it to `.gitignore`
- Template: create `.env.example` with keys but no values — commit this

```bash
# .env (never commit this)
ANTHROPIC_API_KEY=sk-ant-your-actual-key
DATABASE_URL=postgresql://...
CLERK_SECRET_KEY=sk_test_...

# .env.example (commit this as a template)
ANTHROPIC_API_KEY=
DATABASE_URL=
CLERK_SECRET_KEY=
```

**Next.js environment variables:**
- `NEXT_PUBLIC_` prefix → available in browser (frontend code)
- No prefix → server-only (API routes, server components)
- **Never put secret keys in `NEXT_PUBLIC_` variables** — they're visible to anyone

```ts
// server-side only (safe)
const key = process.env.ANTHROPIC_API_KEY;

// client-side (only for public config)
const publicUrl = process.env.NEXT_PUBLIC_APP_URL;
```

**Environment stages:**
- **Development** — `.env.local` on your machine
- **Preview** — Vercel environment variables (preview scope)
- **Production** — Vercel environment variables (production scope)

**Validating environment variables at startup:**
Catch missing env vars immediately, not at runtime during a user request:
```ts
// lib/env.ts
const requiredEnvVars = [
  "ANTHROPIC_API_KEY",
  "DATABASE_URL",
];

for (const envVar of requiredEnvVars) {
  if (!process.env[envVar]) {
    throw new Error(`Missing required environment variable: ${envVar}`);
  }
}
```

**If you accidentally commit a secret:**
1. Immediately rotate the secret (generate a new key, revoke the old one)
2. Remove it from the repo: `git rm --cached .env`
3. Rewrite git history if needed: `git filter-branch` or BFG Repo Cleaner
4. Assume the secret is compromised — act accordingly

**Security checklist:**
- `.env` in `.gitignore` ✓
- No API keys in client-side code ✓
- Different keys for dev vs production ✓
- API keys rotated if you suspect exposure ✓
- Minimal permissions on API keys where possible ✓

---

## What to learn / Resources

- **Vercel env vars:** [vercel.com/docs/environment-variables](https://vercel.com/docs/environment-variables)
- **Next.js env vars:** [nextjs.org/docs/app/building-your-application/configuring/environment-variables](https://nextjs.org/docs/app/building-your-application/configuring/environment-variables)

---

## Hands-on exercises

1. Add `.env` to your `.gitignore` and create a `.env.example`
2. Move any hardcoded secrets in your project to environment variables
3. Add a startup validation that throws if any required env var is missing
4. Set up the same env vars in Vercel for your deployed app
5. Run `git log -- .env` on a project — if `.env` appears in history, you need to clean it

---

## Checklist

- [ ] `.env` is in `.gitignore` on all projects
- [ ] Have a `.env.example` template in each project
- [ ] No API keys anywhere in client-side code
- [ ] Env vars validated at startup
- [ ] Production and dev use different API keys
