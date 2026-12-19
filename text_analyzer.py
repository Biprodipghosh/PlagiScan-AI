import re


def split_sentences(text):

    sentences = re.split(
        r'(?<=[.!?।])\s+',
        text.strip()
    )

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def extract_search_queries(text, limit=5):

    sentences = split_sentences(text)

    queries = []
    seen = set()

    for sentence in sentences:

        words = sentence.split()

        if len(words) >= 8:

            query = " ".join(words[:15])

            if query.lower() not in seen:

                queries.append(query)
                seen.add(query.lower())

        if len(queries) >= limit:
            break

    return queries


def analyze_text(text):

    words = text.split()
    sentences = split_sentences(text)

    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "character_count": len(text),
        "search_queries": extract_search_queries(text)
    }