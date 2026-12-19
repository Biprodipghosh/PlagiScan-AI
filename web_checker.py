from ddgs import DDGS
from text_analyzer import extract_search_queries
import re


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return " ".join(text.split())


def search_web(query):

    results = DDGS(timeout=15).text(
        f'"{query}"',
        max_results=5
    )

    return results


def check_web_plagiarism(text, consent=False):

    if not consent:
        raise ValueError("Internet search permission required.")

    queries = extract_search_queries(text)

    matches = []
    matched_queries = set()
    failed_queries = 0

    for query in queries:

        try:
            results = search_web(query)

        except Exception:
            failed_queries += 1
            continue

        for result in results:

            snippet = result.get("body", "")
            url = result.get("href", "")
            title = result.get("title", "")

            if not url.startswith(("https://", "http://")):
                continue

            phrase = clean_text(query)

            if phrase and phrase in clean_text(snippet):

                matches.append({
                    "text": query,
                    "source": url,
                    "title": title,
                    "snippet": snippet
                })

                matched_queries.add(query)

    return {
        "queries_checked": len(queries) - failed_queries,
        "matched_queries": len(matched_queries),
        "failed_queries": failed_queries,
        "sources": matches
    }


if __name__ == "__main__":

    sample = (
        "Python is a high-level general-purpose "
        "programming language with dynamic typing."
    )

    result = check_web_plagiarism(
        sample,
        consent=True
    )

    print("Queries checked:", result["queries_checked"])
    print("Matches found:", result["matched_queries"])
    print("Failed searches:", result["failed_queries"])

    for source in result["sources"]:
        print(source["source"])

    print("Web checker test completed.")