import time
from collections import Counter
from loader import load_documents
from tokenizer import tokenize

def main():
    start = time.perf_counter()

    doc_count = 0
    total_tokens = 0
    vocab = Counter()

    for doc_id, title, full_text in load_documents("../data/wiki_10k.jsonl"):
        tokens = tokenize(full_text)
        doc_count += 1
        total_tokens += len(tokens)
        vocab.update(tokens)

    elapsed_ms = (time.perf_counter() - start) * 1000

    print(f"Documents loaded : {doc_count:,}")
    print(f"Total tokens     : {total_tokens:,}")
    print(f"Unique tokens    : {len(vocab):,}")
    print(f"Elapsed time     : {elapsed_ms:.1f} ms")
    print(f"Top 10 terms     : {vocab.most_common(10)}")

if __name__ == "__main__":
    main()