"""
Tiny LLM in PyTorch — educational walkthrough.

Same architecture family as GPT/Claude (decoder-only Transformer),
just much smaller so it runs on a laptop CPU in a few minutes.

Run:
    pip install torch
    python tiny_llm.py
"""

import torch
import torch.nn as nn
from torch.nn import functional as F

# ---------------------------------------------------------------------------
# 1) HYPERPARAMETERS
# ---------------------------------------------------------------------------
# These are the knobs that decide how big and how long we train.
# Real LLMs crank every one of these up by many orders of magnitude.

BLOCK_SIZE = 32     # context length — how many past chars the model sees
BATCH_SIZE = 16     # how many training examples we process at once (parallelism)
N_EMBD     = 64     # embedding dimension — each char becomes a 64-dim vector
N_HEAD     = 4      # number of attention heads (each head = 64/4 = 16 dims)
N_LAYER    = 2      # how many Transformer blocks stacked (Claude has ~hundreds)
LR         = 3e-4   # learning rate — how big each weight update is
STEPS      = 3000   # training iterations
DEVICE     = "cuda" if torch.cuda.is_available() else "cpu"
torch.manual_seed(1337)  # reproducibility

# ---------------------------------------------------------------------------
# 2) TRAINING CORPUS
# ---------------------------------------------------------------------------
# Hardcoded so the file is standalone. Real LLMs train on TRILLIONS of tokens
# scraped from the internet; we use ~1KB of Shakespeare so the pattern is
# visible but still learnable in minutes.

TEXT = """
To be, or not to be, that is the question:
Whether 'tis nobler in the mind to suffer
The slings and arrows of outrageous fortune,
Or to take arms against a sea of troubles
And by opposing end them. To die—to sleep,
No more; and by a sleep to say we end
The heart-ache and the thousand natural shocks
That flesh is heir to: 'tis a consummation
Devoutly to be wish'd. To die, to sleep;
To sleep, perchance to dream—ay, there's the rub:
For in that sleep of death what dreams may come,
When we have shuffled off this mortal coil,
Must give us pause.
""" * 8  # repeat so we have enough data for 3000 steps

# ---------------------------------------------------------------------------
# 3) TOKENIZER — char-level
# ---------------------------------------------------------------------------
# Real LLMs use BPE (tiktoken, SentencePiece) so "hello" becomes ONE token
# instead of five. We use character-level because it's the simplest possible
# tokenizer: every unique character gets its own integer ID.
# Vocab size = number of unique chars.

chars = sorted(set(TEXT))
VOCAB_SIZE = len(chars)
stoi = {c: i for i, c in enumerate(chars)}   # char -> int
itos = {i: c for i, c in enumerate(chars)}   # int  -> char
encode = lambda s: [stoi[c] for c in s]
decode = lambda ids: "".join(itos[i] for i in ids)

data = torch.tensor(encode(TEXT), dtype=torch.long, device=DEVICE)
print(f"corpus chars: {len(TEXT)} | vocab size: {VOCAB_SIZE}")

# ---------------------------------------------------------------------------
# 4) BATCHING — this IS the pretraining objective
# ---------------------------------------------------------------------------
# We grab a random window of BLOCK_SIZE chars and shift it by 1 to make the
# target. For input  "To be, or not to b"
# the target becomes "o be, or not to be".
# The model learns: given every prefix, predict the NEXT character.
# That's it. That's the entire pretraining objective for GPT/Claude too —
# they just use subword tokens instead of chars and trillions more of them.

def get_batch():
    # pick BATCH_SIZE random starting positions in the corpus
    ix = torch.randint(0, len(data) - BLOCK_SIZE - 1, (BATCH_SIZE,))
    x = torch.stack([data[i:i + BLOCK_SIZE]         for i in ix])  # inputs
    y = torch.stack([data[i + 1:i + BLOCK_SIZE + 1] for i in ix])  # targets (shifted by 1)
    return x, y

# ---------------------------------------------------------------------------
# 5) MODEL — decoder-only Transformer
# ---------------------------------------------------------------------------

