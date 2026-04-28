# Cursor & GitHub Copilot

## Why this matters
Claude Code is your primary AI coding agent. But in your day-to-day editing, you'll also want an AI-powered code editor. Cursor is the leading AI-native IDE — it has Claude and GPT built directly into the editor. GitHub Copilot integrates into VS Code and autocompletes code inline as you type. Knowing both gives you the right tool for every situation: Cursor for deep sessions, Copilot for fast inline help.

---

## Core concepts

**Cursor:**
- AI-native fork of VS Code — everything you know from VS Code works here
- `Ctrl+K` — inline edit: highlight code, describe the change, it rewrites it
- `Ctrl+L` — open AI chat panel: ask questions about your code, request new features
- `Ctrl+Shift+L` — Composer: give a high-level task and it edits multiple files at once
- `.cursorrules` — project-level instructions for the AI (similar to CLAUDE.md)
- **Tab** — accept AI autocomplete suggestions (like Copilot)
- **Model selection** — choose between Claude, GPT-4o, or others in settings

**GitHub Copilot:**
- Inline autocomplete — predicts what you're about to type, press `Tab` to accept
- **Copilot Chat** — ask questions in a chat panel inside VS Code
- Works best for single-file edits and quick completions
- Stronger at "just finish this function" tasks

**When to use which:**
| Situation | Use |
|-----------|-----|
| Complex multi-file task | Claude Code or Cursor Composer |
| Quick function completion | Copilot autocomplete |
| Explaining unfamiliar code | Cursor chat or Claude Code |
| Refactoring a whole feature | Claude Code |
| Fast in-editor edits | Cursor `Ctrl+K` |

---

## What to learn / Resources

- **Cursor:** Download at [cursor.com](https://cursor.com) — free tier available
- **Cursor docs:** [docs.cursor.com](https://docs.cursor.com) — read "Features" section
- **GitHub Copilot:** [github.com/features/copilot](https://github.com/features/copilot) — free for students
- **YouTube:** Search "Cursor AI tutorial 2024" — there are many great walkthroughs

---

## Hands-on exercises

1. Install Cursor. Open this knowledge base folder in it.
2. Use `Ctrl+K` to add a comment to one of the MD files
3. Use `Ctrl+L` to ask: *"What is this folder about?"* — it will read the files and answer
4. Write a small JavaScript function, then use Cursor to add error handling to it
5. Create a `.cursorrules` file and add 3 rules about how you want Cursor to write code for you

---

## Checklist

- [ ] Cursor installed and configured
- [ ] Used `Ctrl+K` inline edit at least once
- [ ] Used `Ctrl+L` chat to ask about code
- [ ] Created a `.cursorrules` file
- [ ] Know when to use Cursor vs Claude Code vs Copilot
