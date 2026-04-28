# Prompt Engineering for Code

## Why this matters
AI tools are only as good as the instructions you give them. A vague prompt produces vague code. A precise prompt produces production-ready code. This is the skill that separates developers who get 10x productivity from AI from those who get 2x. It's not about magic words — it's about thinking clearly and communicating precisely.

---

## Core concepts

**The anatomy of a great prompt:**
1. **Context** — what is the project? what language/framework?
2. **Task** — exactly what needs to be done
3. **Constraints** — what requirements must be met? (performance, style, security)
4. **Output format** — what should it return? (a function? a file? an explanation?)

**Prompting patterns for code:**

| Pattern | Example |
|---------|---------|
| **Role + task** | "You are a TypeScript expert. Write a function that..." |
| **Show examples** | "Here's how I want the output to look: `{example}`" |
| **Step by step** | "First explain your approach, then write the code" |
| **Constraints first** | "Without using any external libraries, write..." |
| **Fix this** | "This code has a bug: `{code}`. The error is: `{error}`. Fix it." |
| **Refactor** | "Refactor this for readability. Don't change behavior." |

**What makes a bad prompt:**
- "Write a login system" — too vague
- "Fix my code" — no code provided, no error message
- "Make this better" — "better" is undefined

**What makes a good prompt:**
- Specifies language and framework
- Includes relevant existing code
- States what the output should do
- Mentions what NOT to do if relevant

**Iterating with AI:**
- First response is rarely perfect — that's fine
- Ask for changes: "Change X to Y" or "This doesn't work because Z, try again"
- If it's going in the wrong direction: "Stop. Let me reframe..."

---

## What to learn / Resources

- **Anthropic prompt engineering guide:** [docs.anthropic.com/en/docs/build-with-claude/prompt-engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering)
- **Practice:** Every time you write a prompt, rate it 1-5 after seeing the response. Ask: what would have made it clearer?

---

## Hands-on exercises

1. Write a vague prompt and a precise prompt for the same task — compare the outputs
2. Prompt Claude Code to write a function, then ask it to add error handling, then ask it to add TypeScript types — practice iterating
3. Give Claude Code a broken function + the error message — practice the "fix this" pattern
4. Write a system prompt for an imaginary AI coding assistant you're building
5. Try the "explain then code" pattern: ask Claude to explain its approach before writing

---

## Checklist

- [ ] Can write a complete, specific prompt without vagueness
- [ ] Know how to provide context (language, framework, existing code)
- [ ] Practiced iterating on prompts to improve AI output
- [ ] Can fix AI-generated code by describing the problem precisely
- [ ] Written at least one system prompt for an AI feature
