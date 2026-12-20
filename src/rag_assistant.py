
from pathlib import Path
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DOCUMENT_PATH = Path("knowledge_base")

MIN_RELEVANCE_SCORE = 0.10


# Words that should not count as meaningful topic matches
STOP_WORDS = {
    "what", "is", "are", "the", "a", "an", "how",
    "does", "do", "can", "could", "would", "should",
    "explain", "tell", "me", "about", "please",
    "company", "companies"
}


def get_keywords(text):
    words = re.findall(r"[a-zA-Z0-9]+", text.lower())

    return {
        word for word in words
        if len(word) > 2 and word not in STOP_WORDS
    }


def load_documents():

    documents = []

    for file in DOCUMENT_PATH.glob("*.txt"):

        content = file.read_text(encoding="utf-8").strip()

        if not content:
            continue

        # Split numbered sections into separate topic chunks
        sections = re.split(
            r"(?m)(?=^\s*\d+\.\s+)",
            content
        )

        for index, section in enumerate(sections):

            section = section.strip()

            if not section:
                continue

            documents.append({
                "filename": file.name,
                "chunk_id": index + 1,
                "content": section
            })

    return documents


def search_documents(question, documents):

    if not documents or not question.strip():
        return None, 0.0

    question_keywords = get_keywords(question)

    if not question_keywords:
        return None, 0.0

    contents = [
        document["content"]
        for document in documents
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    document_vectors = vectorizer.fit_transform(contents)

    question_vector = vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector,
        document_vectors
    )[0]

    # Find the best matching document
    best_index = scores.argmax()

    best_document = documents[best_index]
    best_score = float(scores[best_index])

    document_keywords = get_keywords(
        best_document["content"]
    )

    # Check whether meaningful question terms
    # actually appear in the retrieved document
    keyword_overlap = question_keywords.intersection(
        document_keywords
    )

    # Reject irrelevant matches
    if best_score < MIN_RELEVANCE_SCORE:
        return None, best_score

    if not keyword_overlap:
        return None, best_score

    return best_document, best_score


def main():

    documents = load_documents()

    if not documents:
        print("No knowledge documents found.")
        return

    print("Enterprise Knowledge Assistant")
    print("Loaded topic chunks:", len(documents))
    print("Type exit to quit.")

    while True:

        question = input("\nYour question: ").strip()

        if question.lower() in ["exit", "quit"]:
            break

        document, score = search_documents(
            question,
            documents
        )

        if document is None:
            print("\nNo relevant information found.")
            print("Relevance score:", round(float(score), 3))
            continue

        print("\nRetrieved document:", document["filename"])
        print("Chunk:", document["chunk_id"])
        print("Relevance score:", round(float(score), 3))

        print("\nRetrieved knowledge:")
        print(document["content"])


if __name__ == "__main__":
    main()
