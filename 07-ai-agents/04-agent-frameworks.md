# Agent Frameworks

## Why this matters
You don't always need to build your agent infrastructure from scratch. Frameworks like LangChain, LlamaIndex, and CrewAI provide pre-built components for common agent patterns. Knowing what they offer — and when to use them vs rolling your own — saves time on the right projects and avoids unnecessary complexity on others.

---

## Core concepts

**The tradeoff:**
| Approach | Pro | Con |
|----------|-----|-----|
| **Roll your own** | Full control, no abstractions | More code to write |
| **Use a framework** | Less boilerplate | Can be opaque, harder to debug |

**The Claude API directly** is often enough for straightforward agents. Only reach for a framework when you need complex features like multi-modal RAG pipelines, advanced memory management, or pre-built tool integrations.

---

**LangChain:**
- The most widely used agent/LLM framework
- Large ecosystem of integrations (100+ tools, databases, APIs)
- Good for: RAG pipelines, agent chains, complex memory
- Criticism: can be over-abstracted and hard to debug
- Use it when: you need many pre-built integrations fast

**LlamaIndex:**
- Focused on RAG and knowledge retrieval
- Better than LangChain for document indexing and search
- Excellent for: chat over documents, knowledge bases, structured data
- Use it when: your core feature is "chat with your data"

**CrewAI:**
- Focused on multi-agent teams with defined roles
- Agents have roles, goals, and backstories
- Good for: simulating teams (researcher, writer, editor)
- Use it when: you're orchestrating multiple specialized agents

**Vercel AI SDK:**
- The standard for Next.js + AI apps
- Handles streaming, tool use, and UI hooks cleanly
- Not a general agent framework — it's a UI + API integration layer
- Use it for: any streaming AI feature in a Next.js frontend

**When to avoid frameworks:**
- Simple chatbots — just use the Claude API directly
- When you need to understand exactly what's happening
- When debugging is critical (frameworks add layers)
- When you need maximum performance control

**The honest recommendation:**
Start with the Claude API directly. Add the Vercel AI SDK for your Next.js frontend. Only add LangChain or LlamaIndex if you hit a specific use case they're built for.

---

## What to learn / Resources

- **Vercel AI SDK:** [sdk.vercel.ai](https://sdk.vercel.ai) — start here for Next.js projects
- **LangChain JS:** [js.langchain.com](https://js.langchain.com) — JS/TS version
- **LlamaIndex TS:** [ts.llamaindex.ai](https://ts.llamaindex.ai)
- **CrewAI:** [crewai.com](https://crewai.com)

---

## Hands-on exercises

1. Build the same simple agent 3 ways: raw Claude API, with LangChain, with Vercel AI SDK — compare the code
2. Use LlamaIndex to build a "chat with PDF" feature
3. Build a CrewAI pipeline with 3 agents: researcher → writer → editor
4. For each framework: find one thing it does well that the raw API doesn't
5. Decide: for your current project, which approach would you use? Write a 1-paragraph justification.

---

## Checklist

- [ ] Know the 4 major frameworks and their primary use cases
- [ ] Have used the Vercel AI SDK in a Next.js app
- [ ] Have a clear decision framework for when to use a library vs roll your own
- [ ] Built the same agent with two different approaches and compared them
- [ ] Know the Vercel AI SDK's `useChat` hook for frontend AI UIs
