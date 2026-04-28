# REST APIs

## Why this matters
Every AI product talks to APIs. Your app calls the Claude API. It might call a database API, a payment API, an auth API. APIs are the connective tissue of modern software. Understanding how they work — and how to build them — lets you connect anything to anything. It's also how you expose your AI features to the world.

---

## Core concepts

**What a REST API is:**
- A set of URLs (endpoints) that your app can call to read or write data
- Each endpoint does one thing: get a list of users, create a message, delete a post
- Data is exchanged as JSON

**Standard REST patterns:**
| Action | Method | Endpoint | Example |
|--------|--------|----------|---------|
| Get all | `GET` | `/api/messages` | Get all messages |
| Get one | `GET` | `/api/messages/123` | Get message #123 |
| Create | `POST` | `/api/messages` | Create a new message |
| Update | `PUT/PATCH` | `/api/messages/123` | Update message #123 |
| Delete | `DELETE` | `/api/messages/123` | Delete message #123 |

**Request anatomy:**
- **URL** — where to send it
- **Method** — what to do (GET, POST, etc.)
- **Headers** — metadata (auth token: `Authorization: Bearer <token>`)
- **Body** — data to send (JSON, for POST/PUT)

**Response anatomy:**
- **Status code** — did it work? (200, 201, 400, 401, 404, 500)
- **Headers** — metadata about the response
- **Body** — the data (usually JSON)

**Building an API in Next.js:**
```ts
// app/api/messages/route.ts
export async function GET() {
  return Response.json({ messages: [] });
}

export async function POST(request: Request) {
  const { content } = await request.json();
  // save to database
  return Response.json({ id: "123", content }, { status: 201 });
}
```

**Authentication in APIs:**
- Most APIs require a token in the `Authorization` header
- Never put API keys in the URL — they'll appear in logs

---

## What to learn / Resources

- **HTTP fundamentals:** [MDN HTTP docs](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- **REST concepts:** Read the Wikipedia article on REST — understand the 6 constraints
- **Testing APIs:** [Postman](https://postman.com) or [Insomnia](https://insomnia.rest) — free tools for calling APIs manually
- **Practice:** The Anthropic API, GitHub API, and OpenWeather API all have free tiers — great for hands-on work

---

## Hands-on exercises

1. Use Postman to call the GitHub API: `GET https://api.github.com/users/your-username`
2. Build a `GET /api/messages` endpoint in Next.js that returns a hardcoded array
3. Add a `POST /api/messages` endpoint that reads the body and echoes it back
4. Add an API key check to your endpoint: if the header is wrong, return `401`
5. Call the Anthropic API directly via Postman (use your API key in the Authorization header)

---

## Checklist

- [ ] Can explain what REST means in plain English
- [ ] Know all 5 HTTP methods and when to use them
- [ ] Built a GET and POST endpoint in Next.js
- [ ] Used Postman to test an API with auth headers
- [ ] Called an external API from your Next.js app using `fetch`
