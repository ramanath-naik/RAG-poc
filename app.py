from src.rag_poc.search import RAGSearch

# Example usage
if __name__ == "__main__":
    rag_search = RAGSearch()
    query = "Tell me about the GEOMETRY AND SIZE OF DATA-CENTER SATELLITES"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)