class Head(nn.Module):
    """One self-attention head. Each token emits a Query, a Key, and a Value.
    Attention = 'how much should token i look at token j?' = softmax(Q·Kᵀ / √d).
    The causal mask stops tokens from peeking at the future — essential for
    next-token prediction, otherwise the task would be trivial (the answer
    would be in the input)."""
    def __init__(self, head_size):
        super().__init__()
        self.key   = nn.Linear(N_EMBD, head_size, bias=False)
        self.query = nn.Linear(N_EMBD, head_size, bias=False)
        self.value = nn.Linear(N_EMBD, head_size, bias=False)
        # lower-triangular mask: token i can only see tokens 0..i
        self.register_buffer("tril", torch.tril(torch.ones(BLOCK_SIZE, BLOCK_SIZE)))

    def forward(self, x):
        B, T, C = x.shape
        k, q, v = self.key(x), self.query(x), self.value(x)
        # scaled dot-product attention scores, shape (B, T, T)
        att = q @ k.transpose(-2, -1) * (C ** -0.5)
        att = att.masked_fill(self.tril[:T, :T] == 0, float("-inf"))  # causal mask
        att = F.softmax(att, dim=-1)
        return att @ v  # weighted sum of values


class MultiHeadAttention(nn.Module):
    """Run several attention heads in parallel and concat the results.
    Different heads learn to focus on different things (syntax, distance,
    punctuation, etc.). This is where parallelism buys us expressivity."""
    def __init__(self, n_head, head_size):
        super().__init__()
        self.heads = nn.ModuleList([Head(head_size) for _ in range(n_head)])
        self.proj  = nn.Linear(n_head * head_size, N_EMBD)

    def forward(self, x):
        out = torch.cat([h(x) for h in self.heads], dim=-1)
        return self.proj(out)


class FeedForward(nn.Module):
    """Per-token MLP — lets each position do its own 'thinking' after
    attention has mixed information across positions."""
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(N_EMBD, 4 * N_EMBD),
            nn.ReLU(),
            nn.Linear(4 * N_EMBD, N_EMBD),
        )

    def forward(self, x):
        return self.net(x)


class Block(nn.Module):
    """One Transformer block: attention (mix across tokens) + FFN (think per
    token). Residual connections (x + ...) keep gradients flowing through
    deep stacks. LayerNorm stabilizes training."""
    def __init__(self):
        super().__init__()
        head_size = N_EMBD // N_HEAD
        self.sa   = MultiHeadAttention(N_HEAD, head_size)
        self.ffwd = FeedForward()
        self.ln1  = nn.LayerNorm(N_EMBD)
        self.ln2  = nn.LayerNorm(N_EMBD)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))    # attention with residual
        x = x + self.ffwd(self.ln2(x))  # FFN with residual
        return x


