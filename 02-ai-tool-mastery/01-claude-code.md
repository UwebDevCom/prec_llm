# Claude Code

## Why this matters
Claude Code is the most powerful AI coding tool available right now. It's not a suggestion tool — it's a full agent that can read your codebase, write code, run commands, browse the web, and execute multi-step tasks. Learning to use it deeply is like having a senior engineer on call 24/7. The difference between a beginner and an expert isn't the AI — it's how well they direct it.

---

## Core concepts

- **Agentic AI** — Claude Code doesn't just complete one line; it takes a goal and executes a series of steps to achieve it
- **Context** — Claude Code reads your files to understand your project. The more relevant context it has, the better its output
- **CLAUDE.md** — a special file in your project root that gives Claude persistent instructions about your project (tech stack, conventions, rules)
- **Plan mode** — Claude thinks through a plan before acting. Use this for complex tasks to review before execution
- **Permissions** — Claude asks before taking irreversible actions (file deletes, API calls, git pushes)
- **Slash commands / Skills** — built-in shortcuts like `/commit`, `/review`, `/init`
- **Memory** — Claude can remember facts about you and your project across sessions

---

## What to learn / Resources

- **Official docs:** Run `claude --help` in your terminal for all CLI options
- **CLAUDE.md guide:** Ask Claude Code: *"Generate a CLAUDE.md for this project"* — it will read your code and create one
- **Quick reference:** Key shortcuts
  - `Escape` — cancel current action
  - `Ctrl+C` — interrupt Claude mid-task
  - `/clear` — reset the conversation context
  - `/compact` — compress context to save memory
  - `!<command>` — run a shell command inline (e.g., `! git status`)

---

## Hands-on exercises

1. In this folder (`C:\work\claude`), ask Claude Code: *"Create a simple hello world HTML file"* — watch how it works
2. Ask Claude Code to explain how one of its own files works: *"Read README.md and summarize it"*
3. Use `/init` to generate a CLAUDE.md for a new project you create
4. Try plan mode: Ask Claude Code something complex and review its plan before approving
5. Ask Claude Code to make a mistake on purpose, then ask it to fix it — practice the feedback loop

---

## Checklist

- [ ] Understand what makes Claude Code different from autocomplete tools
- [ ] Know how to write a useful CLAUDE.md
- [ ] Used plan mode at least once
- [ ] Ran at least one slash command
- [ ] Practiced giving feedback to Claude Code to correct its output
