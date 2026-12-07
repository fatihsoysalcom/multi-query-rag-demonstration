import json

# Simulated Vector Database with mock documents
VECTOR_DATABASE = [
    {
        "id": "doc1",
        "text": "Model X Pro offers 4500mAh battery capacity, providing up to 48 hours of standby time.",
        "keywords": ["battery", "long", "lasting", "phone", "charge", "hours"]
    },
    {
        "id": "doc2",
        "text": "Fast charging support allows 0 to 80 percent charge in just 30 minutes using the 65W adapter.",
        "keywords": ["fast", "charging", "adapter", "minutes"]
    },
    {
        "id": "doc3",
        "text": "The OLED display consumes minimal power during dark mode usage, extending daily screen-on time.",
        "keywords": ["display", "power", "screen", "battery"]
    }
]

def simple_vector_search(query):
    """Simulates traditional single-query retrieval."""
    query_words = set(query.lower().split())
    scored_docs = []
    for doc in VECTOR_DATABASE:
        # Simple keyword overlap simulation for vector distance
        score = len(query_words.intersection(doc["keywords"]))
        scored_docs.append((score, doc))
    
    # Sort by score descending
    scored_docs.sort(key=lambda x: x[0], reverse=True)
    return [doc for score, doc in scored_docs if score > 0]

def generate_alternative_queries(user_query):
    """
    Simulates LLM query expansion (Multi-Query Retrieval / RAG-Fusion).
    In production, you would prompt an LLM to generate variations.
    """
    print(f"[LLM Expansion] Generating variations for: '{user_query}'")
    if "şarjı en uzun giden" in user_query.lower() or "longest battery" in user_query.lower():
        return [
            user_query,
            "Which phone has the best battery life and capacity?",
            "Maximum standby time smartphone technical specifications"
        ]
    return [user_query]

def multi_query_rag_pipeline(user_query):
    """Demonstrates how multiple queries retrieve a broader, more accurate context set."""
    print(f"\n--- Processing User Query: '{user_query}' ---")
    
    # Step 1: Expand single query into multiple perspectives
    queries = generate_alternative_queries(user_query)
    print(f"Generated Queries: {json.dumps(queries, indent=2)}")
    
    # Step 2: Retrieve documents for each query (RAG-Fusion retrieval phase)
    retrieved_docs_map = {}
    for q in queries:
        docs = simple_vector_search(q)
        for doc in docs:
            # Deduplicate by ID
            retrieved_docs_map[doc["id"]] = doc
            
    final_docs = list(retrieved_docs_map.values())
    
    print(f"\nRetrieved Unique Documents ({len(final_docs)}):")
    for doc in final_docs:
        print(f" - [{doc['id']}] {doc['text']}")
        
    return final_docs

if __name__ == "__main__":
    # Problem demonstration: A single vague or colloquial query might miss vital keywords
    ambiguous_query = "Şarjı en uzun giden telefon hangisi?"
    
    print("=== TRADITIONAL SINGLE-QUERY RAG ==-")
    single_results = simple_vector_search(ambiguous_query)
    print(f"Single Query Results for '{ambiguous_query}': {len(single_results)} docs found.")
    
    print("\n=== MULTI-QUERY RAG-FUSION APPROACH ===")
    multi_query_rag_pipeline(ambiguous_query)
