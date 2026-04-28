# Tool Use / Function Calling

## Why this matters
Tool use (also called function calling) is what transforms Claude from a chatbot into an AI *agent*. Without tools, Claude can only produce text. With tools, Claude can take *actions* — search the web, query a database, call an API, read a file, send an email. This is the critical feature that unlocks real-world AI applications. If you want to build agents, tool use is the foundation.

---

## Core concepts

**How it works:**
1. You define tools (functions) with a name, description, and input schema
2. Claude decides when to use a tool based on the conversation
3. Claude returns a `tool_use` block with the tool name and input arguments
4. Your code runs the tool and returns the result
5. Claude uses the result to continue the conversation

**Defining a tool:**
```ts
const tools = [
  {
    name: "get_weather",
    description: "Get the current weather for a city",
    input_schema: {
      type: "object",
      properties: {
        city: {
          type: "string",
          description: "The city name, e.g. 'London'"
        }
      },
      required: ["city"]
    }
  }
];
```

**Calling Claude with tools:**
```ts
const response = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  tools: tools,
  messages: [{ role: "user", content: "What's the weather in Tokyo?" }]
});
```

**Handling a tool call:**
```ts
if (response.stop_reason === "tool_use") {
  const toolUse = response.content.find(b => b.type === "tool_use");
  const result = await runTool(toolUse.name, toolUse.input);
  
  // Send result back to Claude
  const finalResponse = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 1024,
    tools: tools,
    messages: [
      { role: "user", content: "What's the weather in Tokyo?" },
      { role: "assistant", content: response.content },
      { role: "user", content: [{ type: "tool_result", tool_use_id: toolUse.id, content: JSON.stringify(result) }] }
    ]
  });
}
```

**Good tools to build:**
- `search_web(query)` — search the internet
- `query_database(sql)` — run a database query
- `read_file(path)` — read a file's contents
- `send_email(to, subject, body)` — send an email
- `create_calendar_event(...)` — schedule something
- `get_user_data(user_id)` — fetch user context

**Tool design best practices:**
- Write clear `description` fields — this is how Claude decides when to use the tool
- Keep tools focused and single-purpose
- Return structured JSON from tools
- Handle errors gracefully and return them to Claude

---

## What to learn / Resources

- **Anthropic tool use docs:** [docs.anthropic.com/en/docs/build-with-claude/tool-use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)
- **Examples:** The docs include full working examples in Python and TypeScript

---

## Hands-on exercises

1. Define a `calculator` tool with `add`, `subtract`, `multiply`, `divide` operations — let Claude use it
2. Build a tool that fetches the current date/time — ask Claude "What day is it tomorrow?"
3. Create a `search_notes` tool that searches through a hardcoded list of notes
4. Build a multi-tool agent: give Claude 3 tools and let it decide which to use for various questions
5. Build a "personal assistant" that can: get weather, search notes, and tell the time

---

## Checklist

- [ ] Understand the tool use request/response cycle
- [ ] Defined and connected at least one tool
- [ ] Built an agent that uses multiple tools in a single conversation
- [ ] Written clear tool descriptions that guide Claude to use them correctly
- [ ] Handled tool errors gracefully
