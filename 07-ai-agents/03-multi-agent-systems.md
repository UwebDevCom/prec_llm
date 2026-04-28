# Multi-Agent Systems

## Why this matters
Single agents have limits: one context window, one model, one chain of thought at a time. Multi-agent systems break complex tasks into parallel workstreams, specialize agents for specific roles, and let AI systems accomplish things that would overflow any single agent's capacity. This is the cutting edge of AI development — and where the most powerful applications live.

---

## Core concepts

**Why multi-agent:**
- Tasks too long for one context window
- Parallel work (research 5 topics simultaneously)
- Specialized roles (one agent writes, another reviews)
- Error checking (one agent checks another's work)
- Scale (process 1000 documents simultaneously)

**Patterns:**

**Orchestrator → Subagent:**
One "boss" agent breaks down the task and delegates to specialist subagents.
```
Orchestrator: "Write a market research report on AI coding tools"
  → SubAgent 1: "Research GitHub Copilot"
  → SubAgent 2: "Research Cursor"
  → SubAgent 3: "Research Claude Code"
  → Orchestrator: "Combine results into report"
```

**Pipeline:**
Agents pass work in sequence — output of one is input of the next.
```
Agent 1: Extract data from raw text
  → Agent 2: Validate and clean the data
    → Agent 3: Generate summary from clean data
      → Agent 4: Format into final report
```

**Parallel workers:**
Many identical agents work on different parts of the same task simultaneously.
```
Split 100 customer reviews into 10 batches
  → 10 agents analyze in parallel
    → Combine results
```

**Critic/Checker pattern:**
One agent produces work, another critiques it:
```
Writer agent: produces draft
Critic agent: "Here are 3 problems with this draft..."
Writer agent: revises based on feedback
```

**Communication between agents:**
- Pass results as plain text or JSON in the next agent's message
- Use a shared database/queue for async work
- Keep communication explicit — agents don't share context automatically

**Preventing runaway agents:**
- Set budget limits (max $ per task)
- Log all agent actions
- Require human approval for high-risk actions
- Use timeouts at every level

**When NOT to use multi-agent:**
- If a single agent can do it — don't add complexity
- When latency is critical — parallel agents take longer to set up
- When the task is poorly defined — coordinate first, then automate

---

## What to learn / Resources

- **Anthropic multi-agent guidance:** [docs.anthropic.com/en/docs/build-with-claude/agents](https://docs.anthropic.com/en/docs/build-with-claude/agents)
- **Paper:** "Communicative Agents for Software Development" (ChatDev) — fascinating example of multi-agent coding

---

## Hands-on exercises

1. Build an orchestrator that splits a research task into 3 parallel subagents and combines results
2. Implement the critic/writer pattern: agent 1 writes a paragraph, agent 2 critiques it, agent 1 revises
3. Build a pipeline: input text → extract key points → write tweet thread → check for errors
4. Add a cost tracker: log total tokens used across all agents in a multi-agent run
5. Build a "code review system": one agent writes code, another reviews it, another writes tests

---

## Checklist

- [ ] Understand the 4 multi-agent patterns (orchestrator, pipeline, parallel, critic)
- [ ] Built an orchestrator + subagent system
- [ ] Implemented parallel agent execution
- [ ] Know when NOT to use multi-agent architecture
- [ ] Have cost/token tracking across a multi-agent system
