# Vercel Deployment

## Why this matters
Building an app that only runs on your laptop is half the job. Vercel is the standard platform for deploying Next.js apps — it's made by the same team, requires almost no configuration, and goes from code to live URL in under a minute. Learning to deploy properly means your AI products are actually accessible to real users, which is the only thing that matters.

---

## Core concepts

**What Vercel does:**
- Hosts your Next.js app on a global CDN
- Turns your `app/api` routes into serverless functions
- Provides preview deployments for every git push
- Manages environment variables securely
- Handles HTTPS, custom domains, and scaling automatically

**Deployment flow:**
```
git push → Vercel detects change → builds your app → deploys globally
                                                     ↓
                                          preview URL: your-app-abc123.vercel.app
```

**Getting started:**
```bash
# Option 1: CLI
npm install -g vercel
vercel          # follow prompts, logs you in and deploys

# Option 2: GitHub integration
# Connect your GitHub repo at vercel.com → auto-deploys on every push
```

**Production vs Preview deployments:**
- **Production** — `main` branch → `your-app.vercel.app` (or your custom domain)
- **Preview** — every other branch/PR → unique URL like `your-app-git-feature-abc.vercel.app`
- Use preview URLs to test changes before merging to main

**Environment variables:**
- Set them in: Vercel dashboard → Project → Settings → Environment Variables
- Available in: Production, Preview, Development
- Access in code: `process.env.ANTHROPIC_API_KEY`
- Never commit `.env` to git — add it to `.gitignore`

**Custom domains:**
1. Buy domain (Namecheap, Google Domains)
2. Vercel dashboard → Project → Settings → Domains → Add domain
3. Update your DNS records (Vercel gives you the values)
4. HTTPS is automatic

**Build optimization:**
- Check build logs for errors: Vercel dashboard → Deployments → click deployment → View logs
- Common issues: missing environment variables, TypeScript errors, missing dependencies

**Vercel analytics (free):**
- Real user performance data
- Add `@vercel/analytics` to your app for detailed insights

---

## What to learn / Resources

- **Vercel docs:** [vercel.com/docs](https://vercel.com/docs)
- **Next.js on Vercel:** [vercel.com/docs/frameworks/nextjs](https://vercel.com/docs/frameworks/nextjs)
- **Free tier:** Vercel hobby plan is free and sufficient for most personal/side projects

---

## Hands-on exercises

1. Create a Vercel account and deploy your first Next.js app with `vercel` CLI
2. Connect your GitHub repo to Vercel — trigger a deployment by pushing a commit
3. Add your `ANTHROPIC_API_KEY` as an environment variable in Vercel — verify your AI route works in production
4. Create a feature branch, push it, and test the preview deployment URL
5. Add a custom domain to your Vercel project

---

## Checklist

- [ ] Have deployed at least one Next.js app to Vercel
- [ ] Environment variables set in Vercel dashboard (not in code)
- [ ] Auto-deploys set up via GitHub integration
- [ ] Checked build logs at least once to debug a deployment issue
- [ ] Know the difference between production and preview deployments
