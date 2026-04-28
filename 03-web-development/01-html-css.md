# HTML & CSS

## Why this matters
Every web-based AI product has a frontend. HTML is the structure of any webpage — every button, input box, and text you see is HTML. CSS controls how it looks. You can use AI to generate most of your HTML/CSS, but you must understand enough to read it, debug it, and make intentional design decisions. You can't direct AI to build good UIs if you can't tell good from bad.

---

## Core concepts

**HTML:**
- **Elements / tags** — `<div>`, `<p>`, `<h1>`, `<button>`, `<input>`, `<form>`
- **Attributes** — `class`, `id`, `href`, `src`, `type`
- **Semantic HTML** — using the right element for the right purpose (`<nav>`, `<main>`, `<section>`, `<article>`)
- **Forms** — how users send data to your app (`<form>`, `<input>`, `<textarea>`, `<button type="submit">`)

**CSS:**
- **Selectors** — targeting elements by tag, class (`.btn`), or id (`#header`)
- **The Box Model** — margin, border, padding, content — how spacing works
- **Flexbox** — the most important layout tool for modern UIs
- **CSS Grid** — for 2D layouts (rows AND columns)
- **Responsive design** — `@media` queries, making layouts work on mobile
- **Tailwind CSS** — utility-first CSS framework used in most modern AI apps (learn this over raw CSS for speed)

---

## What to learn / Resources

- **HTML basics:** [MDN HTML guide](https://developer.mozilla.org/en-US/docs/Learn/HTML) (~4 hours, free)
- **CSS basics:** [MDN CSS guide](https://developer.mozilla.org/en-US/docs/Learn/CSS) (~5 hours, free)
- **Flexbox game:** [flexboxfroggy.com](https://flexboxfroggy.com) — learn flexbox by playing a game
- **Tailwind CSS:** [tailwindcss.com/docs](https://tailwindcss.com/docs) — read the "Core Concepts" section
- **Practice:** Use Claude Code to build UI components, then read and understand the generated code

---

## Hands-on exercises

1. Build a simple personal profile page: name, bio, list of skills, a contact button — pure HTML
2. Style it with CSS: center the content, add colors, make it readable
3. Rebuild the same page using Tailwind CSS classes
4. Create a simple form with a text input and a submit button
5. Make your profile page responsive — it should look good on mobile and desktop

---

## Checklist

- [ ] Can read and understand an HTML file without confusion
- [ ] Understand the CSS box model
- [ ] Used Flexbox to lay out a simple page
- [ ] Completed a Tailwind CSS component (button, card, form)
- [ ] Built a responsive page that works on mobile
