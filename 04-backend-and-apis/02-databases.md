# Databases

## Why this matters
AI apps need to remember things. Conversation history, user accounts, uploaded files, generated results — all of it needs to be stored somewhere. Databases are how software persists data beyond a single request. Understanding databases is what separates a demo from a real product.

---

## Core concepts

**Two types of databases:**
- **SQL (relational)** — structured tables with relationships. Postgres is the industry standard.
- **NoSQL** — flexible documents (JSON-like). MongoDB, Firestore. Good for unstructured data.

**For AI apps: use Postgres (via Supabase)**

**Core SQL operations:**
```sql
-- Create
INSERT INTO messages (user_id, content) VALUES ('user123', 'Hello');

-- Read
SELECT * FROM messages WHERE user_id = 'user123';

-- Update
UPDATE messages SET content = 'Updated' WHERE id = 42;

-- Delete
DELETE FROM messages WHERE id = 42;
```

**Supabase:**
- Hosted Postgres with a nice dashboard + auto-generated REST API
- Free tier is generous — perfect for prototypes and small apps
- Comes with Auth, Storage, and Realtime built in
- JavaScript SDK: `@supabase/supabase-js`

**Key database concepts:**
- **Tables** — like spreadsheets: rows and columns
- **Primary key** — unique ID for each row (usually `id`)
- **Foreign key** — a column that references another table's primary key
- **Index** — speeds up queries on frequently searched columns
- **Schema** — the structure of your database (what tables exist, what columns)

**ORM (Object-Relational Mapper):**
- Libraries like Prisma let you work with your database using TypeScript instead of raw SQL
- Prisma is the standard choice for Next.js + Postgres

**Vector databases (for AI):**
- Stores "embeddings" — numerical representations of text
- Used for semantic search and RAG systems
- Supabase has `pgvector` built in — great starting point

---

## What to learn / Resources

- **Supabase quickstart:** [supabase.com/docs/guides/getting-started](https://supabase.com/docs/guides/getting-started) (free, ~1 hour)
- **SQL basics:** [sqlzoo.net](https://sqlzoo.net) — interactive SQL exercises, free
- **Prisma docs:** [prisma.io/docs](https://prisma.io/docs) — "Getting Started" guide
- **SQL Murder Mystery:** [mystery.knightlab.com](https://mystery.knightlab.com) — learn SQL by solving a murder mystery

---

## Hands-on exercises

1. Create a free Supabase project — explore the dashboard
2. Create a `messages` table with columns: `id`, `user_id`, `content`, `created_at`
3. Insert 3 rows via the Supabase dashboard, then query them
4. Install `@supabase/supabase-js` and fetch your messages from a Next.js API route
5. Build a simple "guestbook": a form that saves a message to Supabase and a page that displays all messages

---

## Checklist

- [ ] Have a Supabase account and project set up
- [ ] Can write SELECT, INSERT, UPDATE, DELETE queries
- [ ] Fetched data from Supabase in a Next.js API route
- [ ] Understand what a primary key and foreign key are
- [ ] Know what a vector database is and when you'd use one
