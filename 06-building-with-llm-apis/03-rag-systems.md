# RAG Systems (Retrieval-Augmented Generation)

## Why this matters
RAG is one of the most important patterns in AI product development. It solves the two biggest problems with LLMs: they don't have your data, and they hallucinate. RAG lets you give Claude access to your own documents, knowledge bases, or databases — so it can answer questions about *your content* accurately. This is the foundation of AI chatbots over documents, smart search, and knowledge assistants.

---

## Core concepts

**The problem RAG solves:**
- LLMs only know what they were trained on — not your company's docs, your user's data, or recent events
- Stuffing everything into the context is expensive and often impossible
- RAG: retrieve only the *relevant* pieces, then include them in the prompt

**The RAG pipeline:**
```
1. INGEST    → Load your documents
2. CHUNK     → Split into small pieces (~500 tokens each)
3. EMBED     → Convert each chunk to a vector (a list of numbers)
4. STORE     → Save vectors in a vector database
5. QUERY     → When user asks a question:
               a. Embed the question
               b. Find the most similar chunks (vector search)
               c. Include those chunks in the Claude prompt
               d. Claude answers based on the retrieved context
```

**Embeddings:**
- A way to convert text into a list of numbers that captures *meaning*
- Similar text → similar vectors → can find by similarity
- Anthropic doesn't have an embeddings model — use OpenAI `text-embedding-3-small` or Cohere

**Vector databases:**
- Store and search vectors efficiently
- Options: **Supabase pgvector** (easiest), Pinecone, Weaviate, Qdrant
- For most projects: Supabase pgvector is free and good enough

**The RAG prompt:**
```
You are a helpful assistant. Answer the user's question using ONLY the context below.
If the answer is not in the context, say "I don't have that information."

Context:
{retrieved_chunks}

Question: {user_question}
```

**Chunking strategies:**
- Fixed size (e.g., 500 tokens) — simple, works well
- Sentence-based — preserves meaning better
- Semantic chunking — group related sentences together

**Improving RAG quality:**
- **Reranking** — use a second model to score retrieved chunks by relevance
- **Hybrid search** — combine vector search with keyword search
- **Metadata filtering** — filter by date, source, category before vector search

---

## What to learn / Resources

- **Supabase vector docs:** [supabase.com/docs/guides/ai](https://supabase.com/docs/guides/ai)
- **Vercel AI SDK RAG guide:** [sdk.vercel.ai/docs/guides/rag-chatbot](https://sdk.vercel.ai/docs/guides/rag-chatbot)
- **LangChain RAG tutorial:** Search "LangChain RAG tutorial" — there are many good ones

---

## Hands-on exercises

1. Create a text file with 5 "facts" about an imaginary company — build a RAG system that answers questions about it
2. Set up `pgvector` in Supabase and store your first embeddings
3. Build a "chat with a document" feature: upload a `.txt` file → chunk it → store embeddings → query it
4. Add a "sources" display: show which chunks were used to answer the question
5. Compare RAG answers vs non-RAG answers on the same question — measure accuracy difference

---

## Checklist

- [ ] Can explain the 5-step RAG pipeline in plain English
- [ ] Have created embeddings and stored them in a vector database
- [ ] Built a basic document Q&A system using RAG
- [ ] Know what chunk size to use and why
- [ ] Understand the difference between vector search and keyword search