class TinyLLM(nn.Module):
    """Full model: embed tokens -> add positional info -> N blocks -> predict next token."""
    def __init__(self):
        super().__init__()
        self.tok_emb = nn.Embedding(VOCAB_SIZE, N_EMBD)   # look up each char's vector
        self.pos_emb = nn.Embedding(BLOCK_SIZE, N_EMBD)   # where in the sequence it sits
        self.blocks  = nn.Sequential(*[Block() for _ in range(N_LAYER)])
        self.ln_f    = nn.LayerNorm(N_EMBD)
        self.head    = nn.Linear(N_EMBD, VOCAB_SIZE)      # maps hidden state -> vocab logits

    def forward(self, idx, targets=None):
        B, T = idx.shape
        tok = self.tok_emb(idx)                                   # (B, T, N_EMBD)
        pos = self.pos_emb(torch.arange(T, device=idx.device))    # (T, N_EMBD)
        x = tok + pos
        x = self.blocks(x)
        x = self.ln_f(x)
        logits = self.head(x)  # (B, T, VOCAB_SIZE) — one prediction PER position

        if targets is None:
            return logits, None
        # cross-entropy = 'how surprised was the model by the correct answer?'
        # lower loss => model assigned higher probability to the right next token
        loss = F.cross_entropy(logits.view(-1, VOCAB_SIZE), targets.view(-1))
        return logits, loss

    @torch.no_grad()
    def generate(self, idx, max_new_tokens, temperature=1.0):
        """Autoregressive generation: predict next token, append, repeat.

        HOW REAL LLMs DECIDE TO STOP (four mechanisms, usually combined):
          1. EOS token emitted   — during training the model sees a special
                                   'end-of-text' token, so it learns to predict
                                   it when a thought is complete.
          2. max_new_tokens hit  — hard cap (what we use here).
          3. stop sequences      — caller-provided strings (e.g. "\\nHuman:")
                                   that halt generation when seen.
          4. end-of-turn token   — chat-tuned models like Claude are
                                   post-trained (RLHF/SFT) to emit a
                                   dedicated end-of-turn token when their
                                   response is complete.
        Our tiny model has no EOS in its training data, so we rely only on
        max_new_tokens.
        """
        for _ in range(max_new_tokens):
            idx_cond = idx[:, -BLOCK_SIZE:]                     # only last BLOCK_SIZE chars fit
            logits, _ = self(idx_cond)
            logits = logits[:, -1, :] / temperature             # take LAST position's prediction
            probs = F.softmax(logits, dim=-1)
            next_id = torch.multinomial(probs, num_samples=1)   # sample (not argmax -> more varied)
            idx = torch.cat([idx, next_id], dim=1)
        return idx

# ---------------------------------------------------------------------------
# 6) PRETRAINING LOOP — this is how every LLM, including Claude, is trained
# ---------------------------------------------------------------------------
# The loop is only ~5 lines of actual work. Everything else about scaling LLMs
# (distributed training, sharding, mixed precision, checkpointing, etc.) is
# engineering to make this exact loop run on thousands of GPUs for months.

model = TinyLLM().to(DEVICE)
n_params = sum(p.numel() for p in model.parameters())
print(f"model parameters: {n_params:,}  (Claude: ~hundreds of billions)")

optimizer = torch.optim.AdamW(model.parameters(), lr=LR)

print("\n--- pretraining ---")
for step in range(STEPS):
    xb, yb = get_batch()                   # (1) sample a random batch of windows
    logits, loss = model(xb, yb)           # (2) FORWARD: predict next tokens, compute loss
    optimizer.zero_grad(set_to_none=True)  # (3) clear old gradients
    loss.backward()                        # (4) BACKWARD: autograd computes d(loss)/d(weight) for every weight
    optimizer.step()                       # (5) OPTIMIZER: nudge every weight a tiny bit to reduce loss

    if step % 300 == 0 or step == STEPS - 1:
        print(f"step {step:4d} | loss {loss.item():.4f}")

# At big scale this exact loop runs for months. GPT-4/Claude-class models do
# ~10^13 tokens (vs. our ~10^4) across thousands of GPUs. Same five lines.
#
# IMPORTANT — there are TWO training phases for a chat model like Claude:
#   (a) PRETRAINING     — what we did above: next-token prediction on raw text.
#                         Produces a "base model" that completes text but has
#                         no concept of being helpful or following instructions.
#   (b) POST-TRAINING   — supervised fine-tuning + RLHF on human-rated
#                         conversations. This is where the model learns to
#                         follow instructions, be helpful, refuse harm, and
#                         emit the end-of-turn token when it's done replying.

# ---------------------------------------------------------------------------
# 7) GENERATION — see what the model learned
# ---------------------------------------------------------------------------
# Early in training this would be pure gibberish. After 3000 steps on
# Shakespeare you should see plausible character patterns, short words, and
# Shakespearean rhythm — not coherent meaning (we're far too small for that),
# but clearly not random.

print("\n--- sample output ---")
prompt = torch.tensor([encode("To be")], dtype=torch.long, device=DEVICE)
out = model.generate(prompt, max_new_tokens=300)[0].tolist()
print(decode(out))
