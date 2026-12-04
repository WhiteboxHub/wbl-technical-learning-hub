# Module 6 — Sequences, RNNs & Attention

Teach-skill content file. Stack: `lab` container + `web` playground (`:3000`).
Time: about 75–90 minutes.

## Objectives
By the end, candidates can tokenize text into integer IDs, use `nn.Embedding`, explain how `nn.GRU` processes sequences step by step, and describe why self-attention replaced RNNs for long contexts.

## Stack requirements
`scripts/setup.sh` READY.

---

### Beat 6.1 — Turning Words into Tensors (`Tokenizer` + `nn.Embedding`)
- **Visual:** NEW slide: "Text → Token IDs `(B, T)` → `nn.Embedding` → Dense Vectors `(B, T, E)`"
- **Say:**
  - Neural networks cannot multiply strings. We map each word to an integer ID (`REVIEW_VOCAB`), pad to fixed length `T=10`, and look up a learnable vector via `nn.Embedding(vocab_size, embed_dim)`.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch.nn as nn
  from dl_lab.data_gen import encode_review, REVIEW_VOCAB
  ids = encode_review('fast delivery great quality')
  emb = nn.Embedding(len(REVIEW_VOCAB), 16, padding_idx=0)(ids.unsqueeze(0))
  print('token ids:', ids.tolist())
  print('embedding shape:', emb.shape)
  "
  ```
  **Point out:** Shape goes from `(1, 10)` integer IDs to `(1, 10, 16)` float vectors. `padding_idx=0` keeps `<pad>` vectors at zero.
- **Ask:**
  - Q: Why use `nn.Embedding` instead of one-hot vectors? — A: Embeddings are compact dense vectors that learn semantic similarity (e.g. "great" and "perfect" sit near each other).
- **Done when:** candidates can explain `(B, T)` → `(B, T, E)`.

### Beat 6.2 — Recurrent Networks (`nn.GRU`) & Hidden State
- **Visual:** NEW slide: "GRU reads one token at a time, updating hidden state $h_t$"
- **Say:**
  - `nn.GRU(embed_dim, hidden_dim, batch_first=True)` steps through `t = 0..T-1`, carrying a summary vector `h_n` of shape `(1, B, H)`.
  - We feed `h_n.squeeze(0)` into `nn.Linear(H, 3)` to classify negative / neutral / positive.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  from dl_lab.models import ReviewGRU
  from dl_lab.data_gen import REVIEW_VOCAB, encode_review
  m = ReviewGRU(vocab_size=len(REVIEW_VOCAB))
  x = encode_review('broken item slow delivery').unsqueeze(0)
  out = m(x)
  print('logits shape:', out.shape)
  "
  ```
  **Point out:** `batch_first=True` is crucial; otherwise PyTorch expects `(T, B, E)` instead of `(B, T, E)`.
- **Ask:**
  - Q: What is the main bottleneck of RNNs/GRUs on long documents (e.g. 2,000 tokens)? — A: Sequential processing (cannot parallelize across time steps) and forgetting early tokens.
- **Done when:** candidates understand `h_n` and `batch_first=True`.

### Beat 6.3 — From RNNs to Self-Attention (Intuition) & Live Sentiment
- **Visual:** Browser at `http://localhost:3000` (Card 3: Review Sentiment)
- **Say:**
  - **Self-attention** lets every token look directly at every other token in parallel using Query, Key, and Value projections: $\text{softmax}(QK^T / \sqrt{d_k})V$.
  - That solves both sequential bottleneck and long-range memory—forming the core of Transformers.
- **Demo (run: instructor):**
  1. Open `http://localhost:3000`, Card **3. Review Sentiment**.
  2. Test `"fast delivery great quality"`, `"okay item average quality"`, and `"broken item slow delivery"`.
  **Point out:** Notice how unknown words map to `<unk>` (ID `1`); try a word outside the 24-word vocabulary to see `<unk>` behavior!
- **Ask:**
  - Q: Why does `nn.MultiheadAttention` scale to 100k-token contexts better than `nn.GRU`? — A: Direct O(1) path between any two tokens and full parallelism across the sequence during training.
- **Done when:** candidates can contrast GRU recurrence vs self-attention.

---

## Exercise (15 minutes)
1. Call `POST /predict/sentiment` via `curl` with 3 custom reviews (one positive, one negative, one with mostly unknown words).
2. Inspect `REVIEW_VOCAB` inside the `lab` container and add a `nn.Dropout(0.2)` layer before `self.head` in a copy of `ReviewGRU` in Python, verifying output shape `(2, 3)` on a batch of 2 reviews.

## Done-check
1. Trace `(B, T)` → `(B, T, E)` → `(B, C)`.
2. Explain `batch_first=True` and `padding_idx=0`.
3. Explain why Transformers replaced RNNs for long sequences.

## Clean-up
None needed.

