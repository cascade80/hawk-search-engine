from loader import load_documents
from tokenizer import tokenize


class InvertedIndex:
    def __init__(self):
        # Maps each word -> sorted list of doc_ids where it appears
        self.postings: dict[str, list[int]] = {}
        # Maps doc_id -> article title (list index == doc_id)
        self.titles: list[str] = []

    def build(self, filepath: str) -> None:
        for doc_id, title, full_text in load_documents(filepath):
            self.titles.append(title)
            tokens = tokenize(full_text)

            for token in tokens:
                if token not in self.postings:
                    self.postings[token] = [doc_id]
                elif self.postings[token][-1] != doc_id:
                    # Avoid duplicate doc_ids if a word appears multiple times in one article
                    self.postings[token].append(doc_id)

    def search_and(self, query: str) -> list[int]:
        terms = tokenize(query)
        if not terms:
            return []

        # Intersect shortest posting lists first to minimize comparisons
        terms.sort(key=lambda t: len(self.postings.get(t, [])))

        result = self.postings.get(terms[0], [])
        for term in terms[1:]:
            if not result:
                break
            next_list = self.postings.get(term, [])
            result = intersect_postings(result, next_list)

        return result

    def search_or(self, query: str) -> list[int]:
        terms = tokenize(query)
        if not terms:
            return []

        result = self.postings.get(terms[0], [])
        for term in terms[1:]:
            next_list = self.postings.get(term, [])
            result = union_postings(result, next_list)

        return result


def intersect_postings(a: list[int], b: list[int]) -> list[int]:
    """Two-pointer intersection of two sorted doc_id lists (Boolean AND)."""
    result = []
    i = 0
    j = 0

    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1

    return result


def union_postings(a: list[int], b: list[int]) -> list[int]:
    """Two-pointer union of two sorted doc_id lists (Boolean OR)."""
    result = []
    i = 0
    j = 0

    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    result.extend(a[i:])
    result.extend(b[j:])
    return result