import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

sentences = [
    "I love AI",
    "I love Artificial Intelligence",
    "Mera naam Ram hai",
    "Transformer kaise kaam karta hai?"
]

for s in sentences:
    tokens = enc.encode(s)
    print(f"\nSentence: {s}")
    print(f"Tokens: {tokens}")
    print(f"Token Count: {len(tokens)}")
    print(f"Tukde: {[enc.decode([t]) for t in tokens]}")