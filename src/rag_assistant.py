
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DOCUMENT_PATH = Path("knowledge_base")


def load_documents():
    documents = []

    for file in DOCUMENT_PATH.glob("*.txt"):
        content = file.read_text(encoding="utf-8")

        documents.append({
            "filename": file.name,
            "content": content
        })

    return documents


def search_documents(question, documents):

    contents = [doc["content"] for doc in documents]

    vectorizer = TfidfVectorizer(stop_words="english")

    document_vectors = vectorizer.fit_transform(contents)

    question_vector = vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector,
        document_vectors
    )[0]

    best_index = scores.argmax()

    return documents[best_index], scores[best_index]


def main():

    documents = load_documents()

    if not documents:
        print("No knowledge documents found.")
        return

    print("Enterprise Knowledge Assistant")
    print("Type exit to quit.")

    while True:

        question = input("\nYour question: ")

        if question.lower() == "exit":
            break

        document, score = search_documents(
            question,
            documents
        )

        print("\nRetrieved document:", document["filename"])
        print("Relevance score:", round(float(score), 3))

        if score == 0:
            print("No relevant information found.")
        else:
            print("\nRetrieved knowledge:")
            print(document["content"])


if __name__ == "__main__":
    main()
