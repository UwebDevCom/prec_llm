# JavaScript & TypeScript

## Why this matters
JavaScript is the language of the web — it runs in every browser and, via Node.js, on servers too. Almost every AI product you build will use JavaScript or TypeScript at some point. TypeScript is JavaScript with types added, which catches bugs before they happen and makes AI tools like Claude Code much better at helping you — it can reason about your code when it knows what data looks like.

---

## Core concepts

**JavaScript fundamentals:**
- `const` / `let` — declaring variables (avoid `var`)
- Arrow functions: `const add = (a, b) => a + b`
- **Arrays** — `map`, `filter`, `reduce`, `forEach`
- **Objects** — key-value pairs, destructuring `const { name, age } = user`
- **Async/Await** — handling asynchronous operations (API calls, file reads)
- **Promises** — the underlying mechanism behind async/await
- **Fetch API** — making HTTP requests from the browser
- **Modules** — `import` / `export`
- **Template literals** — `` `Hello, ${name}!` ``

**TypeScript basics:**
- **Types** — `string`, `number`, `boolean`, `array`, `object`
- **Interfaces** — defining the shape of an object
  ```ts
  interface User {
    id: string;
    name: string;
    email: string;
  }
  ```
- **Type inference** — TypeScript often figures out the type automatically
- **`?` optional fields** — `name?: string` means it might not exist
- **Generics** — reusable type patterns: `Array<string>`, `Promise<User>`

---

## What to learn / Resources

- **JavaScript:** [javascript.info](https://javascript.info) — Part 1 is essential (especially async, arrays, objects)
- **TypeScript:** [typescriptlang.org/docs](https://www.typescriptlang.org/docs/handbook/intro.html) — read "The Basics" and "Everyday Types"
- **Interactive TS practice:** [TypeScript Playground](https://www.typescriptlang.org/play) — run TypeScript in the browser instantly
- **Tip:** Ask Claude Code to convert any plain JS file to TypeScript — great way to learn

---

## Hands-on exercises

1. Write a function that fetches data from a public API (e.g., `https://jsonplaceholder.typicode.com/posts`) using `async/await`
2. Use `map` and `filter` to transform an array of user objects
3. Create a TypeScript interface for a "ChatMessage" (id, role, content, timestamp)
4. Write a typed async function that returns a `Promise<ChatMessage[]>`
5. Refactor a plain JavaScript file you've written into TypeScript

---

## Checklist

- [ ] Understand `async/await` and can use `fetch` to call an API
- [ ] Comfortable with array methods (`map`, `filter`, `reduce`)
- [ ] Can define and use a TypeScript interface
- [ ] Can write typed functions in TypeScript
- [ ] Know the difference between `any`, `unknown`, and a specific type
