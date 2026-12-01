# Instruction Files: Keyword Find

201 sections, 32,807 tokens. `python -m hces.find --bench`. No model, no embeddings. Gold caught = at least one section holding an evidence quote is in the top k. Pointer tokens = the one-line pointers an agent reads before opening anything.

| Top k | Gold caught | Misses | Median tokens loaded | Max tokens loaded | Pointer tokens | Median ms |
|-------|-------------|--------|----------------------|-------------------|----------------|-----------|
| 3 | 20 of 24 | q10, q13, q15, q19 | 503 | 896 | 83 | 1.1 |
| 5 | 20 of 24 | q10, q13, q15, q19 | 818 | 1,679 | 154 | 1.1 |
| 10 | 23 of 24 | q13 | 1,809 | 3,170 | 302 | 0.9 |

Dropped design, a glossary of heading, bold and code terms per section: 13 of 24 in the top 5, 16 of 24 in the top 10, and the glossary file alone is 10,967 tokens (33% of loading every file).
