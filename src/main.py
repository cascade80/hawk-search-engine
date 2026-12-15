import time
from index import InvertedIndex


def main():
    index = InvertedIndex()

    print("Building index...")
    start = time.perf_counter()
    index.build("../data/wiki_10k.jsonl")
    build_ms = (time.perf_counter() - start) * 1000

    print(f"Indexed {len(index.titles):,} documents ({len(index.postings):,} unique terms) in {build_ms:.1f} ms")
    print("Type a query to search (prefix with 'OR:' for Boolean OR, or 'exit' to quit).\n")

    while True:
        query = input("search> ").strip()
        if not query or query.lower() in {"exit", "quit"}:
            break

        t0 = time.perf_counter()
        if query.upper().startswith("OR:"):
            doc_ids = index.search_or(query[3:])
        else:
            doc_ids = index.search_and(query)
        query_ms = (time.perf_counter() - t0) * 1000

        print(f"Found {len(doc_ids)} matches in {query_ms:.2f} ms:")
        for doc_id in doc_ids[:10]:
            print(f"  [{doc_id}] {index.titles[doc_id]}")
        print()


if __name__ == "__main__":
    main()