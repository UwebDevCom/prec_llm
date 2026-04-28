# Agent Architecture

## Why this matters
An AI agent is software that uses an LLM to decide what to do, then does it, then uses the result to decide what to do next — in a loop, until the goal is achieved. This is fundamentally different from a simple chatbot. Agents can write code, browse the web, query databases, send emails, and manage files — autonomously. Understanding agent architecture is the key to building the most powerful class of AI applications.

---

## Core concepts

**What makes something an "agent":**
1. **Perception** — it receives input (user message, tool result, file contents)
2. **Reasoning** — it uses an LLM to decide what to do next
3. **Action** — it calls a tool, writes code, or produces output
4. **Memory** — it retains context across steps
5. **Loop** — it repeats until the task is done

**The agent loop:**
```
while task_not_done:
    observation = get_current_state()
    action = llm.decide(observation, tools)
    
    if action.is_tool_call:
        result = execute_tool(action)
        add_to_context(result)
    else:
        return action.final_answer
```

**Types of agent memory:**
| Type | What it is | Example |
|------|-----------|---------|
| **In-context** | Current conversation | The messages array in this session |
| **External** | Database or file | Saved notes, user preferences |
| **Semantic** | Vector DB | Documents retrieved via RAG |
| **Episodic** | Past interactions | "Last time you asked about X..." |

**Planning patterns:**
- **ReAct** (Reason + Act) — alternate between reasoning and acting: "I need to find X → search for X → I found X, now I need Y..."
- **Chain-of-thought** — think through the problem step by step before acting
- **Reflection** — after an action, evaluate: did that work? What should I try next?

**Agent failure modes:**
- **Infinite loops** — agent keeps taking the same action without progress
- **Tool misuse** — calling the wrong tool with wrong arguments
- **Context overflow** — filling the context window before completing the task
- **Hallucinated tool calls** — inventing tools that don't exist

**Safeguards:**
- Maximum step limit (e.g., 20 steps max)
- Step logging for debugging
- Human-in-the-loop for irreversible actions
- Timeout per step

---

## What to learn / Resources

- **Anthropic's agent guidance:** [docs.anthropic.com/en/docs/build-with-claude/agents](https://docs.anthropic.com/en/docs/build-with-claude/agents)
- **Research paper:** "ReAct: Synergizing Reasoning and Acting in Language Models" — foundational paper on agent design
- **Study Claude Code** — the tool you're using right now is one of the most sophisticated agents ever built

---

## Hands-on exercises

1. Draw a flowchart of an agent loop for a "research assistant" that can search the web and read URLs
2. Implement a simple agent loop in TypeScript: runs up to 10 steps, stops when Claude says "DONE"
3. Add a maximum-steps guard to an agent — it should give up gracefully, not crash
4. Build a "reflection step": after every 3 actions, ask Claude "are you making progress? what's your current plan?"
5. Log every step of an agent run to a file — practice debugging agent behavior

---

## Checklist

- [ ] Can explain the 5 components of an agent (perception, reasoning, action, memory, loop)
- [ ] Understand the ReAct pattern
- [ ] Know the 4 main agent failure modes
- [ ] Implemented a basic agent loop with a step limit
- [ ] Understand the difference between in-context and external memory
