# How the Web Works

## Why this matters
When your AI app breaks in production, you need to know *where* it broke. Was it the frontend? The API call? The database? The server? Understanding how data flows through the web lets you debug, design, and build confidently. It also helps you communicate with other developers and understand what AI tools are generating for you.

---

## Core concepts

**The Request-Response cycle:**
1. User types a URL → browser sends an **HTTP request** to a server
2. Server processes the request → sends back an **HTTP response** (HTML, JSON, etc.)
3. Browser renders the response

**HTTP basics:**
- **Methods** — `GET` (read), `POST` (create), `PUT/PATCH` (update), `DELETE` (delete)
- **Status codes** — `200` OK, `201` Created, `400` Bad Request, `401` Unauthorized, `404` Not Found, `500` Server Error
- **Headers** — metadata about the request/response (auth tokens, content type)
- **Body** — the actual data being sent (usually JSON)

**URLs and DNS:**
- `https://api.example.com/users/123` — protocol + domain + path + id
- DNS translates domain names into IP addresses
- `localhost:3000` — your computer, port 3000

**JSON:**
- The universal format for sending data between apps
- `{"name": "Claude", "role": "assistant"}` — just key-value pairs

**Browsers & the DOM:**
- HTML is parsed into a **Document Object Model (DOM)** — a tree of elements
- JavaScript can read and modify the DOM in real-time

**Client vs Server:**
- **Client (frontend)** — runs in the user's browser
- **Server (backend)** — runs on a machine in the cloud, handles data and logic

**APIs:**
- A set of rules for how one program can talk to another
- REST API: uses HTTP methods + URLs to create a clear interface

---

## What to learn / Resources

- **How the web works:** [MDN — How the web works](https://developer.mozilla.org/en-US/docs/Learn/Getting_started_with_the_web/How_the_Web_works) (free, ~1 hour)
- **HTTP deep dive:** [MDN — HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) (free)
- **Practice:** Open Chrome DevTools (`F12`) → Network tab → watch requests happen as you browse
- **Test APIs:** Install [Postman](https://postman.com) or [Insomnia](https://insomnia.rest) to make API calls manually

---

## Hands-on exercises

1. Open Chrome DevTools → Network tab → visit any website and click on a request — read the headers and response
2. Use Postman to make a `GET` request to `https://jsonplaceholder.typicode.com/posts/1` — read the JSON response
3. Make a `POST` request in Postman with a JSON body — observe the `201` response
4. Draw a simple diagram of what happens when you visit a website (browser → DNS → server → response → render)
5. Look at the Network tab while using a web app — identify which requests are to APIs vs which load assets

---

## Checklist

- [ ] Can explain the HTTP request-response cycle in plain English
- [ ] Know what GET, POST, PUT, DELETE do
- [ ] Understand what HTTP status codes mean
- [ ] Have used DevTools to inspect network requests
- [ ] Made API calls manually with Postman or Insomnia
