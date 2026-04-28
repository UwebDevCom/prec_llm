# AI Dev Workflow

## Why this matters
Having individual AI tools is not enough — you need a *system*. The best AI-first developers have a workflow that combines tools seamlessly: plan with AI, code with AI, review with AI, deploy with AI. This section is about building your personal development loop so you can go from idea to shipped product faster than any traditional developer.

---

## Core concepts

**The AI-first development loop:**
```
1. DEFINE    → Write a clear spec (even a paragraph)
2. PLAN      → Use Claude Code plan mode to design the approach
3. BUILD     → Let AI write the code, review it, iterate
4. TEST      → Ask AI to write tests and find edge cases
5. REVIEW    → Use /review or Cursor to check for issues
6. DEPLOY    → Use AI to write deployment configs
7. ITERATE   → User feedback → back to step 1
```

**The CLAUDE.md as your dev contract:**
- Your CLAUDE.md tells Claude Code your tech stack, coding style, and project rules
- Update it every time you make a key architectural decision
- Think of it as: "what would a new developer need to know to work on this?"

**Context management:**
- AI tools have a context window — they can only "see" so much at once
- Keep your files small and focused
- Use `/compact` or `/clear` in Claude Code when context gets stale
- Reference specific files explicitly: "look at `src/api/chat.ts`"

**AI-assisted Git workflow:**
- Write commit messages with Claude Code's `/commit` skill
- Use `/review` before any major PR
- Let AI write your PR descriptions — give it the diff, it writes the summary

**Debugging with AI:**
- Always include: the error message, the relevant code, and what you expected
- Ask AI to explain WHY something is broken, not just fix it — builds your knowledge
- Use "rubber duck debugging" with AI: describe the problem out loud, Claude often spots it

**When NOT to use AI:**
- When you need to understand something deeply — write it yourself first
- When the AI keeps getting it wrong — step back, redesign the prompt or the approach
- When speed of AI output < time to review it — sometimes it's faster to type it yourself

**Staying in flow:**
- Keep Claude Code open in the terminal alongside your editor
- Use `!` prefix to run shell commands without leaving Claude Code
- Have one "conversation" per feature/task — don't mix unrelated topics

---

## What to learn / Resources

- **Build your own workflow by using it.** The best way to develop this skill is repetition.
- **Watch:** Search "AI coding workflow" or "Claude Code workflow" on YouTube for real examples
- **Iterate:** After each project, ask: what slowed me down? How can AI have helped more?

---

## Hands-on exercises

1. Build a small project (a simple to-do list app) using ONLY the AI-first workflow above — no manual coding
2. Write a CLAUDE.md for that project
3. Use `/review` on the code before "shipping" it
4. Time yourself: build the same feature with and without AI — measure the difference
5. Document your personal workflow in a file called `MY-WORKFLOW.md` in this folder

---

## Checklist

- [ ] Have a personal CLAUDE.md template you use for new projects
- [ ] Consistently use plan mode before big changes
- [ ] Use AI for commit messages and PR reviews
- [ ] Know when to use Claude Code vs Cursor vs Copilot
- [ ] Have shipped at least one project using the full AI-first workflow
