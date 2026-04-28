# React Fundamentals

## Why this matters
React is the most widely used frontend framework in the world — and it's the foundation of Next.js, which powers the majority of AI web apps. Understanding React means you can build interactive UIs: chat interfaces, dashboards, forms, streaming text — everything an AI app needs. You don't need to be a React expert, but you need to understand how it thinks.

---

## Core concepts

**Components:**
- React apps are built from small, reusable pieces called **components**
- A component is just a function that returns HTML (called JSX)
```tsx
function Button({ label }: { label: string }) {
  return <button>{label}</button>;
}
```

**JSX:**
- HTML-like syntax inside JavaScript/TypeScript
- `{}` to embed JavaScript expressions: `<h1>Hello, {name}</h1>`
- `className` instead of `class`, `onClick` instead of `onclick`

**Props:**
- Data passed into a component from its parent
- Like function arguments for UI

**State (`useState`):**
- Data that can change over time, triggering a re-render
```tsx
const [count, setCount] = useState(0);
```

**Effects (`useEffect`):**
- Run code when a component mounts or when data changes
- Used for: fetching data, subscriptions, timers

**Key hooks:**
- `useState` — local component state
- `useEffect` — side effects (API calls, subscriptions)
- `useRef` — reference a DOM element
- `useContext` — share state without prop drilling

**Event handling:**
- `onClick`, `onChange`, `onSubmit` — handling user interactions

**Lists and keys:**
```tsx
{messages.map(msg => <div key={msg.id}>{msg.content}</div>)}
```

---

## What to learn / Resources

- **Official docs:** [react.dev](https://react.dev) — the "Learn" section is excellent (~8 hours)
- **Quick start:** [react.dev/learn](https://react.dev/learn) — the "Quick Start" guide (~1 hour)
- **Practice:** Build a chat message list in React — it's the core UI of most AI apps

---

## Hands-on exercises

1. Create a `Counter` component with a button that increments a count
2. Create a `MessageList` component that renders an array of message objects
3. Build a `ChatInput` component with a text area and a submit button that clears on send
4. Fetch data from a public API in `useEffect` and display it in a list
5. Build a simple "chat UI" layout: sidebar + main area + input box (no AI needed yet — just the UI)

---

## Checklist

- [ ] Understand what a component is and how props work
- [ ] Can use `useState` to manage simple state
- [ ] Can use `useEffect` to fetch data on load
- [ ] Built a list that renders array data
- [ ] Built an input form with controlled state
