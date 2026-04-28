# Building Agents

## Why this matters
Knowing agent theory is not the same as building one. This file is the practical guide — the actual code patterns for building agents with the Claude API. A working agent is one of the most impressive and valuable things you can build as an AI-first developer. It's also what most employers and clients want to see.

---

## Core concepts

**The minimal agent in TypeScript:**
```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();
const MAX_STEPS = 20;

async function runAgent(userMessage: string, tools: any[]) {
  const messages: any[] = [{ role: "user", content: userMessage }];
  
  for (let step = 0; step < MAX_STEPS; step++) {
    const response = await client.messages.create({
      model: "claude-sonnet-4-6",
      max_tokens: 4096,
      tools,
      messages
    });
    
    // Add assistant response to history
    messages.push({ role: "assistant", content: response.content });
    
    // If Claude is done, return the final answer
    if (response.stop_reason === "end_turn") {
      const text = response.content.find(b => b.type === "text");
      return text?.text ?? "No response";
    }
    
    // Handle tool calls
    if (response.stop_reason === "tool_use") {
      const toolResults: any[] = [];
      
      for (const block of response.content) {
        if (block.type === "tool_use") {
          console.log(`→ Calling tool: ${block.name}`, block.input);
          const result = await executeTool(block.name, block.input);
          toolResults.push({
            type: "tool_result",
            tool_use_id: block.id,
            content: JSON.stringify(result)
          });
        }
      }
      
      messages.push({ role: "user", content: toolResults });
    }
  }
  
  return "Max steps reached — task incomplete";
}

async function executeTool(name: string, input: any): Promise<any> {
  switch (name) {
    case "get_weather": return getWeather(input.city);
    case "search_web": return searchWeb(input.query);
    default: return { error: `Unknown tool: ${name}` };
  }
}
```

**System prompt for agents:**
```
You are a helpful agent. You have access to tools to complete tasks.

Guidelines:
- Use tools when you need information you don't have
- Think step by step about what needs to happen
- After using a tool, analyze the result before taking the next step
- When the task is complete, summarize what you did
- If you cannot complete a task, explain why clearly
```

**Parallel tool calls:**
Claude can call multiple tools in a single turn — handle them all before continuing:
```ts
// All tool_use blocks in response.content need results before continuing
const toolResults = await Promise.all(
  response.content
    .filter(b => b.type === "tool_use")
    .map(async b => ({
      type: "tool_result",
      tool_use_id: b.id,
      content: JSON.stringify(await executeTool(b.name, b.input))
    }))
);
```

**Giving agents long-term memory:**
```ts
// Before each agent run, load relevant past context
const pastContext = await loadFromDatabase(userId);

const systemPrompt = `You are a personal assistant.
Previous context about this user:
${pastContext}
---
Today is ${new Date().toISOString()}.`;
```

**Streaming agent output:**
For a better UX, stream each agent step to the user in real-time as they happen.

---

## What to learn / Resources

- **Anthropic agent examples:** [github.com/anthropics/anthropic-cookbook](https://github.com/anthropics/anthropic-cookbook) — look for agent examples
- **Vercel AI SDK agents:** [sdk.vercel.ai/docs/ai-sdk-core/agents](https://sdk.vercel.ai/docs/ai-sdk-core/agents)

---

## Hands-on exercises

1. Build the minimal agent above with 2 real tools (web search + calculator)
2. Add logging: print each step with the tool name and result
3. Add a maximum step guard that returns a graceful message when hit
4. Add memory: save each conversation to a file, load it at the start of the next session
5. Build a "research agent": given a topic, searches the web 3 times, synthesizes the results into a report

---

## Checklist

- [ ] Have a working agent loop in TypeScript
- [ ] Handle parallel tool calls correctly
- [ ] Agent has a maximum step limit and handles it gracefully
- [ ] Logged agent steps for debugging
- [ ] Built at least one "useful" agent (not just hello world)
